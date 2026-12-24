"""Rebuild the SambasKu content_video workspace from this skill (the skill folder itself may be read-only).

  python scripts/setup.py [DEST]            guides, engine and sprites -> DEST/content_video   (enough for scripts)
  python scripts/setup.py [DEST] --video    also installs what rendering needs and draws a test frame

DEST defaults to ~/sambasku. Safe to run again: files that already exist are kept, so work in progress survives."""
import importlib, os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PILLOW = 'pillow<13'                # the engine uses Image.fromarray(a, mode), which Pillow 13 drops
PIP = {'numpy': 'numpy', 'PIL': PILLOW, 'cv2': 'opencv-python-headless', 'scipy': 'scipy', 'shapely': 'shapely',
       'skia': 'skia-python'}
APT = {'ffmpeg': ['ffmpeg'], 'ffprobe': ['ffmpeg'], 'tesseract': ['tesseract-ocr', 'tesseract-ocr-ind']}


def run(cmd):
    try: r = subprocess.run(cmd, capture_output=True, text=True)
    except FileNotFoundError: return False, cmd[0] + ' not found'
    return r.returncode == 0, (r.stdout + r.stderr).strip()


def importable(mod): return run([sys.executable, '-c', 'import ' + mod])[0]


def pip(pkgs):
    ok, out = run([sys.executable, '-m', 'pip', 'install', '-q', *pkgs])
    if not ok and 'externally-managed' in out:
        ok, out = run([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', *pkgs])
    if not ok: print('WARN  pip install %s failed: %s' % (' '.join(pkgs), out[-300:]))


def apt(pkgs):
    sudo = [] if getattr(os, 'geteuid', lambda: 1)() == 0 else ['sudo', '-n']
    run(sudo + ['apt-get', 'update', '-qq'])
    ok, out = run(sudo + ['apt-get', 'install', '-y', '-qq', *pkgs])
    if not ok: print('WARN  apt-get install %s failed: %s' % (' '.join(pkgs), out[-300:]))


def workspace(dest):
    src = os.path.join(SKILL, 'repo'); new = 0
    for d, _, fs in os.walk(src):
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), src)
            if f == 'PANDUAN_INTI.md': rel = os.path.join(os.path.dirname(rel), 'SKILL.md')
            t = os.path.join(dest, rel)
            if os.path.exists(t): continue
            os.makedirs(os.path.dirname(t), exist_ok=True); shutil.copyfile(os.path.join(d, f), t); new += 1
    cv = os.path.join(dest, 'content_video')
    py = os.path.join(cv, '.venv-video', 'bin', 'python')      # the guides call this path: point it at this Python
    if not os.path.exists(py):
        os.makedirs(os.path.dirname(py), exist_ok=True)
        open(py, 'w').write('#!/bin/sh\nexec "%s" "$@"\n' % sys.executable); os.chmod(py, 0o755)
    return cv, new


def sprites(cv):
    from PIL import Image
    src = os.path.join(SKILL, 'sprites'); jobs = []
    for d, _, fs in os.walk(src):
        for f in fs:
            p = os.path.join(d, f); t = os.path.join(cv, os.path.relpath(p, src))[:-5] + '.png'
            if not os.path.exists(t): os.makedirs(os.path.dirname(t), exist_ok=True); jobs.append((p, t))
    def one(j): Image.open(j[0]).save(j[1] + '.tmp', 'PNG', compress_level=1); os.replace(j[1] + '.tmp', j[1])
    with ThreadPoolExecutor() as ex: list(ex.map(one, jobs))
    return len(jobs)


def tools(cv):
    miss = [PIP[m] for m in PIP if not importable(m)]
    if PILLOW not in miss and not run([sys.executable, '-c', 'import PIL; assert int(PIL.__version__.split(".")[0]) < 13'])[0]:
        miss.append(PILLOW)
    if miss: pip(miss)
    need = sorted({p for t in APT if not shutil.which(t) for p in APT[t]})
    if shutil.which('tesseract') and 'ind' not in run(['tesseract', '--list-langs'])[1].split(): need.append('tesseract-ocr-ind')
    if not importable('skia') and sys.platform.startswith('linux'): need += ['libgl1', 'libegl1', 'libfontconfig1']
    if need: apt(need)
    if not importable('skia'):
        # Only the Kalimantan Barat map draws with skia, and its GeoJSON is not in this skill either.
        open(os.path.join(cv, 'engine', 'skia.py'), 'w').write(
            '"""Stand-in written by setup.py: skia-python does not load here. Map scenes cannot be drawn."""\n'
            'from unittest.mock import MagicMock\ndef __getattr__(name):\n'
            '    if name.startswith("__"): raise AttributeError(name)\n    return MagicMock()\n')
        print('WARN  skia-python does not load: everything works except map scenes')
    ok = True
    for m in PIP:
        if m != 'skia' and not importable(m): print('FAIL  python module', m); ok = False
    for t in APT:
        if not shutil.which(t): print('FAIL  program', t); ok = False
    return ok


def main():
    if '-h' in sys.argv or '--help' in sys.argv: raise SystemExit(__doc__)
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    dest = os.path.abspath(os.path.expanduser(args[0] if args else '~/sambasku'))
    cv, new = workspace(dest)
    if not importable('PIL'): pip([PILLOW]); importlib.invalidate_caches()
    print('workspace: %s  (%d files, %d sprites added)' % (cv, new, sprites(cv)))
    if '--video' not in sys.argv: return
    if not tools(cv): raise SystemExit('rendering is not possible here yet, see FAIL above (network access off?)')
    print('tools: OK')
    r = subprocess.run([sys.executable, os.path.join(SKILL, 'scripts', 'smoke_test.py'), cv])
    raise SystemExit(r.returncode)


if __name__ == '__main__': main()
