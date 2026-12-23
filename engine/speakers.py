"""Speaker split for a narration that arrives as ONE composed file (ElevenLabs composition) instead of one clip per line.
usage: python speakers.py LINE:CHAR [LINE:CHAR ...]      e.g. 1:arman 8:santri 13:napi 22:baim
LINE = 1-based line in WORK/script.txt spoken by the second voice (lawan bicara); CHAR = the character shown for it.
Every other line is the presenter. Needs WORK/asr.json (transcribe.py) and WORK/pauses.json (analyze_audio.py).
Writes WORK/speakers.json ([{text, role, char, t0, t1}]) and WORK/voice_main.wav / voice_lawan.wav on the same timeline:
the narration with the other speaker's spans silenced (speakers never overlap). Lines are matched to Whisper words
by sequence alignment (difflib); each speech segment of analyze_audio goes to the line owning most of its words, so
line times are cut on real silences; a span boundary between two speakers is cut in the middle of that silence."""
import sys, json, re, subprocess, difflib
import numpy as np
import config as C

SR = 44100
norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())

lawan = {int(a.split(':')[0]): a.split(':')[1] for a in sys.argv[1:]}
lines = [l.strip() for l in open(C.WORK + 'script.txt') if l.strip()]
asr = json.load(open(C.WORK + 'asr.json'))
sw, owner = [], []
for i, l in enumerate(lines):
    for w in re.split(r'[\s\-]+', l):
        if norm(w):
            sw.append(norm(w)); owner.append(i)
aw = [norm(w['w']) for w in asr]
si = [None] * len(asr)                       # script word index of each matched Whisper word
for a, b, n in difflib.SequenceMatcher(None, sw, aw, autojunk=False).get_matching_blocks():
    for k in range(n):
        si[b + k] = a + k
# misheard words between two matched ones are spread evenly over the unmatched script words of that gap
# ("4" ",7" "Zaman" "itu" ... over "47" "jaman" "itok" ...); with no script words in the gap they join the previous line
own, k = [None] * len(asr), 0
while k < len(asr):
    if si[k] is not None:
        own[k] = owner[si[k]]; k += 1; continue
    j = k
    while j < len(asr) and si[j] is None:
        j += 1
    pa = si[k - 1] if k else -1
    pb = si[j] if j < len(asr) else len(sw)
    g, m = j - k, pb - pa - 1
    for q in range(g):
        own[k + q] = owner[pa + 1 + q * m // g] if m > 0 else owner[max(pa, 0)]
    k = j
# Whisper often starts words inside pauses: snap to the speech segments of analyze_audio (WORK/pauses.json),
# each segment going to the line that owns most of the word time inside it
pauses = json.load(open(C.WORK + 'pauses.json'))
dur = C.duration(C.find_audio())
segs = list(zip([0.0] + [e for s, e in pauses], [s for s, e in pauses] + [dur]))
t = [[None, None] for _ in lines]
for s0, s1 in segs:
    if s1 - s0 < 0.05:
        continue
    vote = {}
    for k, w in enumerate(asr):
        ov = min(s1, w['t1']) - max(s0, w['t0'])
        if ov > 0:
            vote[own[k]] = vote.get(own[k], 0) + ov
    if not vote:
        continue
    # a segment holding two lines said without a pause between them (20: "Tulis makna, enam poin." ran into
    # "Usulkan usaha, ...") is split between them at the gap between their words; a line counts in a segment only
    # with at least 0.3 s of word time there (stretched Whisper words do not), else the old rule: the line with most
    many = sorted([i for i, v in vote.items() if v >= 0.3])
    if len(many) < 2:
        many = [max(vote, key=vote.get)]
    cut = [s0]
    for a_, b_ in zip(many, many[1:]):
        ea = max(w['t1'] for k, w in enumerate(asr) if own[k] == a_ and w['t0'] < s1 and w['t1'] > s0)
        sb = min(w['t0'] for k, w in enumerate(asr) if own[k] == b_ and w['t0'] < s1 and w['t1'] > s0)
        cut.append(min(max((ea + sb) / 2, cut[-1]), s1))
    cut.append(s1)
    for n, i in enumerate(many):
        a_, b_ = cut[n], cut[n + 1]
        t[i][0] = a_ if t[i][0] is None else min(t[i][0], a_)
        t[i][1] = b_ if t[i][1] is None else max(t[i][1], b_)
for i, (a, b) in enumerate(t):
    if a is None:
        raise SystemExit('line %d has no matched word: %s' % (i + 1, lines[i]))
out = [dict(text=l, role='lawan' if i + 1 in lawan else 'main', char=lawan.get(i + 1, ''),
            t0=round(t[i][0], 2), t1=round(t[i][1], 2)) for i, l in enumerate(lines)]
json.dump(out, open(C.WORK + 'speakers.json', 'w'), ensure_ascii=False, indent=1)

pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', C.find_audio(), '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                     capture_output=True, check=True).stdout
x = np.frombuffer(pcm, np.int16).astype(np.float32)
mask = np.zeros(len(x), np.float32)          # 1 = lawan
for i, s in enumerate(out):
    if s['role'] != 'lawan':
        continue
    a = s['t0'] if i == 0 else (out[i - 1]['t1'] + s['t0']) / 2
    b = s['t1'] + 0.6 if i == len(out) - 1 else (s['t1'] + out[i + 1]['t0']) / 2
    mask[int(max(0, a - 0.05) * SR):int(b * SR)] = 1
for name, m in (('voice_main', 1 - mask), ('voice_lawan', mask)):
    y = (x * m).clip(-32768, 32767).astype(np.int16)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-',
                    C.WORK + name + '.wav'], input=y.tobytes(), check=True)
for i, s in enumerate(out):
    print('%2d %-5s %-6s %6.2f %6.2f  %s' % (i + 1, s['role'], s['char'], s['t0'], s['t1'], s['text'][:60]))
