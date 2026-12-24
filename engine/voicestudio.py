"""Build plain voicestudio.txt and its line-to-voice table from elevenlabs.txt.

    python3 engine/voicestudio.py videos/NN_slug/narasi.md [--print]

Only the dialogue belongs in the text file. The table stays in narasi.md so that
pasting a turn into VoiceStudio never reads out a label, profile or instruction.
Keep pauses within turns, replacing [long pause] with an ellipsis. From episode
19, use the profile map and reduce emphatic capitals for OmniVoice.
"""
from pathlib import Path
import os
import re
import sys

EL_FILE = 'elevenlabs.txt'
VS_FILE = 'voicestudio.txt'
MAP_HEAD = '### Giliran VoiceStudio'
LABEL = re.compile(r'^([A-Z][A-Za-z0-9]+):\s*(.*)$')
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


def read_script(folder, name):
    path = Path(folder) / name
    try:
        text = path.read_text(encoding='utf-8')
    except (OSError, UnicodeError) as exc:
        raise SystemExit(f'Cannot read {path} as UTF-8') from exc
    if not text.strip():
        raise SystemExit(f'{name} is empty')
    if '```' in text or re.search(r'(?m)^#+\s', text):
        raise SystemExit(f'Remove Markdown headings and fences from {name}')
    return text


def clean(text):
    text = re.sub(r'\[\s*long pause\s*\]', '\x00', text, flags=re.I)
    text = re.sub(r'\[[^\]]*\]', '', text)
    text = re.sub(r'\s+([?!.,])', r'\1', text)
    text = re.sub(r'\s*\x00', ' ...', text)          # the long pause: " ..." after the question
    return re.sub(r'\s{2,}', ' ', text).strip()


def runs(block, md):
    """Group consecutive lines of a speaker, preserving pauses within the turn."""
    single = 0 < ep_num(md) < 8  # Early monologues include literal phrases such as "Misalnya:".
    out = []
    pend = 0
    for raw in block.splitlines():
        if not raw.strip():
            pend += 1
            continue
        if single:
            who = 'Narrator'
            txt = clean(re.sub(r'^(Mamaguf|Narrator):\s*', '', raw.strip()))
        else:
            m = LABEL.match(raw.strip())
            if not m:
                raise SystemExit('Missing speaker label in elevenlabs.txt: %r' % raw)
            who, txt = m.group(1), clean(m.group(2))
            if who.upper() == 'PENONTON' or LABEL.match(txt):
                raise SystemExit('Unexpected speaker label in elevenlabs.txt: %r' % raw)
        if not txt or '[' in txt or ']' in txt:
            raise SystemExit('Empty line of dialogue or malformed tags in elevenlabs.txt: %r' % raw)
        if out and out[-1][0] == who:
            out[-1][1].extend([''] * pend)
        else:
            out.append((who, []))
        out[-1][1].append(txt)
        pend = 0
    if not out:
        raise SystemExit('No dialogue in elevenlabs.txt')
    return out


def render(block, md, karakter=None):
    """Return speech and a separate Markdown table with 1-based line ranges."""
    targeted = ep_num(md) >= TARGET_FROM
    profiles = profile_map(md, karakter) if targeted else {}
    table = [MAP_HEAD, '| Baris di `voicestudio.txt` | Pembicara | Profil |', '|---|---|---|']
    lines = []
    for who, turn in runs(block, md):
        if lines:
            lines.extend(['', ''])
        first = len(lines) + 1
        lines.extend(speakable(t) if targeted else t for t in turn)
        span = str(first) if first == len(lines) else f'{first}-{len(lines)}'
        profile = profiles.get(char_of(who))
        target = f'`{profile}`' if profile else ('(belum ada profil)' if targeted else '-')
        table.append(f'| {span} | {NAMES.get(who, who)} | {target} |')
    return '\n'.join(lines) + '\n', '\n'.join(table)


def with_map(md, table):
    """Replace just the generated table. Never replace the surrounding recording notes."""
    pattern = r'(?m)^' + re.escape(MAP_HEAD) + r'[ \t]*(?:\n\|[^\n]*)*'
    if re.search(pattern, md):
        return re.sub(pattern, lambda _: table, md, count=1)
    anchor = re.search(r'(?m)^## File suara[ \t]*$', md)
    if not anchor:
        raise SystemExit('Missing "## File suara" in narasi.md')
    end = md.find('\n## ', anchor.end())
    if end < 0:
        return md.rstrip() + '\n\n' + table + '\n'
    return md[:end].rstrip() + '\n\n' + table + '\n' + md[end:]


def main():
    args = [a for a in sys.argv[1:] if a != '--print']
    if len(args) != 1 or Path(args[0]).name not in ('narasi.md', EL_FILE):
        raise SystemExit(__doc__)
    folder = Path(args[0]).parent
    path = folder / 'narasi.md'
    md = path.read_text(encoding='utf-8')
    speech, table = render(read_script(folder, EL_FILE), md)
    if '--print' in sys.argv:
        sys.stdout.write(speech)
        return
    updated = with_map(md, table)
    (folder / VS_FILE).write_text(speech, encoding='utf-8')
    if updated != md:
        path.write_text(updated, encoding='utf-8')
    print(f'{folder / VS_FILE}: {len(table.splitlines()) - 3} turns')


if __name__ == '__main__':
    main()
