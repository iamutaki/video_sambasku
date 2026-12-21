"""Automatic check of a finished video (assemble.py and capt.py run it on their output).
usage: python3 qa.py "Video.mp4" [more.mp4 ...]
Checks: 1080x1920 at 30 fps, an audio stream, duration = narration, loudness about -14 LUFS, true peak <= -1 dBTP
(small tolerance), audible from the first half second, no long silence, no black frames. Writes a contact sheet to
WORK/frames/qa_<name>.jpg (one frame per scene) to look at. Exit code 1 if a check fails."""
import sys, os, re, json, subprocess
import config as C


def probe(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate:format=duration',
                        '-of', 'json', p], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def ff(p, af, extra=()):
    return subprocess.run(['ffmpeg', '-hide_banner', '-nostats', *extra, '-i', p, '-af', af, '-vn', '-f', 'null', '-'],
                          capture_output=True, text=True).stderr


def check(path):
    res = []
    ok = lambda c, msg: res.append(('PASS' if c else 'FAIL', msg))
    warn = lambda c, msg: res.append(('PASS' if c else 'WARN', msg))
    j = probe(path); st = j['streams']; dur = float(j['format']['duration'])
    v = next((s for s in st if s['codec_type'] == 'video'), None); a = any(s['codec_type'] == 'audio' for s in st)
    ok(v and v['width'] == 1080 and v['height'] == 1920, 'video 1080x1920 (%sx%s)' % (v and v['width'], v and v['height']))
    ok(v and v['r_frame_rate'] in ('30/1', '30000/1000'), 'frame rate 30 (%s)' % (v and v['r_frame_rate']))
    ok(a, 'audio stream present')
    nd = C.duration(C.find_audio())
    ok(abs(dur - nd) < 0.25, 'duration %.2f s = narration %.2f s' % (dur, nd))
    if a:
        e = ff(path, 'ebur128=peak=true')
        I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', e)[-1])
        ok(abs(I + 14) <= 1.0, 'loudness %.1f LUFS (target -14)' % I)
        ok(tp <= -0.8, 'true peak %.1f dBTP (ceiling -1)' % tp)
        s0 = ff(path, 'volumedetect', ('-t', '0.5'))
        m0 = float(re.findall(r'mean_volume:\s+(-?[\d.]+) dB', s0)[-1])
        ok(m0 > -45, 'audible from the start (first 0.5 s: %.1f dB)' % m0)
        sil = [float(x) for x in re.findall(r'silence_duration:\s+([\d.]+)', ff(path, 'silencedetect=n=-50dB:d=1.0'))]
        warn(not sil, 'no silence over 1 s' + ('' if not sil else ' (found %s s)' % ', '.join('%.1f' % x for x in sil)))
    bl = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vf', 'blackdetect=d=0.15:pix_th=0.06', '-an',
                         '-f', 'null', '-'], capture_output=True, text=True).stderr
    bk = re.findall(r'black_start:([\d.]+)', bl)
    ok(not bk, 'no black frames' + ('' if not bk else ' (at %s s)' % ', '.join(bk)))
    return res, dur


def contact(path, dur):
    """one frame from the middle of each scene, 6 per row"""
    from PIL import Image
    try:
        bnd = C.load_targets()
        ts = [(a + b) / 2 for a, b in zip([0.0] + bnd, bnd + [dur])]
    except Exception:
        ts = [dur * (k + 0.5) / 10 for k in range(10)]
    tiles = []
    for t in ts:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.2f' % t, '-i', path, '-frames:v', '1', '-vf', 'scale=270:480',
                              '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        if len(raw) == 270 * 480 * 3: tiles.append(Image.frombytes('RGB', (270, 480), raw))
    cols = 6; rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 276, rows * 486), (20, 20, 20))
    for k, im in enumerate(tiles): sheet.paste(im, ((k % cols) * 276 + 3, (k // cols) * 486 + 3))
    os.makedirs(C.WORK + 'frames', exist_ok=True)
    out = C.WORK + 'frames/qa_' + os.path.splitext(os.path.basename(path))[0].replace(' ', '_') + '.jpg'
    sheet.save(out, quality=85); return out


if __name__ == '__main__':
    bad = False
    for p in sys.argv[1:]:
        res, dur = check(p)
        print('QA', os.path.basename(p))
        for s, m in res: print('  %-4s %s' % (s, m))
        print('  contact sheet', contact(p, dur))
        bad |= any(s == 'FAIL' for s, _ in res)
    sys.exit(1 if bad else 0)
