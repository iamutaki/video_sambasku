"""Write the VoiceStudio template of an episode narration from its ElevenLabs template.

    python3 engine/voicestudio.py videos/11_usulkan_karya/narasi.md [--print]

VoiceStudio (the local app) reads EVERYTHING it is given: an ElevenLabs audio tag like [excited] or a speaker label
like "Narrator:" would be spoken as words. So the VoiceStudio template is never typed by hand: this script takes the
first code block under "## Naskah untuk ElevenLabs" and
  - drops every [tag] (emotion, accent, pause); [long pause] becomes "..." so the pause stays,
  - drops the "Speaker:" label and splits the lines into one code block per speaker run (one paste = one voice),
  - keeps the words exactly (KAPITAL for stress, é for the Sambas e, E-ay for AI, blank lines for pauses),
  - fails if any "[", "]" or speaker label is left.
The result is written as "## Naskah untuk VoiceStudio" right after the ElevenLabs section (replaced when it is there
already), or only printed with --print. Run it again after every change to the ElevenLabs template.

From episode 19 (TARGET_FROM) every block also names its VoiceStudio voice profile (the "person target": gufron,
orang_1 ... orang_5), from the column "Profil VoiceStudio" of "Suara karakter" in skill/karakter.md, overridden per
episode by the frontmatter line `voicestudio: santri=orang_4, baim=orang_2`; and KAPITAL words are lowered, because
the OmniVoice engine misreads them (speakable()). engine/vs_generate.py generates from the same map."""
import os
import re
import sys

EL_HEAD = '## Naskah untuk ElevenLabs'
VS_HEAD = '## Naskah untuk VoiceStudio'
LABEL = re.compile(r'^([A-Z][A-Za-z]+):\s*(.*)$')
NAMES = {'Narrator': 'Narrator (Gufron, suara narator)', 'Mamaguf': 'Mamaguf (Gufron, suara penjelas)'}
ALIAS = {'MAMAGUF': 'GUFRON', 'NARRATOR': 'GUFRON'}       # ElevenLabs voice labels that are a character's voice
TARGET_FROM = 19                                          # episodes from here name the VoiceStudio profile per block
ACRONYMS = {'UMKM', 'SQLITE', 'GADM', 'URL', 'API', 'PDF', 'GPS', 'KTP', 'SMP', 'SMA', 'UGM', 'ASN', 'OTP', 'APK',
            'PNG', 'JPG', 'CTA', 'FAQ', 'BPS', 'NIK'}    # caps words of 3+ letters that stay as they are (2-letter: all)
KARAKTER = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'skill', 'karakter.md')


def char_of(label):
    return ALIAS.get(label.upper(), label.upper())


def ep_num(md):
    m = re.search(r'(?m)^episode:\s*(\d+)', md or '')
    return int(m.group(1)) if m else 0


def speakable(txt):
    """text for OmniVoice: no [tags], KAPITAL words of 3+ letters lowered (sentence starts stay capital), acronyms in
    ACRONYMS and 2-letter caps (HP, AI, WA) kept. 2026-12-23: "BUTUH KAMU" came out "biar Tuhan kamu" plus invented
    words; lowered it was read exactly."""
    t = re.sub(r'\s{2,}', ' ', re.sub(r'\[[^\]]*\]', '', txt)).strip()

    def low(m):
        w = m.group(0)
        if w in ACRONYMS:
            return w
        start = m.start() == 0 or re.search(r'[.!?]\s*$', t[:m.start()])
        return w.capitalize() if start else w.lower()
    return re.sub(r'(?<![A-Za-z])[A-Z]{3,}(?![a-z])', low, t)


def profile_map(md='', karakter=None):
    """{CHAR: profile name} from the table "Suara karakter" (column "Profil VoiceStudio"), then the episode's
    frontmatter `voicestudio: char=profile, ...`; '' = no profile yet"""
    k_md = karakter if karakter is not None else open(KARAKTER, encoding='utf-8').read()
    i = k_md.find('## Suara karakter')
    rows = [[c.strip() for c in ln.strip().strip('|').split('|')]
            for ln in k_md[i:].split('\n\n', 2)[1].split('\n') if ln.strip().startswith('|')] if i >= 0 else []
    out = {}
    if rows and 'profil voicestudio' in [h.lower() for h in rows[0]]:
        k = [h.lower() for h in rows[0]].index('profil voicestudio')
        for r in rows[2:]:
            val = re.sub(r'[*`]', '', r[k]).strip() if len(r) > k else ''
            out[re.sub(r'[*`]', '', r[0]).strip().upper()] = '' if (not val or val.startswith('(')) else val.split()[0]
    m = re.search(r'(?m)^voicestudio:\s*(.+)$', md or '')
    for kv in (m.group(1).split(',') if m else []):
        c, _, p = kv.partition('=')
        if c.strip():
            out[char_of(c.strip())] = p.strip()
    return out


def el_block(md):
    i = md.find(EL_HEAD)
    if i < 0:
        raise SystemExit('tidak ada bagian "%s" di naskah' % EL_HEAD)
    m = re.search(r'```[^\n]*\n(.*?)\n```', md[i:], re.S)
    if not m:
        raise SystemExit('bagian ElevenLabs belum punya blok kode naskah')
    return m.group(1)


def clean(text):
    text = re.sub(r'\[\s*long pause\s*\]', '\x00', text, flags=re.I)
    text = re.sub(r'\[[^\]]*\]', '', text)
    text = re.sub(r'\s+([?!.,])', r'\1', text)
    text = re.sub(r'\s*\x00', ' ...', text)          # the long pause: " ..." after the question
    return re.sub(r'\s{2,}', ' ', text).strip()


def runs(block):
    """[(speaker, [lines incl. '' for pauses])], consecutive lines of one speaker together"""
    out = []
    pend = 0                                       # blank lines seen since the last spoken line
    for raw in block.split('\n'):
        if not raw.strip():
            pend += 1
            continue
        m = LABEL.match(raw.strip())
        if not m:
            raise SystemExit('baris tanpa label pembicara: %r' % raw)
        who, txt = m.group(1), clean(m.group(2))
        if not txt:
            continue
        if out and out[-1][0] == who:
            out[-1][1].extend([''] * min(pend, 2))
        else:
            out.append((who, []))
        out[-1][1].append(txt)
        pend = 0
    return out


def section(block, md=None):
    rs = runs(block)
    voices = []
    for who, _ in rs:
        if who not in voices:
            voices.append(who)
    if ep_num(md) >= TARGET_FROM:
        return section_targets(rs, voices, profile_map(md))
    lines = [VS_HEAD,
             'Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah '
             'naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio '
             'membacakan semuanya. Emosi dan logat diatur dari pilihan suara/preset di VoiceStudio; ejaan é, KAPITAL, '
             'dan baris kosong (jeda) tetap. Tempel **satu blok = satu suara**, urut dari atas.',
             '',
             'Suara yang dipakai: ' + ', '.join('**%s**' % NAMES.get(v, v) for v in voices) + '.',
             '']
    for k, (who, ls) in enumerate(rs, 1):
        lines += ['%d. **%s**' % (k, NAMES.get(who, who)), '', '```'] + ls + ['```', '']
    body = '\n'.join(lines)
    code = '\n'.join(re.findall(r'```\n(.*?)\n```', body, re.S))
    bad = [ln for ln in code.split('\n') if '[' in ln or ']' in ln or LABEL.match(ln)]
    if bad:
        raise SystemExit('masih ada tag atau label di template VoiceStudio: %r' % bad[:3])
    return body


def section_targets(rs, voices, pmap):
    """episode 19 on: every block names its VoiceStudio profile, KAPITAL lowered"""
    tgt = lambda who: '`%s`' % pmap[char_of(who)] if pmap.get(char_of(who)) else '(belum ada profil)'  # noqa: E731
    lines = [VS_HEAD,
             'Dibuat otomatis oleh `engine/voicestudio.py` dari naskah ElevenLabs di atas: jangan diedit tangan, ubah '
             'naskah ElevenLabs lalu jalankan ulang. Tanpa `[tag]` dan tanpa label pembicara, karena VoiceStudio '
             'membacakan semuanya; kata KAPITAL dikecilkan karena engine OmniVoice salah membacanya. Generate otomatis: '
             '`/start-voicestudio episode NN` (`engine/vs_generate.py`, per baris dari bagian Naskah). Tempel manual: '
             '**satu blok = satu suara**, pakai profil yang tertulis di judul blok, urut dari atas.',
             '',
             'Target suara (profil VoiceStudio): ' + ', '.join('**%s** = %s' % (NAMES.get(v, v), tgt(v)) for v in voices) + '.',
             '']
    for k, (who, ls) in enumerate(rs, 1):
        lines += ['%d. **%s** -> %s' % (k, NAMES.get(who, who), tgt(who)), '', '```'] + [speakable(x) for x in ls] + ['```', '']
    body = '\n'.join(lines)
    code = '\n'.join(re.findall(r'```\n(.*?)\n```', body, re.S))
    bad = [ln for ln in code.split('\n') if '[' in ln or ']' in ln or LABEL.match(ln)]
    if bad:
        raise SystemExit('masih ada tag atau label di template VoiceStudio: %r' % bad[:3])
    return body


def main():
    path = sys.argv[1]
    md = open(path, encoding='utf-8').read()
    sec = section(el_block(md), md)
    if '--print' in sys.argv:
        print(sec)
        return
    if VS_HEAD in md:                               # replace the old one: up to the next level-2 heading
        a = md.index(VS_HEAD)
        b = md.find('\n## ', a + len(VS_HEAD))
        md = md[:a] + sec.rstrip('\n') + '\n' + (md[b:] if b >= 0 else '')
    else:                                           # insert after the ElevenLabs section
        a = md.index(EL_HEAD)
        b = md.find('\n## ', a + len(EL_HEAD))
        md = (md[:b] + '\n\n' + sec.rstrip('\n') + md[b:]) if b >= 0 else (md.rstrip('\n') + '\n\n' + sec)
    md = re.sub(r'\n{3,}(## )', r'\n\n\1', md)
    open(path, 'w', encoding='utf-8').write(md)
    print('%s: %s ditulis (%d blok)' % (path, VS_HEAD, sec.count('```') // 2))


if __name__ == '__main__':
    main()
