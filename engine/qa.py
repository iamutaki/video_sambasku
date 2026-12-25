"""Automatic check of a finished video (assemble.py and capt.py run it on their output).
usage: python3 qa.py "Video.mp4" [more.mp4 ...]
Checks: 1080x1920 at 30 fps, an audio stream, duration = narration, loudness about -14 LUFS, true peak <= -1 dBTP
(small tolerance), audible from the first half second, no long silence, no black frames, and motion (SKILL.md
"Anti-diam"): no near-still run over 1.5 s outside WORK/timing.json "hold", second 0-1 not still. Writes a contact sheet to
WORK/frames/qa_<name>.jpg (one frame per scene) to look at. Exit code 1 if a check fails."""
import sys, os, re, json, subprocess
from pathlib import Path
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
    mv = motion(path)
    if mv:
        per, runs, still0, pct, cpm = mv
        ok(not runs, 'no still run over 1.5 s outside HOLD' + ('' if not runs else ' (at %s)' % ', '.join('%.0f-%.0f s' % r for r in runs)))
        ok(not still0, 'moving from the first second (hook)')
        import statistics
        h, m = statistics.mean(per[:3]), statistics.median(per)
        warn(h >= m, 'hook: second 0 to 3 moves %.2f, the median second %.2f' % (h, m))
        warn(pct < 8.0, 'near-still seconds %.1f%% (target < 8%%), %.1f big cuts per minute' % (pct, cpm))
    return res, dur


STILL = 0.6          # mean abs frame difference (0..255) per second in the content zone below this = near-still


def motion(path):
    """per-second motion in the content zone: video at 108x192, 10 fps, grey, rows 27..125 (y 270..1250)"""
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'hqdn3d=6:4:9:9,scale=108:192,fps=10,format=gray', '-f', 'rawvideo', '-'],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8)
    n = len(a) // (108 * 192)
    if n < 20: return None
    f = a[:n * 108 * 192].reshape(n, 192, 108)[:, 27:125].astype(np.float32)
    d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))                      # frame k -> k+1
    secs = len(d) // 10; per = [float(d[s * 10:(s + 1) * 10].mean()) for s in range(secs)]
    cuts = int((d > 25).sum())
    try: hold = json.load(open(C.WORK + 'timing.json')).get('hold', [])
    except Exception: hold = []
    held = lambda s: any(a_ - 0.5 <= s and s + 1 <= b_ + 0.5 for a_, b_ in hold)
    runs = []; s = 0
    while s < secs:
        if per[s] < STILL and not held(s):
            e = s
            while e + 1 < secs and per[e + 1] < STILL and not held(e + 1): e += 1
            if e - s + 1 >= 2: runs.append((s, e + 1))
            s = e + 1
        else: s += 1
    still = sum(1 for v in per if v < STILL)
    return per, runs, per[0] < STILL, 100.0 * still / max(1, secs), cuts / (secs / 60.0)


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
        path = Path(p)
        stat = path.stat()
        res, dur = check(p)
        print('QA', os.path.basename(p))
        for s, m in res: print('  %-4s %s' % (s, m))
        print('  contact sheet', contact(p, dur))
        failed = any(s == 'FAIL' for s, _ in res)
        if path.resolve().parent == Path(C.WORK).resolve() and path.suffix == '.mp4':
            receipt = {'file': [path.name, stat.st_size, stat.st_mtime_ns], 'pass': not failed,
                       'warnings': [m for s, m in res if s == 'WARN']}
            path.with_suffix('.qa.json').write_text(json.dumps(receipt, indent=2))
        bad |= failed
    sys.exit(1 if bad else 0)
