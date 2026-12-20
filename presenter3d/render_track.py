"""Render trek presenter 3D untuk pipeline video (tahap 5), dipanggil oleh p3d_bridge.py:

    blender -b --python presenter3d/render_track.py -- spec.json out_dir start end

Tiap frame spec (15 fps) berisi pose, flip, pose sebelumnya, aksen, amplop, bukaan mulut, kedip,
semuanya dihitung oleh char4.py; script ini hanya memasang pose dan merender PNG RGBA
`out_dir/NNNNN.png` dengan titik tengah mata di `spec["eye"]` (kontrak kanvas char4).
Frame yang sudah ada dilewati (bisa dilanjutkan bila terputus).
"""
import json
import os
import sys
import time

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_model  # noqa: E402
from face import EYE_Z, lip_flap  # noqa: E402
from preview import setup_scene  # noqa: E402
from rig import apply_pose, gesture  # noqa: E402

PX_PER_UNIT = 380  # tinggi kepala (puncak rambut sampai dagu) sama dengan presenter 2D (~395 px, char4 K=2.4)
BLEND = 0.3  # detik transisi antar pose


def _ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    spec_path, out_dir, start, end = argv[0], argv[1], int(argv[2]), int(argv[3])
    spec = json.load(open(spec_path))
    w, h = spec["size"]
    ex, ey = spec["eye"]
    assert ex == w / 2, "kamera presenter 3D mengasumsikan mata di tengah horizontal kanvas"
    objs = build_model.build()
    setup_scene(w, h, ortho_scale=max(w, h) / PX_PER_UNIT, target_z=EYE_Z - (h / 2 - ey) / PX_PER_UNIT)
    sc = bpy.context.scene
    t0 = time.time()
    done = 0
    for f in range(start, end):
        path = os.path.join(out_dir, f"{f:05d}.png")
        if os.path.exists(path):
            continue
        fr = spec["frames"][f]
        t = _ease(fr["u"] / BLEND) if fr["prev"] else 1.0
        apply_pose(objs, fr["pose"], gesture(fr["pose"], fr["u"], fr["g"], fr["ac"], fr["ev"]),
                   prev=fr["prev"], t=t, flip=fr["flip"], prev_flip=fr["prev_flip"])
        lip_flap(objs["P_Face"], fr["mouth"], fr["blink"])
        sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
        done += 1
    print(f"[presenter3d] trek {start}-{end}: {done} frame, {time.time() - t0:.1f} dtk")


if __name__ == "__main__":
    main()
