"""Shared configuration + input discovery for the presenter-video engine (content_video/engine).

Run every engine script FROM THE EPISODE FOLDER (videos/NN_slug/): input/ and work/ are found from the current folder.
Sprites, fonts and shared data come from the engine (engine/assets, engine/fonts, engine/geo).

Environment variables
  SAMBASKU_INPUT  folder with the user's attachments (mp3 + images). Files are recognised BY NAME (see ROLES).
  SAMBASKU_WORK   scratch/output folder (pauses.json, env.npy, targets.json, build/, frames/). Default ./work
  SAMBASKU_GEO    path to a Kalimantan Barat kabupaten GeoJSON (property NAME_2). NOT bundled (licence).
"""
import os, re, json, subprocess

ENGINE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ENGINE, 'assets') + '/'
FONTS = os.path.join(ENGINE, 'fonts') + '/'
FD = FONTS + 'Poppins-'
IN = (os.environ.get('SAMBASKU_INPUT') or os.path.join(os.getcwd(), 'input')).rstrip('/') + '/'
FPS = int(os.environ.get('SAMBASKU_FPS') or 30)   # 30 default; 60 = smoother, render time x2 (Tuan, after 11)
WORK = (os.environ.get('SAMBASKU_WORK') or os.path.join(os.getcwd(), 'work')).rstrip('/') + '/'
os.makedirs(WORK, exist_ok=True)


def geo_file(name):
    """work/geo/<name> when the episode has its own copy, else engine/geo/<name> (shared)"""
    p = WORK + 'geo/' + name
    return p if os.path.exists(p) else os.path.join(ENGINE, 'geo', name)


GEO = os.environ.get('SAMBASKU_GEO') or geo_file('kabupaten_kalbar.geojson')

# role -> filename keywords (lower-case substrings). First matching file wins; list order = priority.
ROLES = {
    'home':  ['home', 'beranda', 'utama'],
    'map':   ['map', 'peta', 'wisata'],
    'enc':   ['enc', 'ensiklopedia', 'kamus', 'budaya', 'wiki'],
    'hub':   ['hub', 'komunitas', 'community', 'jaringan', 'network'],
    'logo':  ['logo'],
    'cta':   ['cta', 'penutup', 'closing', 'download', 'unduh'],
    'sheet': ['sheet', 'character', 'karakter', 'maskot', 'mascot', 'presenter'],
    'store': ['artefact_store'],
}
# Episode screenshots: work/roles.json {"role": ["keyword", ...]} adds roles for that episode only (no engine edit).
if os.path.exists(WORK + 'roles.json'):
    ROLES.update(json.load(open(WORK + 'roles.json')))
IMG_EXT = ('.png', '.jpg', '.jpeg', '.webp')


def listing():
    return sorted(os.listdir(IN)) if os.path.isdir(IN) else []


def find(role):
    """Return the full path of the input file for `role`, or None. Matching is by file name only."""
    files = [f for f in listing() if f.lower().endswith(IMG_EXT)]
    for kw in ROLES[role]:
        for f in files:
            if kw in f.lower():
                return IN + f
    return None


AUDIO_EXT = ('.mp3', '.wav', '.m4a', '.ogg', '.flac')
VS_DIR = 'voicestudio/'          # engine/vs_generate.py keeps its clips and narration here


def find_audio():
    """The narration: the first audio file in INPUT itself (by name); without one, the VoiceStudio narration
    INPUT/voicestudio/VoiceStudio_*.wav written by engine/vs_generate.py (its per-line clips there are not it)."""
    a = [f for f in listing() if f.lower().endswith(AUDIO_EXT)]
    if not a and os.path.isdir(IN + VS_DIR):
        a = [VS_DIR + f for f in sorted(os.listdir(IN + VS_DIR)) if f.startswith('VoiceStudio_') and f.lower().endswith(AUDIO_EXT)]
    if not a:
        raise SystemExit('No narration audio in ' + IN + ' or ' + IN + VS_DIR + ' (set SAMBASKU_INPUT)')
    return IN + a[0]


def duration(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                         capture_output=True, text=True).stdout.strip()
    return round(float(out), 3)


def load_targets():
    """Scene cut targets (seconds, ascending) = where one scene ends and the next begins.
    Claude writes WORK/targets.json (a JSON list) after listening/analysing the narration; each is snapped
    to the nearest speech pause. Falls back to the original SambasKu narration's cuts."""
    p = WORK + 'targets.json'
    if os.path.exists(p):
        return json.load(open(p))
    return [4.24, 11.62, 22.70, 35.57, 40.47, 49.59, 61.86, 75.16, 85.68, 97.33, 106.99, 109.75]


def geo_path():
    if not os.path.exists(GEO):
        raise SystemExit('GeoJSON not found: %s\nSet SAMBASKU_GEO to a Kalimantan Barat kabupaten GeoJSON '
                         '(feature property NAME_2, e.g. "Sambas"). See references/map.md.' % GEO)
    return GEO
