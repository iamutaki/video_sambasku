"""Step 1 of a new video: find the pauses in the narration so scenes can be cut on silences.
usage: python3 analyze_audio.py            (uses SAMBASKU_INPUT / SAMBASKU_WORK)
Writes WORK/pauses.json and prints speech segments + the longest pauses (= natural scene cuts).
Then write WORK/targets.json (list of cut times in seconds); render_video.py snaps each to the nearest pause midpoint."""
import os, re, json, subprocess
import config as C
mp3 = C.find_audio(); dur = C.duration(mp3)
out = subprocess.run(['ffmpeg', '-hide_banner', '-i', mp3, '-af', 'silencedetect=noise=-28dB:d=0.22', '-f', 'null', '-'],
                     capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', out)]
en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', out)]
pauses = list(zip(st, en)); json.dump(pauses, open(C.WORK + 'pauses.json', 'w'))
print('audio', mp3, 'duration', dur, 's;', len(pauses), 'pauses ->', len(pauses) + 1, 'speech segments')
segs = [0.0] + [e for s, e in pauses]; ends = [s for s, e in pauses] + [dur]
for i, (a, b) in enumerate(zip(segs, ends)):
    print('seg %02d  %7.2f - %7.2f  (%.2fs)' % (i, a, b, b - a))
print('\nlongest pauses (best scene cuts):')
for s, e in sorted(pauses, key=lambda p: p[0] - p[1])[:16]:
    print('  %7.2f - %7.2f  (%.2fs)' % (s, e, e - s))

# Whisper stretches a word across a pause (a word after a long or inserted pause starts too early: "Pemadam" 1 s
# before it is spoken). Trim every word in WORK/asr.json to the speech side of each pause: a word starting inside a
# pause starts at its end, one ending inside it ends at its start, one spanning it keeps its longer side. Visemes
# (char4) and captions (capt.py) read these times.
af = C.WORK + 'asr.json'
if os.path.exists(af):
    asr = json.load(open(af)); n = 0
    for w in asr:
        t0, t1 = w['t0'], w['t1']
        for a, b in pauses:
            if b - a < 0.25: continue
            if a <= t0 < b: t0 = b
            if a < t1 <= b: t1 = a
            if t0 < a and t1 > b: t0, t1 = (t0, a) if a - t0 >= t1 - b else (b, t1)
        t1 = max(t1, t0 + 0.06)
        if (t0, t1) != (w['t0'], w['t1']): w['t0'], w['t1'] = round(t0, 3), round(t1, 3); n += 1
    json.dump(asr, open(af, 'w')); print('asr.json:', n, 'word times trimmed to the speech side of a pause')
