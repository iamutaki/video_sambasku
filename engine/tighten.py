"""Shorten the narration's long pauses BEFORE anything else (transcribe, analyze_audio, speakers): a tighter voice
track is the cheapest way to a shorter video (SKILL.md "Durasi"). Run it once, right after the audio arrives.

usage: python3 tighten.py [--max 0.55] [--keep-over 1.2] [--keep T ...] [--dry]
  --max        every pause longer than this becomes this long (default 0.55 s): its middle is cut, the breath
               edges stay, with 15 ms crossfades
  --keep-over  pauses at least this long are deliberate (crowd answer after BETUL APA BETUL?, laugh, Ooooh) and stay
               (default 1.2 s = the crowd's minimum after BETUL APA BETUL?; 19 v5: a 1.36 s [long pause] was cut at 1.5)
  --keep T     also keep the pause that contains / is nearest to time T (seconds, original timeline); repeatable
  --dry        only print what would change
The original file moves to INPUT/asli/ (config.find_audio only looks at INPUT itself) and the tightened narration is
written as INPUT/<name>_rapat.wav. Pauses are found like analyze_audio.py (silencedetect -28 dB, 0.22 s)."""
import sys, os, re, shutil, subprocess
import numpy as np
import config as C

def arg(name, default):
    return float(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default
MAXP = arg('--max', 0.55); KEEP_OVER = arg('--keep-over', 1.2)
KEEP_T = [float(sys.argv[i + 1]) for i, a in enumerate(sys.argv) if a == '--keep']
DRY = '--dry' in sys.argv
src = C.find_audio()
out = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-af', 'silencedetect=noise=-28dB:d=0.22', '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
pauses = [(a, b) for a, b in zip(st, en) if a > 0.05]                 # leading silence is the hook: never touched here
keep = set()
for t in KEEP_T:
    if pauses: keep.add(min(range(len(pauses)), key=lambda i: 0 if pauses[i][0] <= t <= pauses[i][1] else
                            min(abs(t - pauses[i][0]), abs(t - pauses[i][1]))))
SR = 44100
info = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=channels', '-of',
                       'csv=p=0', src], capture_output=True, text=True).stdout.strip()
ch = int(info or 1)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'],
                     capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32).reshape(-1, ch)
dur0 = len(x) / SR
cuts = []                                                              # (start, end) of removed audio, seconds
for i, (a, b) in enumerate(pauses):
    L = b - a
    if i in keep or L >= KEEP_OVER or L <= MAXP: continue
    mid = (a + b) / 2; rm = L - MAXP
    cuts.append((mid - rm / 2, mid + rm / 2))
saved = sum(b - a for a, b in cuts)
print('%s: %d pauses, %d shortened to %.2f s, %.1f s saved (%.1f -> %.1f s)' % (os.path.basename(src), len(pauses),
      len(cuts), MAXP, saved, dur0, dur0 - saved))
kept = [p for i, p in enumerate(pauses) if (i in keep or p[1] - p[0] >= KEEP_OVER)]
for a, b in kept: print('  kept %.2f - %.2f (%.2f s)' % (a, b, b - a))
if DRY or not cuts: sys.exit()
X = int(0.015 * SR); parts = []; pos = 0
for a, b in cuts:
    ia, ib = int(a * SR), int(b * SR)
    seg = x[pos:ia].copy()
    if parts and len(seg) > X:                                         # crossfade into the previous part
        prev = parts[-1]; w = np.linspace(0, 1, X)[:, None]
        prev[-X:] = prev[-X:] * (1 - w) + seg[:X] * w; seg = seg[X:]
    parts.append(seg); pos = ib
tail = x[pos:].copy()
if parts and len(tail) > X:
    prev = parts[-1]; w = np.linspace(0, 1, X)[:, None]; prev[-X:] = prev[-X:] * (1 - w) + tail[:X] * w; tail = tail[X:]
parts.append(tail)
y = np.concatenate(parts)
os.makedirs(C.IN + 'asli', exist_ok=True)
dst = C.IN + os.path.splitext(os.path.basename(src))[0] + '_rapat.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-', '-c:a', 'pcm_s16le',
                dst], input=y.astype(np.float32).tobytes(), check=True)
shutil.move(src, C.IN + 'asli/' + os.path.basename(src))
print('wrote', dst, '(original moved to input/asli/)')
for f in ('pauses.json', 'asr.json', 'asr.txt', 'env.npy', 'env_main.npy', 'env_lawan.npy'):
    if os.path.exists(C.WORK + f): print('  note: work/%s was made from the old audio: run transcribe/analyze again' % f)
