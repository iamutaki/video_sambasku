"""Listening test of VoiceStudio TTS engines on the same episode lines (e.g. OmniVoice against VoxCPM2).

    ~/.pyenv/versions/3.12.9/bin/python engine/vs_abtest.py 19            # run from content_video/
        --lines 1,2,6,13,18,25,27   line numbers as `vs_generate.py NN --dry` lists them (default: picked below)
        --steps 16                  diffusion steps         --force   generate again even when the clip is there
        --page                      only rebuild the comparison page

Generates the lines with the engine that is ACTIVE in VoiceStudio now (switching engines is done in the app,
Settings > Models; the MCP server cannot do it), each line with its character's profile (gufron, orang_1..5, from
voicestudio.profile_map, as vs_generate.py). When the active engine takes a style instruction (expression_caps
emotion is not "none", e.g. VoxCPM2 "direction"), the line's ElevenLabs tags go along as `instruct`
("[shouting]" -> "shouting"); OmniVoice gets none (its instruct is a voice-design field).

Run it with a Python that has openai-whisper (pyenv 3.12.9): every clip is transcribed (language id) and scored
against the text that was sent: `kata` = share of script words heard in order, `huruf` = letter similarity without
spaces (Whisper spells Sambas words its own way: SYUDUDU -> "suruduh"), `tambahan` = words heard that are not in the
script (e.g. "Nanti" leaking from a clone reference). Without whisper the clips are still made, unscored.

Output: input/voicestudio/abtest/<engine>/NN_char.wav + manifest.json, and input/voicestudio/abtest/index.html,
which puts every engine tested so far side by side (audio player, transcript, score, generation time). Open the page
and listen: the score catches misreadings, only the ear judges expression."""
import base64
import difflib
import html
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voicestudio as vs  # noqa: E402
import vs_generate as g  # noqa: E402

TAG = re.compile(r'\[([^\]]+)\]')


def pick(els):
    """hook, first other speaker, one plain explaining line, BETUL, turning-point exclamation, KEPROK, last line"""
    n = len(els)
    up = [ln.upper() for _, ln, _, _ in els]
    pres = els[0][0]
    want = [0]
    want += [i for i in range(n) if els[i][0] != pres][:1]
    want += [i for i in range(n) if 'BETUL APA BETUL' in up[i]][:1]
    want += [i for i in range(n) if g.SERU.search(up[i])][:1]
    want += [i for i in range(n) if 'KEPROK' in up[i]][:1]
    plain = [i for i in range(3, n - 1) if els[i][0] == pres and i not in want and '!' not in els[i][1]]
    want += plain[len(plain) // 3: len(plain) // 3 + 1]
    want += [n - 1]
    return sorted(set(want))


def words(t):
    return re.findall(r"[a-z0-9]+", t.lower().replace('-', ' '))


def score(sent, heard):
    """(kata, huruf, tambahan): word share heard in order, letter similarity without spaces (so "diaplikasi" and
    Sambas words Whisper spells its own way are not counted as missing), extra words"""
    a, b = words(sent), words(heard)
    huruf = round(difflib.SequenceMatcher(None, ''.join(a), ''.join(b), autojunk=False).ratio(), 2)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    hit = sum(bl.size for bl in sm.get_matching_blocks())
    extra = [w for op, i1, i2, j1, j2 in sm.get_opcodes() if op in ('insert', 'replace') for w in b[j1:j2]]
    return round(hit / max(1, len(a)), 2), huruf, extra


def page(root):
    engines = sorted(d for d in os.listdir(root) if os.path.isfile(os.path.join(root, d, 'manifest.json')))
    mans = {e: json.load(open(os.path.join(root, e, 'manifest.json'), encoding='utf-8')) for e in engines}
    rows = {}
    for e, m in mans.items():
        for c in m['clips']:
            rows.setdefault(c['line'], c)
    esc = html.escape
    out = ['<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><title>Uji dengar engine VoiceStudio</title>',
           '<style>body{font:15px/1.45 -apple-system,system-ui,sans-serif;margin:24px;color:#1b1f2a;background:#f6f7f9}'
           'table{border-collapse:collapse;width:100%;background:#fff}td,th{border:1px solid #dde1e7;padding:10px;'
           'vertical-align:top;text-align:left}th{background:#0b1430;color:#fff}.tag{color:#6b7280;font-size:13px}'
           '.ok{color:#0a7d38;font-weight:600}.bad{color:#b42318;font-weight:600}audio{width:260px}'
           '.heard{font-size:13px;color:#374151}</style></head><body>',
           '<h1>Uji dengar engine VoiceStudio</h1>',
           '<p>Baris yang sama, profil suara yang sama per karakter. <b>kata</b> = bagian kata naskah yang terdengar '
           'urut (Whisper), <b>huruf</b> = kemiripan huruf tanpa spasi (seruan Sambas yang dieja lain oleh Whisper '
           'tidak dianggap hilang), <b>tambahan</b> = kata yang tidak ada di naskah. Hijau = huruf 0,90 ke atas dan '
           'tanpa tambahan. Skor hanya menangkap salah baca; ekspresi dinilai dengan telinga.</p>',
           '<table><tr><th>#</th><th>Baris</th>' + ''.join(
               '<th>%s<br><span style="font-weight:400;font-size:12px">%s</span></th>' % (
                   esc(e), esc(mans[e].get('engine_name', ''))) for e in engines) + '</tr>']
    for line in sorted(rows):
        c0 = rows[line]
        out.append('<tr><td>%d</td><td><b>%s</b> (%s)<br>%s<br><span class="tag">%s</span></td>' % (
            line, esc(c0['char'].title()), esc(c0['profile']), esc(c0['text']), esc(' '.join(c0['tags']))))
        for e in engines:
            c = next((x for x in mans[e]['clips'] if x['line'] == line), None)
            if not c:
                out.append('<td>-</td>')
                continue
            sc, hu = c.get('kata'), c.get('huruf', 0)
            cls = 'ok' if sc is not None and hu >= 0.9 and not c.get('tambahan') else 'bad'
            out.append('<td><audio controls preload="none" src="%s/%s"></audio><br>%s<span class="heard">%s</span>'
                       '<br><span class="tag">instruct: %s; %.1f dtk audio, %.1f dtk generate</span></td>' % (
                           esc(e), esc(c['file']),
                           ('<span class="%s">kata %.2f, huruf %.2f%s</span><br>' % (
                               cls, sc, hu, (', tambahan: ' + esc(' '.join(c['tambahan']))) if c.get('tambahan') else ''))
                           if sc is not None else '', esc(c.get('heard', '')), esc(c.get('instruct') or '-'),
                           c.get('dur', 0), c.get('gen', 0)))
        out.append('</tr>')
    out.append('</table></body></html>')
    p = os.path.join(root, 'index.html')
    open(p, 'w', encoding='utf-8').write('\n'.join(out))
    return p


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    opt = lambda k, d: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
    if not args:
        raise SystemExit(__doc__)
    ep = g.episode_dir(args[0] if args[0] != 'episode' else args[1])
    root = os.path.join(ep, 'input', 'voicestudio', 'abtest')
    if '--page' in sys.argv:
        print(page(root))
        return
    md = open(os.path.join(ep, 'narasi.md'), encoding='utf-8').read()
    block = g.voice_script(ep, md)
    els = g.el_lines(block)
    m = re.search(r'(?m)^presenter:\s*(\w+)', md)
    nas = g.naskah_lines(md, (m.group(1) if m else 'gufron').upper())
    if len(els) != len(nas):
        raise SystemExit('jumlah baris beda: ElevenLabs %d, Naskah %d' % (len(els), len(nas)))
    raw_el = [r for r in block.splitlines() if r.strip()]
    lines = [int(x) - 1 for x in opt('--lines', '').split(',') if x] or pick(els)

    mcp = g.MCP().start()
    eng = mcp.call('list_engines')['tts']
    active = eng['active']
    be = next((b for b in eng['backends'] if b['id'] == active), {})
    emo = (be.get('expression_caps') or {}).get('emotion', 'none')
    voices = {v['name'].casefold(): v for v in mcp.call('list_voices')}
    pmap = vs.profile_map(md)
    d = os.path.join(root, active)
    os.makedirs(d, exist_ok=True)
    mp = os.path.join(d, 'manifest.json')
    old = {c['line']: c for c in json.load(open(mp, encoding='utf-8'))['clips']} if os.path.exists(mp) else {}
    try:
        import whisper
        wm = whisper.load_model(os.environ.get('SAMBASKU_WHISPER_MODEL', 'turbo'), device='cpu')
    except ImportError:
        wm = None
        print('openai-whisper tidak ada di Python ini: klip dibuat tanpa skor')
    print('engine aktif: %s (%s), ekspresi: %s' % (active, be.get('display_name', ''), emo))
    clips, steps = [], int(opt('--steps', 16))
    for i in lines:
        who, _, _, _ = els[i]
        prof = pmap.get(who, '')
        v = voices.get(prof.casefold()) if prof else None
        if not v:
            raise SystemExit('baris %d: %s belum punya profil VoiceStudio' % (i + 1, who.title()))
        tags = [t.strip() for t in TAG.findall(raw_el[i]) if t.strip().lower() != 'long pause']
        text = vs.speakable(nas[i][1])
        instruct = ', '.join(tags) if (tags and emo != 'none') else None
        name = '%02d_%s.wav' % (i + 1, who.lower())
        c = dict(line=i + 1, char=who.lower(), profile=v['name'], text=text, tags=['[%s]' % t for t in tags],
                 instruct=instruct, file=name, steps=steps)
        prev = old.get(i + 1)
        if prev and os.path.exists(os.path.join(d, name)) and '--force' not in sys.argv and \
                all(prev.get(k) == c[k] for k in ('text', 'profile', 'instruct', 'steps')):
            c = prev
        else:
            kw = dict(text=text, profile_id=v['id'], language='id', steps=steps)
            if instruct:
                kw['instruct'] = instruct
            t0 = time.time()
            r = mcp.call('generate_speech', **kw)
            open(os.path.join(d, name), 'wb').write(base64.b64decode(r['wav_base64']))
            c.update(dur=r.get('audio_duration_s', 0), gen=r.get('generation_time_s', round(time.time() - t0, 1)))
        if wm is not None and 'heard' not in c:
            c['heard'] = wm.transcribe(os.path.join(d, name), language='id', fp16=False,
                                       condition_on_previous_text=False)['text'].strip()
        if 'heard' in c:
            c['kata'], c['huruf'], c['tambahan'] = score(text, c['heard'])
        clips.append(c)
        print('%2d %-7s kata %-4s huruf %-4s tambahan %-18s %s' % (c['line'], who.title(), c.get('kata', '-'), c.get('huruf', '-'),
                                                       ' '.join(c.get('tambahan', [])) or '-', c.get('heard', '')))
    json.dump(dict(engine=active, engine_name=be.get('display_name', ''), emotion=emo, clips=clips),
              open(mp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(page(root))


if __name__ == '__main__':
    main()
