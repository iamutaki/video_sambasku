"""Lembar pratinjau tahap 2: 4 sudut (depan, 3/4, samping, belakang) + sprite acuan.

Jalankan dari root content_video:  blender -b --python presenter3d/preview.py
Hasil: presenter3d/out/stage2_sheet.png (+ PNG RGBA per sudut).
"""
import math
import os
import sys
import time

import bpy
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_model  # noqa: E402
from palette import NAVY_BG  # noqa: E402

OUT = os.path.join(HERE, "out")
REF_SHEET = os.path.join(HERE, "ref", "character_sheet.png")
# potongan acuan dari sheet (x0, y0, x1, y1, koordinat atas-kiri): kepala utama, chibi sorak
REF_CROPS = ((85, 15, 385, 345), (790, 710, 1020, 990))
W, H = 540, 920
VIEWS = (("depan", 0), ("tiga_perempat", 35), ("samping", 90), ("belakang", 180))
CAM_TARGET_Z = 1.30


def setup_scene(w=W, h=H, ortho_scale=2.75, target_z=CAM_TARGET_Z):
    sc = bpy.context.scene
    engines = {e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items}
    sc.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in engines else "BLENDER_EEVEE_NEXT"
    sc.eevee.taa_render_samples = 16
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.resolution_percentage = 100
    sc.render.film_transparent = True
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = "Standard"  # warna palet keluar apa adanya
    sc.view_settings.look = "None"
    world = bpy.data.worlds.new("W")
    world.color = (0, 0, 0)
    sc.world = world

    pivot = bpy.data.objects.new("Pivot", None)
    sc.collection.objects.link(pivot)
    cam_data = bpy.data.cameras.new("Cam")
    cam_data.type = "ORTHO"
    cam_data.ortho_scale = ortho_scale
    cam = bpy.data.objects.new("Cam", cam_data)
    sc.collection.objects.link(cam)
    cam.location = (0, -10, target_z)
    cam.rotation_euler = (math.radians(90), 0, 0)
    cam.parent = pivot
    sc.camera = cam

    sun_data = bpy.data.lights.new("Key", "SUN")
    sun_data.energy = 3.0
    sun_data.angle = math.radians(5)
    sun_data.use_shadow = False  # toon bersih: nada bayangan hanya dari arah permukaan
    sun = bpy.data.objects.new("Key", sun_data)
    sc.collection.objects.link(sun)
    d = Vector((-0.6, -2.0, 1.6))  # dari kiri-depan-atas kamera
    sun.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
    sun.parent = pivot
    return pivot


def render_views(pivot):
    os.makedirs(OUT, exist_ok=True)
    paths = []
    for name, deg in VIEWS:
        pivot.rotation_euler = (0, 0, math.radians(deg))
        path = os.path.join(OUT, f"stage2_{name}.png")
        bpy.context.scene.render.filepath = path
        t = time.time()
        bpy.ops.render.render(write_still=True)
        print(f"[presenter3d] render {name}: {time.time() - t:.2f} dtk")
        paths.append(path)
    return paths


def load_rgba(path):
    img = bpy.data.images.load(path)
    w, h = img.size
    px = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)  # baris dari bawah
    bpy.data.images.remove(img)
    return px


def fit_nearest(px, box_w, box_h):
    h, w = px.shape[:2]
    k = min(box_w / w, box_h / h)
    nw, nh = max(1, int(w * k)), max(1, int(h * k))
    ys = (np.arange(nh) / k).astype(int).clip(0, h - 1)
    xs = (np.arange(nw) / k).astype(int).clip(0, w - 1)
    return px[ys][:, xs]


def paste(canvas, px, x0, y0):
    h, w = px.shape[:2]
    a = px[..., 3:4]
    region = canvas[y0:y0 + h, x0:x0 + w, :3]
    canvas[y0:y0 + h, x0:x0 + w, :3] = px[..., :3] * a + region * (1 - a)


def check_alpha(px, name):
    corners = [px[0, 0, 3], px[0, -1, 3], px[-1, 0, 3], px[-1, -1, 3]]
    ok = max(corners) == 0 and px[..., 3].max() >= 0.999
    print(f"[presenter3d] alpha {name}: sudut={max(corners):.3f} maks={px[..., 3].max():.3f} {'OK' if ok else 'GAGAL'}")
    return ok


def make_sheet(paths):
    ref_w = W
    sheet_w = W * len(paths) + ref_w
    canvas = np.zeros((H, sheet_w, 4), dtype=np.float32)
    canvas[..., :3] = np.array(NAVY_BG, dtype=np.float32) / 255.0
    canvas[..., 3] = 1.0
    all_ok = True
    for i, p in enumerate(paths):
        px = load_rgba(p)
        all_ok &= check_alpha(px, os.path.basename(p))
        paste(canvas, px, i * W, 0)
    # potongan sheet acuan ditumpuk vertikal di kolom terakhir (atas: kepala, bawah: chibi)
    sheet = load_rgba(REF_SHEET)
    sh = sheet.shape[0]
    slot_h = H // len(REF_CROPS)
    for j, (x0c, y0c, x1c, y1c) in enumerate(REF_CROPS):
        crop = sheet[sh - y1c:sh - y0c, x0c:x1c]  # baris Blender dihitung dari bawah
        ref = fit_nearest(crop, ref_w - 20, slot_h - 20)
        y0 = H - (j + 1) * slot_h + (slot_h - ref.shape[0]) // 2  # baris dihitung dari bawah
        x0 = W * len(paths) + (ref_w - ref.shape[1]) // 2
        paste(canvas, ref, x0, y0)
    img = bpy.data.images.new("sheet", sheet_w, H, alpha=True)
    img.pixels = canvas.ravel().tolist()
    out = os.path.join(OUT, "stage2_sheet.png")
    img.filepath_raw = out
    img.file_format = "PNG"
    img.save()
    print(f"[presenter3d] lembar: {out} ({'alpha OK' if all_ok else 'alpha GAGAL'})")
    return all_ok


def main():
    t = time.time()
    objs = build_model.build()
    print(f"[presenter3d] objek: {', '.join(sorted(objs))}")
    pivot = setup_scene()
    ok = make_sheet(render_views(pivot))
    print(f"[presenter3d] total {time.time() - t:.1f} dtk")
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
