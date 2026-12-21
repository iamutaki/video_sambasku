"""Step 1 of a new video: find the pauses in the narration so scenes can be cut on silences.
usage: python3 analyze_audio.py            (uses SAMBASKU_INPUT / SAMBASKU_WORK)
Writes WORK/pauses.json and prints speech segments + the longest pauses (= natural scene cuts).
Then write WORK/targets.json (list of cut times in seconds); render_video.py snaps each to the nearest pause midpoint."""
import re, json, subprocess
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
