"""Music beats for an episode: finds the beat of the backsound on the video's own clock and nudges the scene cuts onto it.
usage (from the episode folder, once work/targets.json is final and before the scenes are written):
  python ../../engine/beats.py betantang_mate.mp3 [--tol 0.12]     writes work/beats.json, prints every cut
  python ../../engine/beats.py off                                 back to the plain pauses
The voice stays in charge: a cut moves at most --tol s and only inside the silence it already sits in, so no word is ever
cut. What may move freely is the song: it starts up to two beats further in, wherever the most cuts meet a beat (`skip`,
assemble.py applies it). kit_base.py reads work/beats.json by itself; BEATS / bt(t) give the scenes the same grid for a big pop. Mix the video
with the SAME track (assemble.py --music, it warns otherwise): the grid counts from where assemble.py starts the music.
A track without a clear beat (rubato, talking) is reported and changes nothing."""
import json
import os
import subprocess
import sys

import numpy as np

SR, HOP = 11025, 110            # about 10 ms per frame
ONSET_DB = -35.0                # first 20 ms window louder than this = where the music starts
CLEAR = 2.0                     # beat strength over the average below this = no usable beat


def library(music):
    """a bare name ('kapal_belon.mp3') = a track in asset_library/backsound"""
    if os.path.exists(music): return music
    p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'asset_library', 'backsound', os.path.basename(music))
    if not os.path.exists(p): raise SystemExit('music: %s not found (nor in asset_library/backsound)' % music)
    return p


def onset(path, limit=30.0):
    """seconds of (near) silence before the music is audible"""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-t', str(limit), '-ac', '1', '-ar', '8000',
                          '-f', 's16le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = 160
    w = a[:len(a) // n * n].reshape(-1, n)
    db = 20 * np.log10(np.sqrt((w ** 2).mean(1)) + 1e-9)
    hit = np.where(db > ONSET_DB)[0]
    return max(0.0, hit[0] * n / 8000 - 0.02) if len(hit) else 0.0


def strength(y):
    """onset strength per HOP: how much louder each frequency band gets, on a log scale"""
    from scipy.signal import stft
    n = 512
    _, _, Z = stft(y, SR, nperseg=n, noverlap=n - HOP, boundary='zeros', padded=False)
    P = np.abs(Z); edge = np.unique(np.geomspace(2, len(P) - 1, 28).astype(int))
    B = np.log1p(200 * np.stack([P[a:b].mean(0) for a, b in zip(edge, edge[1:])]))
    f = np.maximum(0, B[:, 2:] - B[:, :-2]).mean(0); f = np.concatenate([[0, 0], f])      # frame k is centred on k*HOP
    f = np.convolve(f, np.hanning(5) / 2, 'same'); m = np.convolve(f, np.ones(101) / 101, 'same')
    f = np.maximum(0, f - m); return f / (f.std() + 1e-9)


def track(y):
    """(beat times in s, bpm, clearness): tempo from the autocorrelation, beats by dynamic programming (Ellis 2007). Beats
    the band leaves silent are dropped: a cut should land on something you can hear"""
    f = strength(y); fps = SR / HOP; n = len(f)
    from scipy.signal import correlate
    ac = correlate(f, f, 'full', 'fft')[n - 1:n - 1 + int(2 * fps)]; lag = np.arange(1, len(ac))
    pick = ac[1:] * np.exp(-0.5 * (np.log2(60 * fps / lag / 110) / 0.8) ** 2)                # people tap near 110 bpm
    pick[(lag < 60 * fps / 180) | (lag > 60 * fps / 60)] = 0
    T = int(lag[int(np.argmax(pick))]); score = f.copy(); back = np.full(n, -1)
    for i in range(T // 2, n):
        j = np.arange(max(0, i - 2 * T), i - T // 2 + 1)
        if not len(j): continue
        v = score[j] - 100 * np.log((i - j) / T) ** 2; k = int(np.argmax(v))
        if v[k] > 0: score[i] += v[k]; back[i] = j[k]
    i = n - 1 - T + int(np.argmax(score[-T:])) if n > T else int(np.argmax(score)); b = []
    while i >= 0: b.append(i); i = back[i]
    b = np.array(b[::-1]); near = np.array([f[max(0, i - 3):i + 4].max() for i in b])
    rest = np.array([f[max(0, i - 3):i + 4].max() for i in np.arange(T // 4, n, max(1, T // 7))])
    bpm = 60 * fps * (len(b) - 1) / float(b[-1] - b[0]) if len(b) > 2 else 0.0
    return b[near >= 0.35 * np.median(near)] / fps, bpm, float(near.mean() / (rest.mean() + 1e-9))


def on_clock(b, full, dur, skip=0.0):
    """beat times on the video clock when the music starts `skip` s further in; shorter than the video = assemble loops it"""
    n = int(dur / (full - skip)) + 1 if full - skip < dur else 1; b = b[b >= skip] - skip
    return [round(float(t), 3) for t in np.concatenate([b + k * (full - skip) for k in range(n)]) if 0 <= t <= dur]


def beats(music):
    """(beat times, length, bpm, clearness) of the track as assemble.py plays it: lead-in cropped. The whole track is
    listened to, so the tempo does not depend on how long the video is"""
    t0 = onset(music)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.3f' % t0, '-i', music, '-t', '600', '-ac', '1', '-ar', str(SR),
                          '-f', 's16le', '-'], capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.int16).astype(np.float32) / 32768; full = len(y) / SR
    b, bpm, clear = track(y); return b, full, bpm, clear


def silences(pauses, words):
    """gaps nobody speaks in: between two words of asr.json, or the detected pauses when there is no asr.json"""
    if len(words) > 1: return [(a['t1'], b['t0']) for a, b in zip(words, words[1:]) if b['t0'] - a['t1'] > 0.06]
    return [tuple(p) for p in pauses]


def nudge(cuts, grid, gaps, tol):
    """[(cut, new cut, why)]"""
    out = []
    for c in cuts:
        gap = next((g for g in gaps if g[0] - 1e-3 <= c <= g[1] + 1e-3), None)
        b = min(grid, key=lambda t: abs(t - c), default=None)
        if b is None: out.append((c, c, 'no beat'))
        elif gap is None: out.append((c, c, 'no silence here, stays on the word'))
        elif abs(b - c) > tol: out.append((c, c, 'beat is %.2f s away' % abs(b - c)))
        elif not gap[0] + 0.02 <= b <= gap[1] - 0.02: out.append((c, c, 'the beat falls on a word'))
        else: out.append((c, round(b, 3), 'on the beat'))
    return out


def best_start(b, full, dur, bpm, cuts, gaps, tol):
    """(skip, grid, nudged cuts): the start of the song, within two beats, that puts the most cuts on a beat"""
    best = None
    for skip in np.arange(0, 120 / bpm, 0.01):
        grid = on_clock(b, full, dur, float(skip)); res = nudge(cuts, grid, gaps, tol)
        hit = [abs(n - c) for c, n, w in res if w == 'on the beat']; key = (len(hit), -round(sum(hit), 2))
        if best is None or key > best[0]: best = (key, round(float(skip), 2), grid, res)
    return best[1:]


def main():
    import config as C
    from boot import kit
    f = C.WORK + 'beats.json'; a = sys.argv[1:]
    if os.path.exists(f): os.remove(f)                                        # our own file; the cuts below must be the plain ones
    if not a or a[0] == 'off': print('beats: off'); return
    tol = float(a[a.index('--tol') + 1]) if '--tol' in a else 0.12
    k = {'__name__': 'beats_cuts'}; kit(k, 'kit_base'); cuts = k['BND'][1:-1]
    b, full, bpm, clear = beats(library(a[0]))
    print('%s: %.0f bpm, clearness %.2f' % (os.path.basename(a[0]), bpm, clear))
    if clear < CLEAR:
        raise SystemExit('beats: no clear beat in this track (needs %.2f), the cuts stay on the pauses' % CLEAR)
    try: words = json.load(open(C.WORK + 'asr.json'))
    except OSError: words = []
    skip, grid, res = best_start(b, full, k['DUR'], bpm, cuts, silences(k['PAUSES'], words), tol)
    for i, (c, n, why) in enumerate(res, 1): print('  cut %2d  %7.3f -> %7.3f  %s' % (i, c, n, why))
    json.dump(dict(music=os.path.basename(a[0]), bpm=round(bpm, 1), skip=skip, beats=grid, cuts_from=cuts, cuts=[n for _, n, _ in res]), open(f, 'w'))
    on = sum(w == 'on the beat' for _, _, w in res); print('%d of %d cuts on the beat, the song starts %.2f s further in -> %s' % (on, len(res), skip, f))


if __name__ == '__main__': main()
