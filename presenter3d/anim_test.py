"""Klip uji tahap 3: bicara (lip-flap 4 tingkat), kedip, tertawa, kaget. 15 fps ("on twos").

Jalankan dari root content_video:  blender -b --python presenter3d/anim_test.py
Hasil: presenter3d/out/stage3_anim.mp4 (latar navy video).
"""
import os
import shutil
import subprocess
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import build_model  # noqa: E402
from preview import OUT, setup_scene  # noqa: E402

FPS = 15
SIZE = 540
FRAMES = 3 * FPS
# tingkat mulut per frame (0 tutup, 1 small, 2 mid, 3 wide), meniru amplop suara narasi
TALK = [0, 1, 2, 3, 2, 1, 0, 2, 3, 2, 0, 1, 2, 1, 0, 0, 2, 3, 3, 2, 1, 0]
MOUTH_KEYS = ("Mouth_Small", "Mouth_Mid", "Mouth_Wide")


def key(kb, value, frame):
    """Keyframe tiap frame render, jadi tidak ada interpolasi di antara frame."""
    kb.value = value
    kb.keyframe_insert("value", frame=frame)


def animate(face):
    kbs = face.data.shape_keys.key_blocks
    for f in range(1, FRAMES + 1):
        i = f - 1
        level = TALK[i] if i < len(TALK) else 0
        laugh = 26 <= i < 34
        shock = 36 <= i
        for n, name in enumerate(MOUTH_KEYS, start=1):
            key(kbs[name], 1.0 if (level == n and not laugh and not shock) or (laugh and name == "Mouth_Wide") else 0.0, f)
        key(kbs["Mouth_O"], 1.0 if shock else 0.0, f)
        key(kbs["Eyes_Happy"], 1.0 if laugh else 0.0, f)
        key(kbs["Eyes_Wide"], 1.0 if shock else 0.0, f)
        key(kbs["Brow_Up"], 1.0 if shock else (0.4 if laugh else 0.0), f)
        key(kbs["Blink"], {12: 0.5, 13: 1.0, 14: 0.4}.get(i, 0.0), f)


def main():
    objs = build_model.build()
    face = objs["P_Face"]
    setup_scene(SIZE, SIZE, ortho_scale=1.6, target_z=build_model.HEAD_C.z - 0.25)
    sc = bpy.context.scene
    sc.render.fps = FPS
    sc.frame_start, sc.frame_end = 1, FRAMES
    animate(face)
    frames_dir = os.path.join(OUT, "stage3_anim")
    shutil.rmtree(frames_dir, ignore_errors=True)
    sc.render.filepath = os.path.join(frames_dir, "")
    bpy.ops.render.render(animation=True)
    out = os.path.join(OUT, "stage3_anim.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error",
                    "-f", "lavfi", "-i", f"color=0x0f1f4f:s={SIZE}x{SIZE}:r={FPS}",
                    "-framerate", str(FPS), "-i", os.path.join(frames_dir, "%04d.png"),
                    "-filter_complex", "[0][1]overlay=shortest=1,format=yuv420p",
                    "-r", "30", out], check=True)
    print(f"[presenter3d] klip: {out}")


if __name__ == "__main__":
    main()
