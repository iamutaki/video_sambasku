"""Synthesised sound effects (original, no licence needed) and the cue-sheet renderer.
usage: python3 sfx.py [cues.json] [out.wav]     defaults: WORK/sfx.json -> WORK/build/sfx.wav
       python3 sfx.py --demo                     writes one of each sound to WORK/build/sfx_demo.wav

A cue is [time_s, kind, gain_db]. Kinds:
  whoosh   scene transition (peak lands on the time, pans left to right like the light streak)
  pop      a chip or card appears              blip   a small label / bubble appears
  tap      a finger tap on a phone screen      chime  a key point (two-note bell)
  sparkle  a burst of sparks                   claps  applause ("Keprok atuh!")
  swell    rising air + shimmer chord for the closing CTA (peak at the time)
Joke sounds (comic timing, one per punchline; listed in render_video.py SFX at the punchline word):
  crickets awkward silence / 'bengong'          scratch  record scratch: 'wait, what?' / plot twist
  kaching  cash register then hollow thud: money / empty wallet
  boing    spring: something silly or bouncy   flutter  wings: moths, birds, something flying off
  thump    wooden pestle on a mortar (lesung), one per hit
Transition sounds (render_video.py TRANS picks the kind per cut): whoosh=sweep, whip, zoomin=zoom, riser=dip,
  glitch, paper=stack, swell/pop=iris; cut and match are silent. impact = low boom for a hard reveal.
Crowd sounds (the audience reacts; the hit = loudest onset). A recorded file in asset_library/sfx/samples/<kind>.wav|mp3
is used when it exists (e.g. generated with ElevenLabs Sound Effects, prompts in SKILL.md); otherwise a synthetic stand-in:
  crowd_betul  crowd shouts "BETULLL!" right after the narrator's "BETUL APA BETUL?" (stand-in: layered macOS TTS voices)
  crowd_wow    crowd "woooow" for an impressive reveal (stand-in: formant choir u-a-u glide)
  crowd_ooh    crowd "oooh" / gasp at a twist (INAMA SYUDUDU) (stand-in: falling u choir)
  crowd_cheer  cheering crowd + applause for 'heboh' moments, KEPROK ATUH (stand-in: crowd roar + claps)
  crowd_laugh  audience laugh after a punchline (sample only; skipped with a warning when missing)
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


def crickets(dur=1.4):
    """three chirp bursts per call, two crickets slightly detuned"""
    y = np.zeros(int((dur + 0.2) * SR))
    for f, start in ((4300, 0.0), (4650, 0.37)):
        t = start
        while t < dur:
            for k in range(3):
                n = int(0.035 * SR); tt = np.arange(n) / SR
                c = np.sin(2 * np.pi * f * tt) * np.sin(np.pi * tt / tt[-1]) * (0.5 + 0.5 * np.sin(2 * np.pi * 60 * tt))
                o = int((t + k * 0.05) * SR); y[o:o + n] += c
            t += 0.75
    return y * 0.5


def scratch():
    """record scratch: noise through a fast up-down sweeping band"""
    n = int(0.42 * SR); t = np.linspace(0, 1, n)
    sweep = 400 + 3800 * np.abs(np.sin(np.pi * t * 2.2)) ** 1.5
    x = RNG.standard_normal(n).astype(np.float32)
    hi = onepole(x, sweep * 1.6); lo = onepole(hi, sweep * 0.5)
    return (hi - lo) * env_ad(n, int(0.005 * SR), 0.25 * SR) * 1.4


def kaching():
    """register bell + coin rattle, then a hollow low thud (the drawer is empty)"""
    y = np.zeros(int(1.3 * SR))
    b = bell(2093.0, 0.8, 0.25) + bell(2637.0, 0.8, 0.22) * 0.7; y[:len(b)] += b * 0.6
    for k in range(5):
        c = bell(RNG.uniform(3500, 5200), 0.15, 0.03) * 0.25; o = int((0.05 + k * 0.045) * SR); y[o:o + len(c)] += c
    th = tone(140, 70, 0.4, 0.12) * 0.9; o = int(0.75 * SR); y[o:o + len(th)] += th
    return y


def thump():
    """wooden pestle hitting a mortar (lesung): low knock + short woody click"""
    n = int(0.35 * SR); y = tone(150, 62, 0.35, 0.07) * 0.9
    x = onepole(RNG.standard_normal(int(0.03 * SR)).astype(np.float32), 2400) * np.hanning(int(0.03 * SR))
    y[:len(x)] += x * 1.6
    return y


def boing():
    n = int(0.55 * SR); t = np.arange(n) / SR
    f = 180 + 260 * np.exp(-t * 6) * (1 + 0.5 * np.sin(2 * np.pi * 9 * t))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env_ad(n, int(0.003 * SR), 0.22 * SR)


def flutter(dur=0.9):
    """wing beats: short soft noise puffs at ~16 Hz, fading"""
    y = np.zeros(int((dur + 0.1) * SR)); n = int(0.03 * SR); t = 0.0
    while t < dur:
        x = onepole(RNG.standard_normal(n).astype(np.float32), 1400) * np.hanning(n)
        o = int(t * SR); y[o:o + n] += x * (1 - t / dur); t += 1 / 16
    return y * 2.5


# ---- transition sounds (one kind per transition type, SKILL.md "Transisi bervariasi") -----------------------------
def whip(dur=0.32):
    """fast camera whip: short bright noise sweep, hit at ~45 percent"""
    n = int(dur * SR); t = np.linspace(0, 1, n)
    shape = np.sin(np.pi * np.clip(t, 0, 1)) ** 3
    x = RNG.standard_normal(n).astype(np.float32)
    hi = onepole(x, 1500 + 7000 * shape); lo = onepole(hi, 400 + 2500 * shape)
    y = (hi - lo) * shape
    return np.stack([y * np.cos(t * np.pi / 2), y * np.sin(t * np.pi / 2)], 1), 0.45 * dur


def zoomin(dur=0.55):
    """push-in: rising filtered noise + rising tone, peak at the end"""
    n = int(dur * SR); t = np.linspace(0, 1, n)
    x = RNG.standard_normal(n).astype(np.float32)
    shape = t ** 2.4
    hi = onepole(x, 200 + 6000 * shape); lo = onepole(hi, 100 + 1200 * shape)
    f = 180 + 900 * t ** 2; ph = 2 * np.pi * np.cumsum(f) / SR
    y = (hi - lo) * shape * 0.8 + np.sin(ph) * shape * 0.25
    f_ = int(0.03 * SR); y[-f_:] *= np.linspace(1, 0, f_)
    return y


def riser(dur=0.9):
    """dip-to-dark: soft air swell that rises into the cut"""
    n = int(dur * SR); t = np.linspace(0, 1, n)
    x = RNG.standard_normal(n).astype(np.float32)
    shape = t ** 2
    y = (onepole(x, 300 + 3000 * shape) - onepole(x, 150)) * shape
    f = 220 * 2 ** (t * 1.0); ph = 2 * np.pi * np.cumsum(f) / SR
    y = y + 0.18 * np.sin(ph) * shape
    f_ = int(0.04 * SR); y[-f_:] *= np.linspace(1, 0, f_)
    return y


def impact():
    """low boom for a hard reveal"""
    n = int(0.7 * SR); t = np.arange(n) / SR
    f = 70 * np.exp(-t * 3) + 38; ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) * np.exp(-t * 5)
    x = RNG.standard_normal(n).astype(np.float32); y += onepole(x, 900) * np.exp(-t * 30) * 0.6
    return y


def glitch():
    """digital glitch: bit-crushed buzz bursts"""
    n = int(0.36 * SR); y = np.zeros(n)
    r = np.random.default_rng(11)
    for k in range(6):
        s = int(r.uniform(0, 0.3) * SR); L = int(r.uniform(0.02, 0.06) * SR); e = min(n, s + L)
        t = np.arange(e - s) / SR; f = r.choice([180, 360, 720, 1440])
        sq = np.sign(np.sin(2 * np.pi * f * t)) * 0.6 + r.standard_normal(e - s) * 0.4
        y[s:e] += np.round(sq * 4) / 4
    return onepole(y, 6000)


def paper():
    """card slide (stack transition): short papery swish"""
    n = int(0.28 * SR); t = np.linspace(0, 1, n)
    x = RNG.standard_normal(n).astype(np.float32)
    shape = np.sin(np.pi * t) ** 2
    y = (onepole(x, 5000) - onepole(x, 1800)) * shape
    return y


def _lib():
    d = os.path.dirname(os.path.abspath(__file__))
    while d != '/' and not os.path.isdir(os.path.join(d, 'asset_library')): d = os.path.dirname(d)
    return os.path.join(d, 'asset_library', 'sfx', 'samples')


def _decode(path):
    import subprocess
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64)


def _hit(y):
    e = np.abs(y).max(1) if y.ndim == 2 else np.abs(y)
    k = int(0.02 * SR); e = np.convolve(e, np.ones(k) / k, 'same')
    return float(np.argmax(e > 0.5 * e.max()) / SR)


ALIAS = {'crowd_wow': ['crowd_woow']}                     # file names Tuan used in samples/
MAXLEN = {'crowd_betul': 1.9, 'crowd_wow': 1.6, 'crowd_ooh': 1.4, 'crowd_cheer': 2.4, 'crowd_laugh': 1.6}   # s after the hit


def sample(kind):
    """recorded crowd file -> (stereo, hit offset) or None. Long recordings are cut MAXLEN s after their hit with a
    fade, so they fit the pause the narration leaves (e.g. 1.6 s between "BETUL APA BETUL?" and "KEPROK ATUH!")"""
    for name in [kind] + ALIAS.get(kind, []):
        for ext in ('wav', 'mp3', 'm4a', 'ogg'):
            p = os.path.join(_lib(), f'{name}.{ext}')
            if os.path.exists(p):
                y = _decode(p); h = _hit(y)
                if kind in MAXLEN and len(y) > int((h + MAXLEN[kind]) * SR):
                    y = y[:int((h + MAXLEN[kind]) * SR)].copy(); f = int(0.35 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]
                return y, h
    return None


def _choir(dur, f1_path, f2_path, voices=22, f0=(105, 260), fall=0.0):
    """crowd of voices singing a vowel glide: sawtooth sources through two moving formant resonators, detuned and
    spread in time and stereo. f1_path/f2_path: lists of (t 0..1, Hz)."""
    n = int(dur * SR); t = np.linspace(0, 1, n); out = np.zeros((n + SR, 2))
    F1 = np.interp(t, *zip(*f1_path)); F2 = np.interp(t, *zip(*f2_path))
    def reson(x, fc, bw):
        r = np.exp(-np.pi * bw / SR); y = np.zeros_like(x); y1 = y2 = 0.0
        c = 2 * r * np.cos(2 * np.pi * fc / SR)
        for i in range(len(x)):
            v = x[i] + c[i] * y1 - r * r * y2; y[i] = v; y2, y1 = y1, v
        return y
    for v in range(voices):
        f = RNG.uniform(*f0) * (1 - fall * t) * (1 + 0.012 * np.sin(2 * np.pi * RNG.uniform(4, 6) * t * dur + v))
        ph = np.cumsum(f) / SR; src = 2 * (ph % 1) - 1
        src += RNG.standard_normal(n) * 0.15                                     # breath
        y = reson(src, F1 * RNG.uniform(0.92, 1.08), 90) + 0.6 * reson(src, F2 * RNG.uniform(0.92, 1.08), 120)
        a = min(1, 1) ; env = np.minimum(1, t / RNG.uniform(0.08, 0.2)) * np.minimum(1, (1 - t) / 0.35)
        y = y * env; y /= np.abs(y).max() + 1e-9
        o = int(RNG.uniform(0, 0.12) * SR); pan = RNG.uniform(0.15, 0.85)
        out[o:o + n, 0] += y * np.cos(pan * np.pi / 2); out[o:o + n, 1] += y * np.sin(pan * np.pi / 2)
    return out


def _roar(dur, peak=0.35):
    n = int(dur * SR); t = np.linspace(0, 1, n)
    x = RNG.standard_normal((n, 2))
    y = np.stack([onepole(x[:, i] - onepole(x[:, i], 350), 2600) for i in range(2)], 1)
    shape = np.where(t < peak, (t / peak) ** 0.7, np.exp(-(t - peak) / (1 - peak) * 2.5))
    return y * shape[:, None]


def crowd_wow():
    return _choir(1.5, [(0, 320), (0.35, 760), (0.75, 700), (1, 340)], [(0, 800), (0.35, 1200), (0.75, 1150), (1, 760)])


def crowd_ooh():
    return _choir(1.3, [(0, 330), (1, 300)], [(0, 760), (1, 700)], fall=0.25)


def crowd_cheer():
    c = claps(2.0, 9); w = crowd_wow() * 0.35; y = np.zeros((max(len(c), len(w), int(2.4 * SR)), 2))
    r = _roar(2.2) * 0.8; y[:len(r)] += r; y[:len(c)] += np.stack([c, c], 1) * 0.9; y[:len(w)] += w
    return y


def crowd_betul():
    """stand-in: many TTS takes of 'Betul!' (macOS Damayanti), resampled to different pitches, stacked over a roar"""
    import subprocess, tempfile
    tmp = tempfile.mkdtemp(); out = np.zeros((int(2.0 * SR), 2)); takes = []
    for r in (230, 260, 290):
        p = os.path.join(tmp, f'b{r}.aiff')
        if subprocess.run(['say', '-v', 'Damayanti', '-r', str(r), '-o', p, 'Betuuul!'], capture_output=True).returncode: continue
        takes.append(_decode(p).mean(1))
    if not takes:
        print('sfx: crowd_betul needs asset_library/sfx/samples/crowd_betul.wav (macOS say not available)', file=sys.stderr)
        return _roar(1.5)
    for v in range(18):
        y = takes[v % len(takes)]; k = RNG.uniform(0.82, 1.3)                     # pitch/age spread by resampling
        idx = np.arange(0, len(y) - 1, k); y = np.interp(idx, np.arange(len(y)), y)
        y = onepole(y - onepole(y, 180), 4200) * RNG.uniform(0.5, 1.0)
        o = int(RNG.uniform(0.0, 0.14) * SR); pan = RNG.uniform(0.1, 0.9); e = min(len(out), o + len(y))
        out[o:e, 0] += y[:e - o] * np.cos(pan * np.pi / 2); out[o:e, 1] += y[:e - o] * np.sin(pan * np.pi / 2)
    out /= np.abs(out).max() + 1e-9
    r = _roar(2.0, 0.2) * 0.5; out[:len(r)] += r
    return out


CROWD = {'crowd_betul': crowd_betul, 'crowd_wow': crowd_wow, 'crowd_ooh': crowd_ooh, 'crowd_cheer': crowd_cheer,
         'crowd_laugh': None}


def siren(dur=1.8):
    """ambulance two-tone wail (hi-lo, 0.45 s each), soft square-ish tone, fades in and out (hook, calm level)"""
    n = int(dur * SR); t = np.arange(n) / SR
    f = np.where((t // 0.45) % 2 == 0, 960.0, 770.0); f = onepole(f.astype(np.float32), 40.0)
    ph = 2 * np.pi * np.cumsum(f) / SR; y = np.sin(ph) + 0.3 * np.sin(3 * ph) + 0.12 * np.sin(5 * ph)
    e = np.minimum(1, t / 0.25) * np.minimum(1, (dur - t) / 0.5)
    return y * e


def ring(dur=0.9):
    """short phone ring: two bursts of a 440+480 Hz trill"""
    n = int(dur * SR); t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * (np.sin(2 * np.pi * 20 * t) > 0)
    gate = ((t < 0.35) | ((t > 0.5) & (t < 0.85))).astype(float)
    return y * gate * env_ad(n, int(0.005 * SR), 1e9)


def tick():
    """tiny high click: a counter step (1/5 -> 2/5 ...)"""
    return tone(2600, 2200, 0.05, 0.012) * 0.9


def success():
    """three rising bell notes (C-E-G): something turns good (pins go green, status 'tayang')"""
    y = np.zeros(int(1.3 * SR))
    for i, f in enumerate((784.0, 988.0, 1175.0)):
        b = bell(f, 0.9, 0.3); o = int(i * 0.11 * SR); y[o:o + len(b)] += b * (0.8 + 0.1 * i)
    return y * 0.45


def warm():
    """low soft bell: a warm, human moment (homes connect to the helper)"""
    return bell(392.0, 1.6, 0.6) * 0.8 + bell(587.3, 1.6, 0.5) * 0.35


def alarm(dur=0.7):
    """15: short burglar-alarm beep-beep (three quick soft pips, playful, not a real siren; sine harmonics, no square edges)"""
    n = int(dur * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * 1320 * t) * 0.6 + np.sin(2 * np.pi * 3960 * t) * 0.12
    gate = (((t > 0.0) & (t < 0.12)) | ((t > 0.2) & (t < 0.32)) | ((t > 0.4) & (t < 0.52))).astype(float)
    return onepole((y * gate).astype(np.float32), 5000) * env_ad(n, int(0.002 * SR), 1e9)


def stamp():
    """15: rubber stamp slammed on paper: dull thud + papery slap"""
    y = tone(110, 55, 0.3, 0.05) * 1.0
    x = onepole(RNG.standard_normal(int(0.06 * SR)).astype(np.float32), 3200) * np.hanning(int(0.06 * SR))
    y[:len(x)] += x * 1.3
    return y


def make(kind):
    """-> (stereo array, offset of the sound's 'hit' from its start in seconds)"""
    if kind in CROWD:
        smp = sample(kind)
        if smp: return smp
        if CROWD[kind] is None:
            print(f'sfx: {kind} needs asset_library/sfx/samples/{kind}.wav, skipped', file=sys.stderr)
            return np.zeros((10, 2)), 0.0
        y = CROWD[kind](); return y, _hit(y)
    if kind == 'hook':                                   # a song hook under the opening narration: WORK/hook.wav (11)
        import config as C
        return _decode(C.WORK + 'hook.wav'), 0.0
    if kind == 'whoosh': return whoosh()
    if kind == 'whip': return whip()
    if kind in ('zoomin', 'riser'): y = {'zoomin': zoomin, 'riser': riser}[kind](); return np.stack([y, y], 1), len(y) / SR
    if kind == 'swell': y, o = swell(); return np.stack([y, y], 1), o
    y = {'pop': pop, 'blip': blip, 'tap': tap, 'chime': chime, 'sparkle': sparkle, 'claps': claps,
         'crickets': crickets, 'scratch': scratch, 'kaching': kaching, 'boing': boing, 'flutter': flutter,
         'thump': thump, 'zoomin': zoomin, 'riser': riser, 'impact': impact, 'glitch': glitch, 'paper': paper,
         'siren': siren, 'ring': ring, 'tick': tick, 'success': success, 'warm': warm, 'alarm': alarm, 'stamp': stamp}[kind]()
    return np.stack([y, y], 1), 0.0


LEVEL = {'whoosh': -16, 'pop': -20, 'blip': -25, 'tap': -23, 'chime': -21, 'sparkle': -24, 'claps': -19, 'swell': -18,
         'crickets': -24, 'scratch': -20, 'kaching': -20, 'boing': -21, 'flutter': -24, 'hook': -19,
         'thump': -21, 'whip': -17, 'zoomin': -19, 'riser': -20, 'impact': -17, 'glitch': -22, 'paper': -21, 'siren': -24, 'ring': -24, 'tick': -27, 'success': -21, 'warm': -22, 'alarm': -26, 'stamp': -20, 'crowd_betul': -15, 'crowd_wow': -18, 'crowd_ooh': -19, 'crowd_cheer': -17, 'crowd_laugh': -18}


def render(cues, dur, out):
    """cues: [[t, kind, gain_db], ...] -> stereo 48 kHz wav, peak-normalised per kind to LEVEL (dBFS peak)"""
    import wave
    mix = np.zeros((int(dur * SR) + SR, 2))
    cache = {}
    for t, kind, gdb in cues:
        key = kind if kind != 'pop' else ('pop', int(t * 7) % 5)
        if key not in cache:
            if kind == 'pop': y = pop((0.86, 0.95, 1.0, 1.08, 1.17)[key[1]]); y, o = np.stack([y, y], 1), 0.0
            else: y, o = make(kind)
            y = y / (np.abs(y).max() + 1e-9) * 10 ** (LEVEL[kind] / 20); cache[key] = (y, o)
        y, o = cache[key]; s = int((t - o) * SR)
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
