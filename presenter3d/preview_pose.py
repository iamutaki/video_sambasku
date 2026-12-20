"""Lembar pratinjau tahap 4: pose rig (depan + 3/4) dan potongan pose dari character sheet.

Jalankan dari root content_video:  blender -b --python presenter3d/preview_pose.py
Hasil: presenter3d/out/stage4_poses.png
"""
import math
import os
import sys
import time

import bpy
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_model  # noqa: E402
from palette import NAVY_BG  # noqa: E402
from preview import OUT, REF_SHEET, check_alpha, fit_nearest, load_rgba, paste, setup_scene  # noqa: E402
from rig import POSES, apply_pose  # noqa: E402

TW, TH = 400, 480
VIEWS = (0, 30)
# potongan pose di sheet (atas-kiri): menunjuk, lipat tangan, terbuka, berpikir
REF_CROPS = ((455, 355, 725, 680), (740, 355, 990, 680), (990, 355, 1285, 680), (1285, 355, 1515, 680))


def main():
    t0 = time.time()
    objs = build_model.build()
    pivot = setup_scene(TW, TH, ortho_scale=2.1, target_z=1.42)
    os.makedirs(OUT, exist_ok=True)
    names = list(POSES)
    tiles = []
    for name in names:
        apply_pose(objs, name)
        for deg in VIEWS:
            pivot.rotation_euler = (0, 0, math.radians(deg))
            path = os.path.join(OUT, f"stage4_{name}_{deg}.png")
            bpy.context.scene.render.filepath = path
            bpy.ops.render.render(write_still=True)
            tiles.append(path)
    cols, rows = len(names), len(VIEWS)
    sheet = load_rgba(REF_SHEET)
    sh = sheet.shape[0]
    W = cols * TW
    ref_h = 300
    H = rows * TH + ref_h
    canvas = np.zeros((H, W, 4), dtype=np.float32)
    canvas[..., :3] = np.array(NAVY_BG, dtype=np.float32) / 255.0
    canvas[..., 3] = 1.0
    ok = True
    for i, p in enumerate(tiles):
        px = load_rgba(p)
        ok &= check_alpha(px, os.path.basename(p))
        c, r = divmod(i, rows)
        paste(canvas, px, c * TW, H - (r + 1) * TH)
    slot = W // len(REF_CROPS)
    for j, (x0, y0, x1, y1) in enumerate(REF_CROPS):
        ref = fit_nearest(sheet[sh - y1:sh - y0, x0:x1], slot - 20, ref_h - 20)
        paste(canvas, ref, j * slot + (slot - ref.shape[1]) // 2, (ref_h - ref.shape[0]) // 2)
    img = bpy.data.images.new("poses", W, H, alpha=True)
    img.pixels = canvas.ravel().tolist()
    out = os.path.join(OUT, "stage4_poses.png")
    img.filepath_raw, img.file_format = out, "PNG"
    img.save()
    print(f"[presenter3d] pose: {', '.join(names)}")
    print(f"[presenter3d] lembar: {out} ({'alpha OK' if ok else 'alpha GAGAL'}) total {time.time() - t0:.1f} dtk")
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
