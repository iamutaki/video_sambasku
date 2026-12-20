"""Lembar pratinjau tahap 3: ekspresi wajah dari shape key + deretan kepala character sheet.

Jalankan dari root content_video:  blender -b --python presenter3d/preview_face.py
Hasil: presenter3d/out/stage3_faces.png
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
from face import set_expression  # noqa: E402
from palette import NAVY_BG  # noqa: E402
from preview import OUT, REF_SHEET, check_alpha, fit_nearest, load_rgba, paste, setup_scene  # noqa: E402

TILE = 400
EXPRESSIONS = (
    ("netral", 0, {}),
    ("kedip", 0, {"Blink": 1}),
    ("bicara_kecil", 0, {"Mouth_Small": 1}),
    ("bicara_sedang", 0, {"Mouth_Mid": 1}),
    ("tertawa", 0, {"Eyes_Happy": 1, "Mouth_Wide": 1, "Brow_Up": 0.4}),
    ("kaget", 0, {"Eyes_Wide": 1, "Mouth_O": 1, "Brow_Up": 1}),
    ("berpikir", 0, {"Brow_Frown": 0.7, "Blink": 0.25}),
    ("tiga_perempat", 30, {"Mouth_Mid": 1}),
)
COLS = 4
REF_ROW = (470, 40, 1460, 330)  # deretan kepala di sheet (atas-kiri)


def main():
    t0 = time.time()
    objs = build_model.build()
    face = objs["P_Face"]
    pivot = setup_scene(TILE, TILE, ortho_scale=1.25, target_z=build_model.HEAD_C.z - 0.1)
    os.makedirs(OUT, exist_ok=True)
    tiles = []
    for name, deg, values in EXPRESSIONS:
        set_expression(face, **values)
        pivot.rotation_euler = (0, 0, math.radians(deg))
        path = os.path.join(OUT, f"stage3_{name}.png")
        bpy.context.scene.render.filepath = path
        bpy.ops.render.render(write_still=True)
        tiles.append(path)
    rows = math.ceil(len(tiles) / COLS)
    sheet = load_rgba(REF_SHEET)
    sh = sheet.shape[0]
    x0c, y0c, x1c, y1c = REF_ROW
    ref = fit_nearest(sheet[sh - y1c:sh - y0c, x0c:x1c], COLS * TILE - 20, 10 ** 6)
    ref_h = ref.shape[0] + 20
    W, H = COLS * TILE, rows * TILE + ref_h
    canvas = np.zeros((H, W, 4), dtype=np.float32)
    canvas[..., :3] = np.array(NAVY_BG, dtype=np.float32) / 255.0
    canvas[..., 3] = 1.0
    ok = True
    for i, p in enumerate(tiles):
        px = load_rgba(p)
        ok &= check_alpha(px, os.path.basename(p))
        r, c = divmod(i, COLS)
        paste(canvas, px, c * TILE, H - (r + 1) * TILE)  # baris dihitung dari bawah
    paste(canvas, ref, (W - ref.shape[1]) // 2, 10)
    img = bpy.data.images.new("faces", W, H, alpha=True)
    img.pixels = canvas.ravel().tolist()
    out = os.path.join(OUT, "stage3_faces.png")
    img.filepath_raw, img.file_format = out, "PNG"
    img.save()
    keys = [k.name for k in face.data.shape_keys.key_blocks]
    print(f"[presenter3d] shape key: {', '.join(keys)}")
    print(f"[presenter3d] lembar: {out} ({'alpha OK' if ok else 'alpha GAGAL'}) total {time.time() - t0:.1f} dtk")
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
