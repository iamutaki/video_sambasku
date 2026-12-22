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
already), or only printed with --print. Run it again after every change to the ElevenLabs template."""
import re
import sys

EL_HEAD = '## Naskah untuk ElevenLabs'
VS_HEAD = '## Naskah untuk VoiceStudio'
LABEL = re.compile(r'^([A-Z][A-Za-z]+):\s*(.*)$')
NAMES = {'Narrator': 'Narrator (Gufron, suara narator)', 'Mamaguf': 'Mamaguf (Gufron, suara penjelas)'}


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


def section(block):
    rs = runs(block)
    voices = []
    for who, _ in rs:
        if who not in voices:
            voices.append(who)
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


def main():
    path = sys.argv[1]
    md = open(path, encoding='utf-8').read()
    sec = section(el_block(md))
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
