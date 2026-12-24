"""WORK/asr.json without Whisper: the script's words spread over the speech between the narration's pauses.
usage, from the episode folder, after analyze_audio.py:  python ../../engine/asr_estimate.py
For machines that cannot load a Whisper model (the Claude web sandbox). Same estimate capt.py falls back to, written down
so wt(), speakers.py and the lip flap can read it. It drifts inside long sentences: check with the ear, and prefer a real
asr.json from transcribe.py whenever there is one (an existing asr.json is never overwritten)."""
import json, os
import config as C
import capt

out = C.WORK + 'asr.json'
if os.path.exists(out): raise SystemExit(out + ' already exists: kept')
words = capt.load_words(open(C.WORK + 'script.txt').read())
segs = capt.speech_segments(json.load(open(C.WORK + 'pauses.json')), C.duration(C.find_audio()))
timed = [dict(w=w['w'], t0=round(float(w['t0']), 3), t1=round(float(w['t1']), 3)) for w in capt.align(words, segs)]
json.dump(timed, open(out, 'w'), ensure_ascii=False, indent=0)
open(C.WORK + 'asr.txt', 'w').write(' '.join(w['w'] for w in timed) + '\n')
print(out, len(timed), 'words, ESTIMATED from the script and', len(segs), 'speech segments')
