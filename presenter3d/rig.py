"""Rig + pose presenter 3D (tahap 4).

Armature `P_Rig`: root > hips > spine > neck > head, spine > upper_arm/forearm/hand (.L = +X, .R = -X).
Bobot kulit dihitung procedural (tanpa auto-weight yang rapuh di mode headless).
Pose ditentukan lewat target pergelangan + IK dua tulang analitis, lalu arah tangan dan putaran telapak.
`gesture()` = port gerak lengan/angguk dari pipeline 2D (char4.py) supaya tahap 5 tinggal mengisi
aksen + amplop suara narasi yang sama.
"""
import math

import bpy
from mathutils import Matrix, Quaternion, Vector

from build_model import ARM_LEN, UPPER_LEN, arm_dir, shoulder
from hands import HAND_LEN

NECK_BASE, HEAD_BASE = 1.30, 1.45
SIDES = ((1, "L"), (-1, "R"))


# ---------- bangun armature + bobot ----------

def _smooth(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def _bones():
    """(nama, head, tail, parent, connect)"""
    out = [
        ("root", (0, 0, 0), (0, 0, 0.3), None, False),
        ("hips", (0, 0, 0.62), (0, 0, 0.9), "root", False),
        ("spine", (0, 0, 0.9), (0, 0, NECK_BASE), "hips", True),
        ("neck", (0, 0, NECK_BASE), (0, 0, HEAD_BASE), "spine", True),
        ("head", (0, 0, HEAD_BASE), (0, 0, 2.3), "neck", True),
    ]
    for s, side in SIDES:
        sh, d = shoulder(s), arm_dir(s)
        el, wr = sh + d * UPPER_LEN, sh + d * ARM_LEN
        out += [
            (f"upper_arm.{side}", sh, el, "spine", False),
            (f"forearm.{side}", el, wr, f"upper_arm.{side}", True),
            (f"hand.{side}", wr, wr + d * HAND_LEN, f"forearm.{side}", True),
        ]
    return out


def _weights(name):
    """Fungsi bobot per objek: co -> {tulang: bobot}."""
    if name in ("P_Face", "P_Hair_Cap"):
        return lambda co: {"head": 1.0}
    if name == "P_Head":  # leher membaur ke tulang leher
        return lambda co: (lambda h: {"head": h, "neck": 1 - h})(_smooth((co.z - 1.40) / 0.12))
    if name == "P_Hair_Strands":  # akar ikut kepala, ujung di dada/punggung ikut badan
        return lambda co: (lambda h: {"head": h, "spine": 1 - h})(_smooth((co.z - 1.12) / 0.38))
    if name == "P_Torso_Tee":
        return lambda co: (lambda u: {"spine": u, "hips": 1 - u})(_smooth((co.z - 0.78) / 0.2))
    for s, side in SIDES:
        if name == f"P_Sleeve_{side}":
            return lambda co, side=side: {f"upper_arm.{side}": 1.0}
        if name == f"P_Hand_{side}":
            return lambda co, side=side: {f"hand.{side}": 1.0}
        if name == f"P_Arm_{side}":
            def arm(co, s=s, side=side):
                t = (co - shoulder(s)).dot(arm_dir(s))
                f = _smooth((t - UPPER_LEN + 0.05) / 0.10)
                return {f"upper_arm.{side}": 1 - f, f"forearm.{side}": f}
            return arm
    return lambda co: {"hips": 1.0}  # celana, sepatu


def build_rig(objs):
    data = bpy.data.armatures.new("P_Rig")
    rig = bpy.data.objects.new("P_Rig", data)
    bpy.context.scene.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    for name, head, tail, parent, connect in _bones():
        eb = data.edit_bones.new(name)
        eb.head, eb.tail = Vector(head), Vector(tail)
        if parent:
            eb.parent = data.edit_bones[parent]
            eb.use_connect = connect
    bpy.ops.object.mode_set(mode="OBJECT")
    for name, obj in objs.items():
        fn = _weights(name)
        groups = {}
        for v in obj.data.vertices:
            for bone, w in fn(v.co).items():
                if w <= 0:
                    continue
                if bone not in groups:
                    groups[bone] = obj.vertex_groups.new(name=bone)
                groups[bone].add([v.index], w, "REPLACE")
        mod = obj.modifiers.new("Armature", "ARMATURE")
        mod.object = rig
        obj.modifiers.move(len(obj.modifiers) - 1, 0)  # deformasi sebelum subsurf/outline
    return rig


# ---------- pose ----------

def _base(pb):
    """Matriks tulang bila rotasi lokalnya nol (mengikuti pose induk), ruang armature."""
    if pb.parent is None:
        return pb.bone.matrix_local.copy()
    return pb.parent.matrix @ pb.parent.bone.matrix_local.inverted() @ pb.bone.matrix_local


def aim(pb, direction, twist_deg=0.0):
    """Arahkan sumbu Y tulang ke `direction` (ruang dunia = armature di origin), plus putaran di sumbunya."""
    base = _base(pb)
    rot = base.to_3x3()
    y = rot @ Vector((0, 1, 0))
    d = Vector(direction).normalized()
    q = Quaternion(d, math.radians(twist_deg)) @ y.rotation_difference(d)
    pb.matrix = Matrix.Translation(base.translation) @ (q.to_matrix() @ rot).to_4x4()
    bpy.context.view_layer.update()


def rotate_world(pb, axis, deg):
    base = _base(pb)
    q = Quaternion(Vector(axis), math.radians(deg))
    pb.matrix = Matrix.Translation(base.translation) @ (q.to_matrix() @ base.to_3x3()).to_4x4()
    bpy.context.view_layer.update()


def solve_two_bone(s_pos, target, l1, l2, pole):
    """IK dua tulang: posisi siku dan pergelangan (target dijepit ke jangkauan lengan)."""
    d = target - s_pos
    dist = max(abs(l1 - l2) + 1e-3, min(d.length, l1 + l2 - 1e-3))
    dn = d.normalized()
    a = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist)
    h = math.sqrt(max(l1 * l1 - a * a, 0.0))
    pdir = (pole - s_pos) - dn * (pole - s_pos).dot(dn)
    pdir = pdir.normalized() if pdir.length > 1e-6 else Vector((0, 1, 0))
    return s_pos + dn * a + pdir * h, s_pos + dn * dist


def _idle_arm(s):
    """Lengan santai (`idle` = tidak ikut gesture)."""
    return dict(wrist=(s * 0.50, -0.05, 0.72), pole=(s * 0.6, 0.8, 1.0), hand=(s * 0.25, -0.05, -1), twist=0,
                idle=True)


IDLE_L, IDLE_R = _idle_arm(1), _idle_arm(-1)


# Pose: per lengan (L/R) target pergelangan, kutub siku, arah tangan, putaran telapak, shape key tangan;
# plus ekspresi wajah dan sudut kepala (angguk +, derajat).
POSES = {
    "idle": dict(L=IDLE_L, R=IDLE_R, face={}),
    "point": dict(  # tangan kanan karakter terangkat, telunjuk ke atas di samping wajah
        R=dict(wrist=(-0.42, -0.30, 1.38), pole=(-1.0, 0.2, 0.4), hand=(0.05, -0.15, 1), twist=0, key="Hand_Point"),
        L=IDLE_L, face={}),
    "open": dict(  # tangan kiri karakter terbuka ke samping, telapak ke atas
        L=dict(wrist=(0.62, -0.30, 1.05), pole=(0.6, 0.6, -1.0), hand=(0.9, -0.35, 0.2), twist=90, key="Hand_Open"),
        R=IDLE_R, face={"Mouth_Mid": 1.0}),
    "think": dict(  # tangan kanan di dagu (seperti sprite bust_think pipeline 2D)
        R=dict(wrist=(-0.07, -0.40, 1.40), pole=(-0.6, -0.2, -1.0), hand=(0.15, -0.2, 1), twist=0),
        L=IDLE_L, face={"Brow_Frown": 0.6}),
    "arms": dict(  # lipat tangan di depan perut
        R=dict(wrist=(0.10, -0.40, 0.98), pole=(-1.0, -0.3, -0.5), hand=(1, -0.1, 0.1), twist=0),
        L=dict(wrist=(-0.10, -0.33, 1.02), pole=(1.0, -0.3, -0.5), hand=(-1, -0.1, 0.1), twist=0),
        face={}),
    "nod": dict(L=IDLE_L, R=IDLE_R, face={}, nod=16),
}


def reset(rig):
    for pb in rig.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    bpy.context.view_layer.update()


def _lerp(a, b, t):
    return a + (b - a) * t


def _mix_arm(a, b, t):
    """Campur dua spesifikasi lengan (transisi pose)."""
    out = {k: tuple(_lerp(Vector(a[k]), Vector(b[k]), t)) for k in ("wrist", "pole", "hand")}
    out["twist"] = _lerp(a["twist"], b["twist"], t)
    out["keys"] = {}
    for src, w in ((a, 1 - t), (b, t)):
        if src.get("key"):
            out["keys"][src["key"]] = out["keys"].get(src["key"], 0.0) + w
    return out


def _mirror_arm(arm):
    out = dict(arm)
    for k in ("wrist", "pole", "hand"):
        x, y, z = arm[k]
        out[k] = (-x, y, z)
    out["twist"] = -arm["twist"]
    return out


def pose_spec(name, flip=False):
    """Spesifikasi pose; `flip` = dicerminkan kiri-kanan (flag flip cue pipeline 2D)."""
    spec = POSES[name]
    if not flip:
        return spec
    out = dict(spec)
    out["L"], out["R"] = _mirror_arm(spec["R"]), _mirror_arm(spec["L"])
    return out


def apply_pose(objs, name, gest=None, prev=None, t=1.0, flip=False, prev_flip=False):
    """Pasang pose `name` (+ offset gesture dari narasi, lihat `gesture()`) ke rig, tangan, dan wajah.
    `prev` + `t` (0..1) = transisi halus dari pose sebelumnya; `flip` = pose dicerminkan."""
    from face import set_expression

    rig = objs["P_Rig"]
    spec = pose_spec(name, flip)
    old = pose_spec(prev, prev_flip) if prev else spec
    g = {"nod": 0.0, "tilt": 0.0, "a1": 0.0, "a2": 0.0, "lift": 0.0, **(gest or {})}
    reset(rig)
    pb = rig.pose.bones
    head_nod = _lerp(old.get("nod", 0.0), spec.get("nod", 0.0), t) + g["nod"]
    rotate_world(pb["neck"], (1, 0, 0), head_nod * 0.35)
    rotate_world(pb["head"], (1, 0, 0), head_nod * 0.65)
    rotate_world(pb["head"], (0, 1, 0), g["tilt"])
    for s, side in SIDES:
        arm = _mix_arm(old[side], spec[side], t)
        wrist = Vector(arm["wrist"])
        # gesture: a1 = ayunan naik-turun pergelangan, a2 = ayunan ke luar + putaran telapak, lift = angkat;
        # hanya lengan yang sedang berpose (bukan lengan santai)
        active = not spec[side].get("idle")
        if active:
            wrist += Vector((s * g["a2"] * 0.003, 0, g["a1"] * 0.004 + g["lift"] * 0.004))
        elbow, wrist = solve_two_bone(shoulder(s), wrist, UPPER_LEN, ARM_LEN - UPPER_LEN, Vector(arm["pole"]))
        aim(pb[f"upper_arm.{side}"], elbow - shoulder(s))
        aim(pb[f"forearm.{side}"], wrist - elbow)
        aim(pb[f"hand.{side}"], arm["hand"], arm["twist"] + (g["a2"] * 1.5 if active else 0.0))
        hand = objs[f"P_Hand_{side}"]
        for kb in hand.data.shape_keys.key_blocks[1:]:
            kb.value = arm["keys"].get(kb.name, 0.0)
    face = {k: _lerp(old["face"].get(k, 0.0), spec["face"].get(k, 0.0), t)
            for k in set(old["face"]) | set(spec["face"])}
    set_expression(objs["P_Face"], **face)


# ---------- gesture dari narasi (port char4.gesture) ----------

def _spring(amp, u, f, z):
    return amp * math.exp(-z * u) * math.cos(2 * math.pi * f * u)


def gesture(name, u, g, ac, ev):
    """u = detik sejak pose dimulai, g = detik global, ac = aksen suku kata, ev = amplop suara (0..1).
    Rumus sama dengan char4.gesture; satuan nod di sini derajat (2D: piksel)."""
    T = 2 * math.pi

    def idle(f, ph=0.0):
        return math.sin(T * f * g + ph)

    out = {"nod": 1.6 * (3.2 * ac + 0.8 * ev), "tilt": 1.6 * ac * idle(0.31) + 0.9 * idle(0.17, 1.0)}
    if name == "point":
        out["a1"] = max(-5, min(14, 6 + _spring(-9, u, 2.0, 7) + 7 * ac + 1.2 * idle(0.45) + 1.5 * ev * idle(1.1)))
    elif name == "open":
        out["a1"] = max(-12, min(14, 2 + _spring(-14, u, 1.8, 6) + 9 * ac + 2.5 * ev * idle(0.9, 0.6)))
        out["a2"] = max(-10, min(18, 4 + _spring(-12, u, 2.6, 7) + 11 * ac * idle(0.7, 0.3) + 3 * ev * idle(1.3)))
    elif name == "think":
        out["a1"] = max(-5, min(9, _spring(8, u, 2.2, 7) + 3.5 * ac + 1.2 * idle(0.4)))
        out["nod"] *= 0.5
    else:
        out["lift"] = max(-3, min(12, _spring(8, u, 1.6, 6) + 5 * ac + 2 * ev + 1.5 * idle(0.28)))
    return out
