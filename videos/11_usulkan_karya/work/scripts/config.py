"""Shared configuration + input discovery for the presenter-video kit.

Environment variables
  SAMBASKU_INPUT  folder with the user's attachments (mp3 + images). Files are recognised BY NAME (see ROLES).
  SAMBASKU_WORK   scratch/output folder (pauses.json, env.npy, targets.json, build/, frames/). Default ./work
  SAMBASKU_GEO    path to a Kalimantan Barat kabupaten GeoJSON (property NAME_2). NOT bundled (licence).
"""
import os, re, json, subprocess

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(PKG, 'assets') + '/'
FONTS = os.path.join(PKG, 'fonts') + '/'
FD = FONTS + 'Poppins-'
IN = (os.environ.get('SAMBASKU_INPUT') or os.path.join(os.getcwd(), 'input')).rstrip('/') + '/'
FPS = int(os.environ.get('SAMBASKU_FPS') or 30)   # 30 default; 60 = smoother, render time x2 (Tuan, after 11)
WORK = (os.environ.get('SAMBASKU_WORK') or os.path.join(os.getcwd(), 'work')).rstrip('/') + '/'
GEO = os.environ.get('SAMBASKU_GEO') or (WORK + 'geo/kabupaten_kalbar.geojson')
os.makedirs(WORK, exist_ok=True)

# role -> filename keywords (lower-case substrings). First matching file wins; list order = priority.
ROLES = {
    'home':  ['home', 'beranda', 'utama'],
    'plist': ['periksa_list'],
    'voted': ['periksa_voted'],
    'detail': ['detail_lemma'],
    'bulk':  ['bulk_usulkan'],
    'mine':  ['kontribusi_saya'],
    'profil': ['profil_saya'],
    'ep04':  ['ep04_cover'],
    'explore': ['eksplorasi'],
    'hub':   ['hub', 'komunitas', 'community', 'jaringan', 'network'],
    'map':   ['map', 'peta', 'wisata'],
    'enc':   ['enc', 'ensiklopedia', 'kamus', 'budaya', 'wiki'],
    'logo':  ['logo'],
    'cta':   ['cta', 'penutup', 'closing', 'download', 'unduh'],
    'sheet': ['sheet', 'character', 'karakter', 'maskot', 'mascot', 'presenter'],
    # 08_data_dan_statistik
    'dlist': ['listing_data'], 'dpick': ['select_kecamatan'], 'infog': ['sample_data_dan'], 'kprof': ['kecamatan_profile'],
    'kdata': ['kecamatan_data_statistik'], 'kmap': ['sample_cluster'], 'ksel': ['kecamatan_selected'],
    'line': ['sample_line_chart'], 'vbar': ['sample_vertical'], 'cmp': ['sample_compare'], 'lcmp': ['line_chart_compare'],
    'webabout': ['web_about'], 'weblist': ['web_listing'],
    # 10_bukan_fomo (github-pages/screenshoots)
    'kbeta': ['kamus_sambas_v1_beta'], 'kv1': ['kamus_sambas_v1.'], 'fb': ['facebook_history'], 'store': ['artefact_store'],
    # 11_usulkan_karya
    'start': ['start_usulan'], 'kreator': ['karya_kreator'],
    'form': ['form_usulan_lagu'], 'usulan': ['usulan_karya_saya'], 'hasil': ['hasil_pencarian_pillo'],
}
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


def find_audio():
    a = [f for f in listing() if f.lower().endswith(('.mp3', '.wav', '.m4a', '.ogg', '.flac'))]
    if not a:
        raise SystemExit('No narration audio in ' + IN + ' (set SAMBASKU_INPUT)')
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
