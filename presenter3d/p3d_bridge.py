"""Jembatan pipeline video 2D (char4.py / render_video.py) ke presenter 3D (tahap 5).

Dipakai bila SAMBASKU_3D=1. Alur:
1. `ensure()` (proses utama, sebelum worker render): hitung parameter per frame 15 fps memakai fungsi
   char4 yang sama dengan presenter 2D (pose cue + flip, aksen, amplop, mouth_at, blink_at), lalu
   render trek PNG RGBA lewat Blender, paralel per rentang frame. Cache di WORK/build/p3d/<hash>/,
   hash = spec + kode presenter3d, jadi render ulang hanya bila ada yang berubah.
2. `frame(g)` (worker mana pun): ambil PNG frame untuk detik g. Gerak napas/goyang/pop/naik, PIP, dan
   fade tetap dikerjakan kode 2D di atas frame ini.
Tanpa bpy: modul ini dijalankan Python pipeline (.venv-video).
"""
import glob
import hashlib
import json
import os
import shutil
import subprocess
import time

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 15
_STATE = {"dir": None, "n": 0, "cache": {}}


def _code_hash():
    h = hashlib.sha1()
    for p in sorted(glob.glob(os.path.join(HERE, "*.py"))):
        if os.path.basename(p) != "p3d_bridge.py":
            h.update(open(p, "rb").read())
    return h.hexdigest()


def _frames(c4, cues, env, dur):
    out = []
    for f in range(int(dur * FPS) + 2):
        g = f / FPS
        i = max([j for j, c in enumerate(cues) if g >= c[0]] or [0])
        t0, pose, flip = cues[i]
        prev = cues[i - 1] if i > 0 else None
        out.append(dict(
            g=round(g, 4), u=round(g - t0, 4), pose=pose, flip=bool(flip),
            prev=prev[1] if prev else None, prev_flip=bool(prev[2]) if prev else False,
            ac=round(c4.accent(env, g), 4), ev=round(c4.envf(env, g), 4),
            mouth=c4.mouth_at(env, g), blink=round(c4.blink_at(g, cues=cues), 4)))
    return out


def ensure(c4, cues, env, work_dir, dur, size, eye, jobs=None):
    """Pastikan trek presenter 3D untuk narasi + cue ini sudah dirender; kembalikan foldernya."""
    spec = dict(version=1, fps=FPS, size=list(size), eye=list(eye), frames=_frames(c4, cues, env, dur))
    key = hashlib.sha1(json.dumps(spec, sort_keys=True).encode() + _code_hash().encode()).hexdigest()[:12]
    root = os.path.join(work_dir, "build", "p3d")
    out = os.path.join(root, key)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(root, "current.txt"), "w").write(key)
    _STATE.update(dir=out, n=len(spec["frames"]), cache={})
    if os.path.exists(os.path.join(out, "done")):
        return out
    spec_path = os.path.join(out, "spec.json")
    json.dump(spec, open(spec_path, "w"))
    n = len(spec["frames"])
    jobs = jobs or int(os.environ.get("SAMBASKU_P3D_JOBS", "4"))
    blender = os.environ.get("SAMBASKU_BLENDER", "blender")
    cuts = [round(n * k / jobs) for k in range(jobs + 1)]
    print(f"[presenter3d] render trek {n} frame ({FPS} fps) di {jobs} proses Blender -> {out}", flush=True)
    t0 = time.time()
    procs = []
    for j, (a, b) in enumerate(zip(cuts, cuts[1:])):
        log = open(os.path.join(out, f"log_{j}.txt"), "w")
        procs.append(subprocess.Popen(
            [blender, "-b", "--python", os.path.join(HERE, "render_track.py"), "--", spec_path, out, str(a), str(b)],
            stdout=log, stderr=subprocess.STDOUT))
    rcs = [p.wait() for p in procs]
    missing = [f for f in range(n) if not os.path.exists(os.path.join(out, f"{f:05d}.png"))]
    if any(rcs) or missing:
        raise RuntimeError(f"render presenter 3D gagal: {len(missing)} frame hilang, lihat {out}/log_*.txt")
    open(os.path.join(out, "done"), "w").write(f"{n} frame, {time.time() - t0:.0f} dtk\n")
    print(f"[presenter3d] trek selesai: {time.time() - t0:.0f} dtk", flush=True)
    for d in glob.glob(os.path.join(root, "*", "done")):  # satu narasi per folder kerja: trek lama tak terpakai
        old = os.path.dirname(d)
        if old != out:
            shutil.rmtree(old)
    return out


def frame(g, work_dir):
    """PNG RGBA presenter untuk detik g (kanvas kontrak char4)."""
    if _STATE["dir"] is None:  # worker baru (spawn): baca trek terakhir yang disiapkan ensure()
        root = os.path.join(work_dir, "build", "p3d")
        cur = os.path.join(root, "current.txt")
        if not os.path.exists(cur):
            raise FileNotFoundError("trek presenter 3D belum dirender: panggil char4.ensure_3d() dulu")
        d = os.path.join(root, open(cur).read().strip())
        _STATE.update(dir=d, n=len(glob.glob(os.path.join(d, "*.png"))), cache={})
    f = min(max(int(g * FPS + 1e-6), 0), _STATE["n"] - 1)
    cache = _STATE["cache"]
    if f not in cache:
        if len(cache) > 8:
            cache.clear()
        cache[f] = Image.open(os.path.join(_STATE["dir"], f"{f:05d}.png")).convert("RGBA")
    return cache[f]
