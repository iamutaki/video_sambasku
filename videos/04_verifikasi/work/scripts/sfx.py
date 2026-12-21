"""Synthesised sound effects (original, no licence needed) and the cue-sheet renderer.
usage: python3 sfx.py [cues.json] [out.wav]     defaults: WORK/sfx.json -> WORK/build/sfx.wav
       python3 sfx.py --demo                     writes one of each sound to WORK/build/sfx_demo.wav

A cue is [time_s, kind, gain_db]. Kinds:
  whoosh   scene transition (peak lands on the time, pans left to right like the light streak)
  pop      a chip or card appears              blip   a small label / bubble appears
  tap      a finger tap on a phone screen      chime  a key point (two-note bell)
  sparkle  a burst of sparks                   claps  applause ("Keprok atuh!")
  swell    rising air + shimmer chord for the closing CTA (peak at the time)
Levels are set so effects stay well under the narration (see assemble.py for the mix)."""
import sys, os, json
import numpy as np

SR = 48000
RNG = np.random.default_rng(7)


def env_ad(n, a, d):
    """attack a samples, exponential decay with time constant d samples"""
    t = np.arange(n, dtype=np.float32)
    e = np.exp(-np.maximum(t - a, 0) / max(1, d))
    if a > 0: e[:a] *= np.linspace(0, 1, a)
    return e


def onepole(x, fc):
    """time-varying one-pole lowpass, fc in Hz (scalar or per-sample array)"""
    fc = np.broadcast_to(np.asarray(fc, np.float32), x.shape)
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); s = 0.0
    for i in range(len(x)):
        s = (1 - a[i]) * x[i] + a[i] * s; y[i] = s
    return y


def tone(f0, f1, dur, dec, a=0.003):
    n = int(dur * SR); f = np.geomspace(f0, f1, n)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ad(n, int(a * SR), dec * SR)


def bell(f, dur=1.2, dec=0.35):
    n = int(dur * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for k, amp, dk in ((1, 1.0, 1.0), (2.76, 0.45, 0.6), (5.40, 0.25, 0.35), (8.93, 0.12, 0.2)):
        y += amp * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (dec * dk))
    f_ = int(0.08 * SR); y[-f_:] *= np.linspace(1, 0, f_)     # no click where the tail is cut
    return y * env_ad(n, int(0.002 * SR), 1e9)


def whoosh(dur=0.6, peak=0.55):
    n = int(dur * SR); t = np.linspace(0, 1, n)
    shape = np.where(t < peak, (t / peak) ** 2.2, np.exp(-(t - peak) / (1 - peak) * 4))
    x = RNG.standard_normal(n).astype(np.float32)
    hi = onepole(x, 300 + 5200 * shape); lo = onepole(hi, 120 + 900 * shape)
    y = (hi - lo) * shape
    pan = t                                    # left to right
    return np.stack([y * np.cos(pan * np.pi / 2), y * np.sin(pan * np.pi / 2)], 1), peak * dur


def pop(pitch=1.0):
    y = tone(950 * pitch, 380 * pitch, 0.16, 0.045)
    c = RNG.standard_normal(int(0.004 * SR)) * np.linspace(1, 0, int(0.004 * SR)) * 0.25
    y[:len(c)] += c
    return y


def blip(): return tone(1500, 1150, 0.12, 0.03) * 0.8


def tap():
    n = int(0.05 * SR); x = RNG.standard_normal(n).astype(np.float32)
    y = (x - onepole(x, 1800)) * env_ad(n, 20, 0.006 * SR)
    return y * 0.9 + tone(2100, 1700, 0.05, 0.012) * 0.35


def chime():
    a = bell(1046.5, 1.4, 0.4); b = bell(1568.0, 1.4, 0.45)
    y = np.zeros(int(1.6 * SR)); o = int(0.09 * SR)
    y[:len(a)] += a; y[o:o + len(b)] += b * 0.85
    return y * 0.5


def sparkle(n_=7, dur=0.5):
    y = np.zeros(int((dur + 0.4) * SR))
    for i in range(n_):
        o = int(RNG.uniform(0, dur) * SR); f = RNG.uniform(2300, 5200)
        b = bell(f, 0.35, 0.07) * RNG.uniform(0.35, 0.8)
        y[o:o + len(b)] += b
    return y * 0.4


def claps(dur=1.3, hands=4):
    y = np.zeros(int((dur + 0.3) * SR)); n = int(0.09 * SR)
    for h in range(hands):
        t = RNG.uniform(0, 0.08)
        while t < dur:
            x = RNG.standard_normal(n).astype(np.float32)
            c = onepole(x - onepole(x, 900), 3200) * env_ad(n, int(0.001 * SR), 0.012 * SR)
            o = int(t * SR); y[o:o + n] += c * RNG.uniform(0.6, 1.0) * (1 - 0.5 * t / dur)
            t += RNG.uniform(0.11, 0.17)
    return y * 1.6


def swell(dur=1.6, peak=0.5):
    n = int(dur * SR); t = np.linspace(0, dur, n); pk = peak * dur
    shape = np.where(t < pk, (t / pk) ** 3, np.exp(-(t - pk) / 0.5))
    x = RNG.standard_normal(n).astype(np.float32)
    air = onepole(x, 200 + 4000 * shape) * shape * 0.8
    sh = np.zeros(n); o = int(pk * SR)
    for f in (523.25, 659.25, 783.99, 1046.5):
        b = bell(f, dur - pk, 0.6); sh[o:o + len(b)] += b[:n - o] * 0.22
    return air + sh, pk


def make(kind):
    """-> (stereo array, offset of the sound's 'hit' from its start in seconds)"""
    if kind == 'whoosh': return whoosh()
    if kind == 'swell': y, o = swell(); return np.stack([y, y], 1), o
    y = {'pop': pop, 'blip': blip, 'tap': tap, 'chime': chime, 'sparkle': sparkle, 'claps': claps}[kind]()
    return np.stack([y, y], 1), 0.0


LEVEL = {'whoosh': -16, 'pop': -20, 'blip': -25, 'tap': -23, 'chime': -21, 'sparkle': -24, 'claps': -19, 'swell': -18}


def render(cues, dur, out):
    """cues: [[t, kind, gain_db], ...] -> stereo 48 kHz wav, peak-normalised per kind to LEVEL (dBFS peak)"""
    import wave
    mix = np.zeros((int(dur * SR) + SR, 2))
    cache = {}
    for t, kind, gdb in cues:
        if kind not in cache:
            y, o = make(kind); y = y / (np.abs(y).max() + 1e-9) * 10 ** (LEVEL[kind] / 20); cache[kind] = (y, o)
        y, o = cache[kind]; s = int((t - o) * SR)
        if s < 0: y = y[-s:]; s = 0
        e = min(len(mix), s + len(y)); mix[s:e] += y[:e - s] * 10 ** (gdb / 20)
    mix = mix[:int(dur * SR)]
    pcm = (np.clip(mix, -1, 1) * 32767).astype('<i2')
    w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
    return out


if __name__ == '__main__':
    import config as C
    os.makedirs(C.WORK + 'build', exist_ok=True)
    if '--demo' in sys.argv:
        ks = list(LEVEL); cues = [[0.5 + 1.6 * i, k, 0] for i, k in enumerate(ks)]
        print(render(cues, 0.5 + 1.6 * len(ks) + 1, C.WORK + 'build/sfx_demo.wav'), ks)
    else:
        src = sys.argv[1] if len(sys.argv) > 1 else C.WORK + 'sfx.json'
        out = sys.argv[2] if len(sys.argv) > 2 else C.WORK + 'build/sfx.wav'
        cues = json.load(open(src)); print(render(cues, C.duration(C.find_audio()), out), len(cues), 'cues')
