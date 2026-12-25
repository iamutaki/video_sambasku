"""Check an episode narration against the rules any agent must follow (skill/narasi.md, skill/karakter.md), so Claude,
Hermes or anyone else gets the same verdict instead of interpreting prose differently.

    python3 engine/check_narasi.py videos/16_bejelujor/narasi.md [more.md ...]
    python3 engine/check_narasi.py --copy videos/27_acara/narasi.md     also prints the COPY block (skill/copywriting.md)
    python3 engine/check_narasi.py --copy --post videos/NN_slug/narasi.md
    python3 engine/check_narasi.py --voice-only videos/*/narasi.md     check extracted scripts across all eras

FAIL (fix before generating voice): an em or en dash anywhere; a missing "## Naskah", elevenlabs.txt or
voicestudio.txt; VoiceStudio text or line map out of sync with engine/voicestudio.py; `jumlah_kata` in the
frontmatter not equal to the count; "BETUL APA BETUL?" not followed by a "PENONTON:" line; fewer than 3 spoken lines
between the last BETUL and KEPROK ATUH; "Anda"; DEMNNNN BRO said by anyone but Gufron (a labelled line).
WARN (fix, or say why in "Catatan untuk Tuan"): count outside 150 to 180; more than 2 turning-point exclamations (INAMA/ASKOLI/MAKOLI/MAQOLI/MUS ALAS KAKI/WA IYA KALI); more than 5
PENONTON moments; the last spoken line is not a question; a speaker missing from "Suara karakter" in skill/karakter.md;
Gufron presenting without "Muridku sekalian"; from episode 19 a missing requirement.md (screens Tuan records) beside
narasi.md (an em or en dash inside it is a FAIL).

Word count = the "## Naskah" section without its first paragraph (the note above the script), without "PENONTON:"
lines and without the "NAME:" labels. Exit code 1 when any file has a FAIL.

--copy = reading material, never a verdict: the opening lines, what is heard in the first 3 seconds (work/asr.json, or a
guess from the draft before recording), how many of the previous episodes open with the same word, and the closing lines.
--post = require caption.txt and research notes even for older scripts. Automatic from episode 35 and for any
episode with a caption or research section. Checks plain text, structure and tag coverage. Review the posts manually.

Meant for new scripts (16 on): episodes up to 13 predate some rules (BETUL/KEPROK spacing and "Muridku" since 14),
so their FAILs are history, not work to redo."""
import difflib
import glob
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voicestudio as vs

LABEL = re.compile(r'^([A-Z][A-Za-z]+):\s*(.*)$')
DASH = re.compile('[\u2013\u2014]')
WORD = re.compile(r'[0-9A-Za-z\u00C0-\u024F]')
POST_FROM = 35
BRAND = '#sambasku'
TAG = re.compile(r'(?<![\w#])#\w+')
# Pictographs, arrows, decorative shapes and emoji sequences, including keycaps.
POST_ICON = re.compile(r'[\u20e3\u2190-\u21ff\u231a-\u231b\u23e9-\u23fa\u25a0-\u27bf'
                       r'\u2900-\u297f\u2b00-\u2bff\ufe0f\U0001f000-\U0001faff]')


def section(md, head):
    """text under a level-2 heading, up to the next level-2 heading (None when missing)"""
    m = re.search(r'(?m)^%s[ \t]*$' % re.escape(head), md)
    if not m: return None
    b = md.find('\n## ', m.end())
    return md[m.end():b if b >= 0 else len(md)]


def script_lines(naskah):
    """spoken lines of the Naskah section: (speaker or None for the presenter, text); PENONTON kept as speaker"""
    naskah = re.split(r'(?m)^### ', naskah)[0]       # "### Naskah v1 (arsip)" and other sub-sections are not the script
    body = re.sub(r'(?m)^```.*$', '', naskah).strip('\n')
    paras = re.split(r'\n\s*\n', body, maxsplit=1)
    body = paras[1] if len(paras) > 1 and not LABEL.match(paras[0].strip().split('\n')[0]) else body
    out = []
    for ln in body.split('\n'):
        ln = ln.strip()
        if not ln or ln.startswith('#'): continue
        m = LABEL.match(ln)
        out.append((m.group(1).upper(), m.group(2)) if m else (None, ln))
    return out


def count_words(lines):
    return sum(1 for who, txt in lines if who != 'PENONTON' for w in txt.split() if WORD.search(w))


def voices(readme):
    sec = section(readme, '## Suara karakter') or ''
    return {m.group(1).upper() for m in re.finditer(r'(?m)^\|\s*\**([A-Za-z]+)\**\s*\|', sec)} - {'KARAKTER'}


GENDERS = {'pria', 'wanita'}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sprite_names(root):
    folder = os.path.join(root, 'asset_library', 'sprites')
    if not os.path.isdir(folder):
        return set()
    return {name for name in os.listdir(folder) if os.path.isdir(os.path.join(folder, name))}


def table_genders(readme):
    """name -> gender from the Karakter table; empty when the Jenis kelamin column is missing"""
    sec = section(readme, '## Karakter (pemeran)') or ''
    rows = []
    gender_at = None
    for line in sec.splitlines():
        if not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if cells[0].lower() == 'karakter':
            heads = [c.lower() for c in cells]
            gender_at = heads.index('jenis kelamin') if 'jenis kelamin' in heads else None
            continue
        if set(cells[0]) <= set('-: '):
            continue
        m = re.search(r'\*\*([A-Za-z]+)\*\*', cells[0])
        if not m or gender_at is None or gender_at >= len(cells):
            continue
        rows.append((m.group(1).lower(), cells[gender_at].lower()))
    return dict(rows)


def check_genders(root):
    """FAIL lines when sprites, characters.json and the karakter.md table disagree."""
    fails = []
    sprites = sprite_names(root)
    path = os.path.join(root, 'asset_library', 'characters.json')
    if not os.path.isfile(path):
        return ['Add asset_library/characters.json with gender pria or wanita for every sprite folder']
    try:
        data = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError):
        return ['asset_library/characters.json is not valid JSON']
    if not isinstance(data, dict):
        return ['asset_library/characters.json must be an object of character names']
    json_genders = {}
    for name, row in data.items():
        key = str(name).lower()
        gender = row.get('gender') if isinstance(row, dict) else None
        if gender not in GENDERS:
            fails.append('%s gender must be pria or wanita in asset_library/characters.json' % key)
        else:
            json_genders[key] = gender
        if key not in sprites:
            fails.append('%s is in characters.json but has no asset_library/sprites/%s folder' % (key, key))
    for name in sorted(sprites):
        if name not in data:
            fails.append('%s has a sprite folder but is missing from asset_library/characters.json' % name)
    readme_path = os.path.join(root, 'skill', 'karakter.md')
    try:
        table = table_genders(Path(readme_path).read_text(encoding='utf-8'))
    except OSError:
        fails.append('skill/karakter.md is missing')
        return fails
    if not table:
        fails.append('Add a Jenis kelamin column to the Karakter table in skill/karakter.md')
        return fails
    for name in sorted(sprites):
        if name not in table:
            fails.append('%s is missing from the Karakter table in skill/karakter.md' % name)
        elif name in json_genders and table[name] != json_genders[name]:
            fails.append('%s gender is %s in characters.json but %s in skill/karakter.md' % (name, json_genders[name], table[name]))
        elif table[name] not in GENDERS:
            fails.append('%s gender must be pria or wanita in skill/karakter.md' % name)
    return fails


def check_post(caption, research):
    """Match the final hashtag line to the source table, without fetching any URLs."""
    fails = []
    stamp = re.search(r'(?m)^Tanggal riset:[ \t]*(\d{4}-\d{2}-\d{2})[ \t]*$', research)
    try:
        date.fromisoformat(stamp.group(1) if stamp else '')
    except ValueError:
        fails.append('Add a valid research date under "## Riset media sosial" (Tanggal riset: YYYY-MM-DD)')
    if not re.search(r'(?m)^Arah caption:.*\w', research):
        fails.append('Explain the caption choice under "Arah caption:"')
    sources = 0
    supported = set()
    for line in research.splitlines():
        cells = [s.strip() for s in line.strip().strip('|').split('|')]
        if len(cells) != 3:
            continue
        source, finding, tags = cells
        if re.search(r'https?://[\w.-]+\.[a-zA-Z]+/[^\s)]+', source) and WORD.search(finding):
            sources += 1
            supported.update(t.casefold() for t in TAG.findall(tags))
    if not sources:
        fails.append('Add a public post URL and a finding to the research table')

    try:
        lines = caption.read_text(encoding='utf-8').strip().splitlines()
    except (OSError, UnicodeError):
        return fails + ['Missing or unreadable caption.txt (expected UTF-8 next to narasi.md)']
    body = '\n'.join(lines[:-1])
    tags = lines[-1].split() if lines else []
    if not any(c.isalpha() for c in TAG.sub('', body)):
        fails.append('Write the post in caption.txt above the hashtags')
    if DASH.search(body) or re.search(r'\bAnda\b', body):
        fails.append('Use "kamu" and avoid em/en dashes in caption.txt')
    for line_no, line in enumerate(lines, 1):
        if POST_ICON.search(line):
            fails.append('Remove icons and emoji from caption.txt line %d' % line_no)
    if TAG.search(body) or not all(TAG.fullmatch(t) for t in tags):
        fails.append('Keep all hashtags on the last line of caption.txt, separated by spaces')
    unique = {t.casefold() for t in tags}
    if tags.count(BRAND) != 1 or len(unique) != len(tags):
        fails.append('Include lowercase #sambasku once and do not repeat hashtags in caption.txt')
    for tag in sorted(unique - {BRAND} - supported):
        if TAG.fullmatch(tag):
            fails.append('No research row supports %s in caption.txt' % tag)
    return fails


def number_words(n):
    if n < 12:
        return 'nol satu dua tiga empat lima enam tujuh delapan sembilan sepuluh sebelas'.split()[n]
    if n < 20:
        return number_words(n - 10) + ' belas'
    for unit, name, single in [(1000, 'ribu', 'seribu'), (100, 'ratus', 'seratus'), (10, 'puluh', '')]:
        if n >= unit:
            q, r = divmod(n, unit)
            head = single if single and q == 1 else number_words(q) + ' ' + name
            return head + (' ' + number_words(r) if r else '')


def dialogue_words(text):
    """Keep word boundaries and actual numbers. Only normalize supported readings."""
    text = re.sub(r'\b00\.00(?=\s+wib\b)', 'nol nol', vs.clean(text).casefold())
    text = re.sub(r'\b(?:0|[1-9]\d{0,5})\b', lambda m: number_words(int(m[0])), text)
    return re.findall(r'\w+', text)


def check_voice(path, md, readme):
    """Check both text files and the line map without applying newer creative rules to archived dialogue."""
    fails = []
    if re.search(r'(?m)^## Naskah untuk (ElevenLabs|VoiceStudio)\s*$', md):
        fails.append('Keep voice scripts in elevenlabs.txt and voicestudio.txt only')
    scripts = {}
    for name in (vs.EL_FILE, vs.VS_FILE):
        try:
            scripts[name] = vs.read_script(Path(path).parent, name)
            if DASH.search(scripts[name]):
                fails.append('Replace em/en dashes in ' + name)
        except SystemExit as exc:
            fails.append(str(exc))
    el = scripts.get(vs.EL_FILE)
    if el:
        try:
            expected, table = vs.render(el, md, readme)
            if vs.VS_FILE in scripts and expected.rstrip('\n') != scripts[vs.VS_FILE].rstrip('\n'):
                fails.append('voicestudio.txt is out of sync: run python3 engine/voicestudio.py %s' % path)
            if vs.with_map(md, table) != md:
                fails.append('VoiceStudio line map is out of sync: run python3 engine/voicestudio.py %s' % path)
            if vs.ep_num(md) >= 10:
                presenter = re.search(r'(?m)^presenter:\s*(\w+)', md)
                default = presenter.group(1).upper() if presenter else 'GUFRON'
                display = [who or default for who, _ in spoken_lines(md)]
                speakers = [vs.char_of(vs.LABEL.match(line.strip()).group(1)) for line in el.splitlines() if line.strip()]
                if speakers != display:
                    fails.append('Match the number and order of speakers in elevenlabs.txt to "## Naskah" (skip PENONTON)')
                elif vs.ep_num(md) >= 23:
                    lines = [vs.LABEL.match(s.strip())[2] for s in el.splitlines() if s.strip()]
                    for i, ((_, shown), said) in enumerate(zip(spoken_lines(md), lines), 1):
                        if dialogue_words(shown) != dialogue_words(said):
                            fails.append('Dialogue %d differs in elevenlabs.txt: expected "%s", found "%s"'
                                         % (i, shown, vs.clean(said)))
        except SystemExit as exc:
            fails.append(str(exc))
    return fails, el


def check(path, readme, post=False):
    md = open(path, encoding='utf-8').read()
    fails, el = check_voice(path, md, readme)
    warns = []
    caption = Path(path).with_name('caption.txt')
    research = section(md, '## Riset media sosial')
    folder = re.match(r'(\d+)_', caption.parent.resolve().name)
    episode = max(vs.ep_num(md), int(folder.group(1)) if folder else 0)
    if post or episode >= POST_FROM or caption.exists() or research is not None:
        fails.extend(check_post(caption, research or ''))
    for k, ln in enumerate(md.split('\n'), 1):
        if DASH.search(ln): fails.append('baris %d: em/en dash, ganti dengan "-" atau koma' % k)
    naskah = section(md, '## Naskah')
    if naskah is None:
        fails.append('Missing "## Naskah"')
        return fails, warns, 0
    lines = script_lines(naskah)
    n = count_words(lines)
    fm = re.search(r'(?m)^jumlah_kata:\s*(\d+)', md)
    if fm and int(fm.group(1)) != n: fails.append('jumlah_kata %s, hitungan %d' % (fm.group(1), n))
    if not 150 <= n <= 180: warns.append('%d kata, di luar 150 sampai 180 (60 sampai 90 dtk)' % n)
    spoken = [(i, who, t) for i, (who, t) in enumerate(lines) if who != 'PENONTON']
    betul = [i for i, (who, t) in enumerate(lines) if 'BETUL APA BETUL' in t.upper() and who != 'PENONTON']
    for i in betul:
        if i + 1 >= len(lines) or lines[i + 1][0] != 'PENONTON':
            fails.append('"BETUL APA BETUL?" tidak langsung diikuti baris PENONTON: BETULLL!')
    keprok = [i for i, (who, t) in enumerate(lines) if 'KEPROK ATUH' in t.upper() and who != 'PENONTON']
    for kp in keprok:
        before = [b for b in betul if b < kp]
        if before:
            gap = sum(1 for i, who, t in spoken if before[-1] < i < kp)
            if gap < 3: fails.append('BETUL dan KEPROK hanya berjarak %d baris, minimal 3 (satu babak isi)' % gap)
    text = '\n'.join(t for who, t in lines)
    if re.search(r'\bAnda\b', text): fails.append('"Anda" di naskah, pakai "kamu"')
    for who, t in lines:
        if who and who != 'GUFRON' and 'DEMN' in t.upper(): fails.append('DEMNNNN BRO diucapkan %s, harus Gufron' % who.title())
    seru = len(re.findall(r'INAMA SYUDUDU|ASKULU|ASKOLI|MAKOLI|MAQOLI|MUS ALAS KAKI|WA IYA KALI', text.upper()))
    if seru > 2: warns.append('%d seruan titik balik (INAMA/ASKULU/MAKOLI/MAQOLI/MUS ALAS KAKI/WA IYA KALI), hemat: hanya di titik balik' % seru)
    # Eliminasi bertahap (masukan Tuan, 2026-12-24): dari episode 35, INAMA/MAQOLI tidak dipakai lagi; pengganti YAK BAYAK!, JAH GAJAH!, BUSSSSONG DIH!
    if episode >= 35 and re.search(r'INAMA SYUDUDU|MAQOLI INA', text.upper()):
        warns.append('seruan INAMA SYUDUDU/MAQOLI INA dieliminasi bertahap mulai episode 35: pakai YAK BAYAK!, JAH GAJAH! (ekspresif) atau BUSSSSONG DIH! (kebenaran), lihat skill/narasi.md')
    crowd = sum(1 for who, t in lines if who == 'PENONTON')
    if crowd > 5: warns.append('%d momen PENONTON, batasnya 5' % crowd)
    if spoken and '?' not in spoken[-1][2]:
        warns.append('kalimat terakhir bukan pertanyaan komentar: "%s"' % spoken[-1][2][:60])
    known = voices(readme)
    art = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')      # the web skill ZIP ships two characters
    for who in sorted({w for w, t in lines if w} & known):
        if not os.path.exists(os.path.join(art, '' if who == 'IBNUL' else who.lower(), 'bust_open.png')):
            fails.append('%s tidak punya sprite di paket ini: pakai karakter yang ada di engine/assets' % who.title())
    for who in sorted({w for w, t in lines if w and w != 'PENONTON'} - known):
        warns.append('%s belum ada di tabel "Suara karakter" skill/karakter.md' % who.title())
    if vs.ep_num(md) >= vs.TARGET_FROM and el:
        try:
            pmap = vs.profile_map(md, readme)
            chars = list(dict.fromkeys(vs.char_of(w) for w, _ in vs.runs(el, md)))
        except SystemExit:
            chars = []
        for c in chars:
            if not pmap.get(c):
                warns.append('%s belum punya profil VoiceStudio (tabel "Suara karakter" atau frontmatter voicestudio:)' % c.title())
        used = [pmap[c] for c in chars if pmap.get(c)]
        for p_ in sorted({p_ for p_ in used if used.count(p_) > 1}):
            warns.append('profil VoiceStudio %s dipakai dua karakter di episode ini: ganti satu lewat frontmatter voicestudio:' % p_)
    if vs.ep_num(md) >= REQUIREMENT_FROM:
        req = os.path.join(os.path.dirname(os.path.abspath(path)), 'requirement.md')
        if not os.path.exists(req):
            warns.append('requirement.md belum ada: layar yang harus direkam Tuan ditulis di sana (sejak %d)' % REQUIREMENT_FROM)
        else:
            for k, ln in enumerate(open(req, encoding='utf-8').read().split('\n'), 1):
                if DASH.search(ln): fails.append('requirement.md baris %d: em/en dash, ganti dengan "-" atau koma' % k)
    pres = re.search(r'(?m)^presenter:\s*(\w+)', md)
    if pres and pres.group(1).lower() == 'gufron' and 'Muridku sekalian' not in text:
        warns.append('presenter Gufron tanpa sapaan "Muridku sekalian"')
    return fails, warns, n


HOOK_S = 3.0               # the hook window (skill/copywriting.md)
HOOK_WORDS = 8             # words heard in it when the first line starts at once (measured 14 to 26: 7 to 10)
COPY_BACK = 5              # previous episodes the opening is compared with


def norm(w):
    return ''.join(ch for ch in w.lower() if ch.isalnum())


def spoken_lines(md):
    return [(who, t) for who, t in script_lines(section(md, '## Naskah') or '') if who != 'PENONTON']


def first_word(md):
    lines = spoken_lines(md)
    return norm(lines[0][1].split()[0]) if lines and lines[0][1].split() else ''


def previous(path, n=COPY_BACK):
    """narasi.md of the n episodes before this one, newest first: [(number, markdown)]"""
    ep = os.path.dirname(os.path.abspath(path)); out = []
    num = lambda d: int(m.group(1)) if (m := re.match(r'(\d+)_', os.path.basename(d))) else -1
    me = num(ep)
    for f in glob.glob(os.path.join(os.path.dirname(ep), '*', 'narasi.md')):
        k = num(os.path.dirname(f))
        if 0 <= k < me: out.append((k, f))
    return [(k, open(f, encoding='utf-8').read()) for k, f in sorted(out, reverse=True)[:n]]


def copy_report(path):
    """the COPY block: opening, first 3 seconds, repeated opening word, closing. No score, no exit code"""
    md = open(path, encoding='utf-8').read(); lines = spoken_lines(md)
    if not lines: return ['  COPY   naskah kosong']
    say = lambda x: '%s: %s' % (x[0] or 'PRESENTER', x[1])
    out = ['  COPY   pembuka   ' + say(lines[0])] + ['                   ' + say(x) for x in lines[1:2]]
    words = [w for _, t in lines for w in t.split() if WORD.search(w)]
    asr = os.path.join(os.path.dirname(os.path.abspath(path)), 'work', 'asr.json')
    if os.path.exists(asr):
        a = json.load(open(asr, encoding='utf-8')); heard = [x for x in a if x['t0'] < HOOK_S]
        out.append('         %g detik   "%s" (%d kata, dari asr.json)' % (HOOK_S, ' '.join(x['w'] for x in heard), len(heard)))
        if len(a) > 1: out.append('                   kata kedua mulai di %.2f dtk' % a[1]['t0'])
        k = min(20, len(a), len(words))
        if k and difflib.SequenceMatcher(None, ''.join(norm(x['w']) for x in a[:k]), ''.join(map(norm, words[:k]))).ratio() < 0.7:
            out.append('                   rekaman berbeda dari naskah ini: transkrip ulang, atau abaikan baris di atas')
    else:
        out.append('         %g detik   "%s" (perkiraan %d kata, belum ada rekaman: baca keras untuk memastikan)'
                   % (HOOK_S, ' '.join(words[:HOOK_WORDS]), HOOK_WORDS))
    prev = previous(path); same = [k for k, m in prev if first_word(m) and first_word(m) == first_word(md)]
    if same: out.append('         berulang  kata pertama "%s" juga membuka %d dari %d episode sebelumnya (%s)'
                        % (lines[0][1].split()[0].strip(',.!?'), len(same), len(prev), ', '.join(map(str, sorted(same)))))
    return out + ['         penutup   ' + say(x) if i == 0 else '                   ' + say(x) for i, x in enumerate(lines[-2:])]


REQUIREMENT_FROM = 19     # requirement.md beside narasi.md (screens Tuan records), Tuan since 19
KARAKTER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'skill', 'karakter.md')


def main():
    readme = Path(KARAKTER).read_text(encoding='utf-8')     # the "## Suara karakter" table lives there
    bad = False
    args = [a for a in sys.argv[1:] if a not in ('--copy', '--post', '--voice-only')]
    gender_fails = check_genders(ROOT)
    if gender_fails:
        print('characters: FAIL')
        for f in gender_fails: print('  FAIL', f)
        bad = True
    if '--voice-only' in sys.argv and ('--copy' in sys.argv or '--post' in sys.argv):
        raise SystemExit('Use --voice-only separately from --copy and --post')
    for p in args:
        if '--voice-only' in sys.argv:
            fails, _ = check_voice(p, Path(p).read_text(encoding='utf-8'), readme)
            print('%s: %s' % (p, 'FAIL' if fails else 'PASS'))
            for f in fails: print('  FAIL', f)
            bad |= bool(fails)
            continue
        fails, warns, n = check(p, readme, post='--post' in sys.argv)
        print('%s: %s (%d kata)' % (p, 'FAIL' if fails else 'WARN' if warns else 'PASS', n))
        for f in fails: print('  FAIL', f)
        for w in warns: print('  WARN', w)
        if '--copy' in sys.argv: print('\n'.join(copy_report(p)))
        bad |= bool(fails)
    if not args: print(__doc__)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
