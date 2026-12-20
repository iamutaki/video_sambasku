"""Klip uji tahap 4: pose berganti dengan transisi halus, gesture lengan + angguk dari amplop suara,
lip-flap 4 tingkat, kedip. Amplop dan aksen di sini sintetis (rumus char4.py); tahap 5 memakai narasi asli.

Jalankan dari root content_video:  blender -b --python presenter3d/anim_pose_test.py
Hasil: presenter3d/out/stage4_anim.mp4
"""
import math
import os
import shutil
import subprocess
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_model  # noqa: E402
from preview import OUT, setup_scene  # noqa: E402
from rig import apply_pose, gesture  # noqa: E402

FPS = 15
W, H = 640, 720
SECONDS = 8
CUES = ((0.0, "point"), (2.0, "open"), (4.0, "think"), (6.0, "arms"))
BLEND = 0.3  # detik transisi antar pose
MOUTH_LEVELS = ((0.10, None), (0.26, "Mouth_Small"), (0.48, "Mouth_Mid"), (9, "Mouth_Wide"))
BLINKS = (1.3, 4.6, 6.9)


def envelope(g):
    """Amplop suara sintetis: suku kata ~4 Hz, jeda tiap ~2,7 dtk."""
    if (g / 2.7) % 1 > 0.82:
        return 0.0
    return max(0.0, math.sin(2 * math.pi * 4 * g)) ** 0.7 * (0.6 + 0.4 * math.sin(2 * math.pi * 0.37 * g))


ACCENTS = [(t * 0.7 + 0.2, 0.8) for t in range(12)]


def accent(g, f=2.0, z=6.5):
    a = 0.0
    for t, st in ACCENTS:
        if 0 <= g - t < 0.9:
            a += st * math.exp(-z * (g - t)) * math.sin(min(math.pi, 2 * math.pi * f * (g - t)))
    return a


def blink(g):
    v = 0.0
    for t in BLINKS + tuple(c[0] for c in CUES[1:]):
        u = g - t
        if 0 <= u < 0.05:
            v = max(v, u / 0.05)
        elif 0.05 <= u < 0.08:
            v = 1.0
        elif 0.08 <= u < 0.17:
            v = max(v, 1 - (u - 0.08) / 0.09)
    return v


def keyframe(objs, frame):
    for pb in objs["P_Rig"].pose.bones:
        pb.keyframe_insert("rotation_quaternion", frame=frame)
        pb.keyframe_insert("location", frame=frame)
    for name in ("P_Face", "P_Hand_L", "P_Hand_R"):
        for kb in objs[name].data.shape_keys.key_blocks[1:]:
            kb.keyframe_insert("value", frame=frame)


def main():
    objs = build_model.build()
    setup_scene(W, H, ortho_scale=2.4, target_z=1.35)
    sc = bpy.context.scene
    sc.render.fps = FPS
    frames = SECONDS * FPS
    sc.frame_start, sc.frame_end = 1, frames
    keys = objs["P_Face"].data.shape_keys.key_blocks
    for f in range(1, frames + 1):
        g = (f - 1) / FPS
        i = max(j for j, c in enumerate(CUES) if g >= c[0])
        t0, pose = CUES[i]
        prev = CUES[i - 1][1] if i > 0 else None
        u = g - t0
        t = 1.0 if prev is None else min(1.0, u / BLEND) ** 2 * (3 - 2 * min(1.0, u / BLEND))
        ev = envelope(g)
        apply_pose(objs, pose, gesture(pose, u, g, accent(g), ev), prev=prev, t=t)
        for th, name in MOUTH_LEVELS:  # lip-flap di atas ekspresi pose
            if ev < th:
                if name:
                    for m in ("Mouth_Small", "Mouth_Mid", "Mouth_Wide"):
                        keys[m].value = 1.0 if m == name else 0.0
                break
        keys["Blink"].value = max(keys["Blink"].value, blink(g))
        keyframe(objs, f)
    frames_dir = os.path.join(OUT, "stage4_anim")
    shutil.rmtree(frames_dir, ignore_errors=True)
    sc.render.filepath = os.path.join(frames_dir, "")
    bpy.ops.render.render(animation=True)
    out = os.path.join(OUT, "stage4_anim.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error",
                    "-f", "lavfi", "-i", f"color=0x0f1f4f:s={W}x{H}:r={FPS}",
                    "-framerate", str(FPS), "-i", os.path.join(frames_dir, "%04d.png"),
                    "-filter_complex", "[0][1]overlay=shortest=1,format=yuv420p",
                    "-r", "30", out], check=True)
    print(f"[presenter3d] klip: {out}")


if __name__ == "__main__":
    main()
