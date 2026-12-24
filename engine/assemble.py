"""Join the per-scene mp4s in WORK/build/, mix the audio, mux, then make the cover and run the QA check.
usage: python3 assemble.py "Output name.mp4" [crf=18] [--music FILE] [--music-gap LU] [--no-sfx] [--no-cover]
                           [--voice-fx soundcard|none]

Audio (mixed to WORK/build/mix.wav, then normalised to TARGET_LUFS with a true-peak ceiling):
  narration  through VOICE_FX (default 'soundcard': light compression, a little presence and a small multi-tap
             echo, like a vocal sound card; --voice-fx none keeps it dry)
  --music    (or $SAMBASKU_MUSIC) background track, a path or a bare name in asset_library/backsound:
             - the lead-in silence is cropped: the track starts at its first audible moment, so the video never opens quiet
             - its loudness is set MUSIC_GAP LU (default 15) below the narration's, then ducked further while the
               narration speaks (sidechain), so the music never covers the voice (about 20 dB under it)
             - 0.12 s fade-in (click guard only), 3 s fade-out at the end; loops if shorter than the video
             - warns when asset_library/backsound/catalog.json does not mark the track as cleared
  sfx        WORK/sfx.json (written by `render_video.py all` / `render_video.py sfx`), rendered by sfx.py, unducked
After muxing: render_video.py cover -> "<name> cover.jpg" (every video gets a cover), then qa.py on the result."""
import sys, os, re, json, subprocess, glob
import config as C

ONSET_DB = -35.0      # first 20 ms window louder than this = where the music starts
MUSIC_GAP = 15.0      # music sits this many LU under the narration before ducking (about 20 dB under the voice once ducked)
FADE_OUT = 3.0
TARGET_LUFS = -14.0   # TikTok / Reels / Shorts normalise to about -14 LUFS
TRUE_PEAK = -1.0      # dBTP ceiling
# Voice colour. 'soundcard' = what a vocal sound card does: rumble cut, gentle compression, a touch of presence, and a
# small echo (three short taps, quiet and decaying) so the voice sounds alive without losing clarity.
VOICE_FX = {
    'none': '',
    'soundcard': ('highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1.5,'
                  'equalizer=f=3200:t=q:w=1.2:g=2,aecho=0.9:0.9:40|70|110:0.20|0.12|0.06,'),
}


def arg(name, default=None):
    if name in sys.argv:
        i = sys.argv.index(name); v = sys.argv[i + 1]; del sys.argv[i:i + 2]; return v
    return default


def flag(name):
    if name in sys.argv: sys.argv.remove(name); return True
    return False


def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])


def onset(path, limit=30.0):
    """seconds of (near) silence before the music is audible"""
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-t', str(limit), '-ac', '1', '-ar', '8000',
                          '-f', 's16le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = 160
    w = a[:len(a) // n * n].reshape(-1, n)
    db = 20 * np.log10(np.sqrt((w ** 2).mean(1)) + 1e-9)
    hit = np.where(db > ONSET_DB)[0]
    return max(0.0, hit[0] * n / 8000 - 0.02) if len(hit) else 0.0


def music_dip():
    """SKILL.md "Anti-diam" 9: the music ducks about 12 dB (0.2 s ramps) over WORK/timing.json "music_dip" windows, before
    a punchline or reveal, and comes back on it"""
    try: dips = json.load(open(C.WORK + 'timing.json')).get('music_dip', [])
    except Exception: dips = []
    if not dips: return ''
    f = '*'.join(f'(1-0.75*clip((t-{a - 0.2:.2f})/0.2,0,1)*clip(({b + 0.2:.2f}-t)/0.2,0,1))' for a, b in dips)
    print('music dips:', ', '.join('%.1f-%.1f s' % (a, b) for a, b in dips))
    return f",volume=eval=frame:volume='{f}'"


def licence_note(music):
    """warn unless the backsound catalog marks this track as cleared for publishing"""
    cat = os.path.join(os.path.dirname(os.path.abspath(music)), 'catalog.json')
    e = json.load(open(cat)).get(os.path.basename(music), {}) if os.path.exists(cat) else {}
    if e.get('status') != 'izin':
        print('WARNING backsound %s: status %r in catalog.json. Get permission or use a cleared track before posting,'
              ' platforms may mute the video.' % (os.path.basename(music), e.get('status', 'not listed')))


music = arg('--music', os.environ.get('SAMBASKU_MUSIC'))
if music and not os.path.exists(music):           # a bare name ('kapal_belon.mp3') = a track in asset_library/backsound (22)
    lib = os.path.join(os.path.dirname(C.ENGINE.rstrip('/')), 'asset_library', 'backsound', os.path.basename(music))
    if not os.path.exists(lib): raise SystemExit('--music: %s not found (nor in asset_library/backsound)' % music)
    music = lib
use_sfx = not flag('--no-sfx'); make_cover = not flag('--no-cover')
gap = float(arg('--music-gap', MUSIC_GAP))
vfx = arg('--voice-fx', os.environ.get('SAMBASKU_VOICE_FX', 'soundcard'))
if vfx not in VOICE_FX: raise SystemExit('--voice-fx: one of ' + ', '.join(VOICE_FX))
name = sys.argv[1] if len(sys.argv) > 1 else 'video.mp4'
out = C.WORK + name; crf = sys.argv[2] if len(sys.argv) > 2 else '18'
parts = sorted(glob.glob(C.WORK + 'build/s[0-9][0-9].mp4'))
if not parts: raise SystemExit('no scene files in ' + C.WORK + 'build/ - run: python3 render_video.py all')
lst = C.WORK + 'build/list.txt'; open(lst, 'w').write(''.join("file '%s'\n" % p for p in parts))
joined = C.WORK + 'build/joined.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined], check=True)

# 1. audio mix -> build/mix.wav
narr = C.find_audio(); dur = C.duration(narr)
if VOICE_FX[vfx]:                                # process the voice first, so the music level and ducking follow
    voice = C.WORK + 'build/voice.wav'           # the voice as it will actually sound
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', narr, '-af', VOICE_FX[vfx].rstrip(','), '-c:a', 'pcm_s24le', voice], check=True)
    narr = voice
ins = ['-i', narr]; fc = ['[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[n][sc]']; mixin = ['[n]']
print('voice fx:', vfx)
if music:
    licence_note(music)
    t0 = onset(music); gain = (lufs(narr) - gap) - lufs(music); fo = max(0.0, dur - FADE_OUT)
    ins += ['-i', music]
    fc += [f'[1:a]atrim=start={t0:.3f},asetpts=PTS-STARTPTS,aloop=loop=-1:size=2e9,atrim=0:{dur:.3f},'
           f'aresample=48000,aformat=channel_layouts=stereo,volume={gain:.2f}dB,'
           f'afade=t=in:d=0.12,afade=t=out:st={fo:.3f}:d={FADE_OUT}{music_dip()}[m]',
           '[m][sc]sidechaincompress=threshold=0.05:ratio=3:attack=40:release=600:makeup=1[md]']
    mixin.append('[md]')
    print('music: %s, cropped %.2f s of lead-in, gain %+.1f dB (%.0f LU under narration, ducked under speech)'
          % (os.path.basename(music), t0, gain, gap))
if use_sfx and os.path.exists(C.WORK + 'sfx.json'):
    import sfx
    cues = json.load(open(C.WORK + 'sfx.json'))
    ins += ['-i', sfx.render(cues, dur, C.WORK + 'build/sfx.wav')]
    fc.append(f'[{len(ins) // 2 - 1}:a]aresample=48000[fx]'); mixin.append('[fx]')
    tk = [c[0] for c in cues if c[1] == 'tick']; runs = sum(1 for a, b in zip(tk, tk[1:]) if b - a < 0.4)
    print('sfx: %d cues, %d moments (a tick run counts once)' % (len(cues), len(cues) - runs))
if len(mixin) == 1: fc[0] = '[0:a]aresample=48000,aformat=channel_layouts=stereo[n]'
fc.append(''.join(mixin) + f'amix=inputs={len(mixin)}:normalize=0:duration=first[a]')
mix = C.WORK + 'build/mix.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[a]', '-t', f'{dur:.3f}',
                '-c:a', 'pcm_s24le', mix], check=True)

# 2. loudness: gain to TARGET_LUFS, true-peak limiter at TRUE_PEAK (oversampled)
g = TARGET_LUFS - lufs(mix)
lim = 10 ** (TRUE_PEAK / 20)
af = f'volume={g:.2f}dB,aresample=192000,alimiter=limit={lim:.4f}:attack=1:release=60:level=false,aresample=48000'
print('loudness: %+.1f dB to %.0f LUFS, true peak <= %.0f dBTP' % (g, TARGET_LUFS, TRUE_PEAK))

# 3. mux
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', joined, '-i', mix, '-map', '0:v', '-map', '1:a', '-af', af,
                '-c:v', 'libx264', '-crf', crf, '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                '-shortest', '-movflags', '+faststart', out], check=True)
print(out, '%.1f MiB' % (os.path.getsize(out) / 2**20))

# 4. cover, 5. QA
here = os.path.dirname(os.path.abspath(__file__))
if make_cover:
    rv = C.WORK + 'scripts/render_video.py'          # the episode's scenes (engine scripts run from the episode folder)
    subprocess.run([sys.executable, rv if os.path.exists(rv) else os.path.join(here, 'render_video.py'), 'cover', os.path.splitext(name)[0] + ' cover.jpg'], check=True)
subprocess.run([sys.executable, os.path.join(here, 'qa.py'), out])
