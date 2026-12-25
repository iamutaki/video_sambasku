"""Pack this repo as a skill ZIP for Claude on the web (Settings > Capabilities > Skills > upload).

  .venv-video/bin/python web_skill/build.py            (from content_video/) -> web_skill/sambasku-video-style.zip

Layout: one root folder with exactly one SKILL.md (web_skill/SKILL.web.md), scripts/, repo/ (guides, engine, scripts of
past episodes) and sprites/ (engine PNGs as WebP). scripts/setup.py rebuilds content_video/ from it in the sandbox.
Claude refuses a ZIP with more than 200 files, so only the characters in CAST travel (Tuan, 2026-12-25: Gufron and Arman)
and PLAN is filled from the top until MAX_FILES: what does not fit is listed and left out, newest episodes first in. The repo's own SKILL.md travels as repo/PANDUAN_INTI.md, because a skill holds one SKILL.md.
Only files tracked by git are packed: ignored files (GADM map, backsound, videos, caches) can never slip in.
Run it again after changing a rule or the engine, then upload the new ZIP."""
import io, os, re, subprocess, sys, zipfile
from concurrent.futures import ProcessPoolExecutor
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NAME = 'sambasku-video-style'
OUT = os.path.join(HERE, NAME + '.zip')
MAX = 30 * 1000 * 1000                           # bytes: Claude's 30 MB file limit
MAX_FILES = 195                                  # Claude's limit is 200
CAST = 'gufron|arman'
ARB = os.path.join(ROOT, '..', 'mobile', 'lib', 'l10n', 'app_id.arb')   # app wording the script rules point to

SPRITE = re.compile(r'^(engine/assets/((hd/)?(%s)/[^/]+|logo_full_raw)|asset_library/sprites_hd/(%s)/chibi/[^/]+)\.png$' % (CAST, CAST))
SHOTS = ('26_kata_hari_ini_', '19_usaha_home_eksplorasi', '19_usaha_usaha_listing', '05_tambah_kata_kontribusi', '05_tambah_kata_profil',
         '04_verifikasi_detail', '04_verifikasi_periksa_list', '03_karya_ensiklopedia', '11_usulkan_karya_home', '14_siapa_yang_bayar_home',
         '20_level_gelar_profile_public', '17_tujuman_home', '08_data_dan_statistik_mobile_listing')
# (pattern, how many episodes from the newest, None = no limit): required first, then what is nice to have
PLAN = [(re.compile(p), n) for p, n in (
    (r'^(AGENTS\.md|SKILL\.md|notes\.md|style_tokens\.json|skill/[^/]+\.md)$', None),
    (r'^engine/(README\.md|(?!vs_|prep|sprclean|sprite_refine)[^/]+\.py|(templates|fonts|geo|assets/models)/.*)$', None),
    (SPRITE.pattern, None),
    (r'^asset_library/(catalog\.(md|json)|backsound/catalog\.json|logo/.*|sfx/samples/.*)$', None),
    (r'^videos/(README\.md|calendar\.csv)$', None),
    (r'^videos/12_[^/]+/(narasi\.md|elevenlabs\.txt|work/targets\.json|work/scripts/render_video\.py)$', None),   # the reference
    (r'^videos/[^/]+/(narasi\.md|elevenlabs\.txt)$', 17),
    (r'^videos/(19|26|35)_[^/]+/work/((roles|targets)\.json|scripts/render_video\.py|[^/]*cover\.jpg)$', None),    # Arman, newest look
    (r'^videos/[^/]+/(caption\.txt|strategy\.md)$', 4), (r'^videos/[^/]+/(requirement\.md|variants\.json|voicestudio\.txt)$', 1),
    (r'^asset_library/images/(%s)' % '|'.join(SHOTS), None))]


def choose(files):
    """the files that travel: PLAN from the top, each file once, cut at MAX_FILES (SKILL.md, scripts/ and the ARB included)"""
    out = []; room = MAX_FILES - 2 - len([f for f in os.listdir(os.path.join(HERE, 'scripts')) if f.endswith('.py')])
    eps = sorted({f.split('/')[1] for f in files if re.match(r'^videos/\d+_', f)}, reverse=True)
    for rx, n in PLAN:
        new = [f for f in files if f not in out and rx.match(f) and (n is None or f.split('/')[1] in eps[:n])]
        new.sort(key=lambda f: f.split('/')[1] if f.startswith('videos/') else '', reverse=True)
        if len(out) + len(new) > room: print('left out (over %d files): %s' % (MAX_FILES, ', '.join(new[room - len(out):])))
        out += new[:room - len(out)]
    return out


def webp(f):
    """an engine sprite as WebP: lossless, except the big HD ones (quality 95, mean error about 1 of 255)"""
    lossless = '/hd/' not in f and 'sprites_hd' not in f
    b = io.BytesIO(); im = Image.open(os.path.join(ROOT, f))
    if im.mode not in ('RGB', 'RGBA'): im = im.convert('RGBA')
    im.save(b, 'WEBP', lossless=lossless, quality=100 if lossless else 95, method=4, alpha_quality=100, exact=lossless,
            use_sharp_yuv=not lossless)
    return b.getvalue()


def main():
    files = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True, check=True).stdout.decode().split('\0')
    files = choose([f for f in files if f and os.path.isfile(os.path.join(ROOT, f))])
    size = {}; pngs = [f for f in files if SPRITE.match(f)]
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 4) - 2)) as ex: packed = dict(zip(pngs, ex.map(webp, pngs)))
    with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        def add(arc, data):
            z.writestr(zipfile.ZipInfo(NAME + '/' + arc, (2026, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)
            k = '/'.join(arc.split('/')[:3 if arc.startswith('repo/') else 1])
            size[k] = size.get(k, 0) + z.getinfo(NAME + '/' + arc).compress_size
        add('SKILL.md', open(os.path.join(HERE, 'SKILL.web.md'), 'rb').read())
        for f in sorted(os.listdir(os.path.join(HERE, 'scripts'))):
            if f.endswith('.py'): add('scripts/' + f, open(os.path.join(HERE, 'scripts', f), 'rb').read())
        for f in files:
            p = os.path.join(ROOT, f)
            if SPRITE.match(f): add('sprites/' + f[:-4] + '.webp', packed[f])
            else:
                add('repo/content_video/' + ('PANDUAN_INTI.md' if f == 'SKILL.md' else f), open(p, 'rb').read())
        if os.path.exists(ARB): add('repo/mobile/lib/l10n/app_id.arb', open(ARB, 'rb').read())
        else: print('WARN  %s not found: the ZIP goes without the app wording' % ARB)

    names = zipfile.ZipFile(OUT).namelist(); n = os.path.getsize(OUT); bad = []
    if [x for x in names if x.lower().endswith('/skill.md')] != [NAME + '/SKILL.md']: bad.append('more than one SKILL.md')
    if {x.split('/')[0] for x in names} != {NAME}: bad.append('more than one root folder')
    fm = open(os.path.join(HERE, 'SKILL.web.md'), encoding='utf-8').read().split('---')[1]
    if re.search(r'^name: (.*)$', fm, re.M).group(1) != NAME: bad.append('name in SKILL.web.md is not ' + NAME)
    d = len(re.search(r'^description: (.*)$', fm, re.M).group(1))
    if d > 200: bad.append('description is %d characters, keep it under 200' % d)
    if len(names) > MAX_FILES: bad.append('%d files, Claude takes 200' % len(names))
    if n > MAX: bad.append('%.1f MB is over 30 MB' % (n / 1e6))
    for k, v in sorted(size.items(), key=lambda x: -x[1])[:8]: print('%7.2f MB  %s' % (v / 1e6, k))
    print('%s  %.1f MB, %d files, description %d characters' % (os.path.relpath(OUT, ROOT), n / 1e6, len(names), d))
    if bad: sys.exit('FAIL  ' + '; '.join(bad))
    print('PASS')


if __name__ == '__main__': main()
