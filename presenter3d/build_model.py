"""Model dasar presenter 3D SambasKu (tahap 2), dibangun ulang penuh dari script.

Skala: 1 unit = 1 tinggi kepala, kaki di z=0, wajah menghadap -Y, total sekitar 2,5 kepala (chibi).
Tahap berikut (wajah, rig) mengimpor modul ini lalu memanggil `build()`.
"""
import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector

import palette as P
from materials import add_outline, flat, toon

HEAD_C = Vector((0.0, 0.0, 1.86))  # pusat kepala
HEAD_R = Vector((0.47, 0.44, 0.5))  # semi-sumbu kepala (x, y, z)
SHOULDER = Vector((0.35, 0.0, 1.30))
ARM_ANGLE = math.radians(28)  # A-pose: sudut lengan dari garis vertikal
ARM_LEN = 0.62
HAIR_STRANDS_PER_SIDE = 14
SEED = 7


# ---------- helper geometri ----------

def _new_faces(bm, fn):
    before = set(bm.faces)
    fn()
    return [f for f in bm.faces if f not in before]


def _set_mat(faces, idx):
    for f in faces:
        f.material_index = idx
        f.smooth = True


def sphere(bm, loc, scale, mat=0, seg=(32, 16)):
    m = Matrix.LocRotScale(Vector(loc), None, Vector(scale))
    _set_mat(_new_faces(bm, lambda: bmesh.ops.create_uvsphere(
        bm, u_segments=seg[0], v_segments=seg[1], radius=1.0, matrix=m)), mat)


def cube(bm, loc, scale, mat=0):
    m = Matrix.LocRotScale(Vector(loc), None, Vector(scale) * 2.0)
    _set_mat(_new_faces(bm, lambda: bmesh.ops.create_cube(bm, size=1.0, matrix=m)), mat)


def cylinder(bm, a, b, r1, r2=None, mat=0, seg=24):
    """Silinder/kerucut dari titik a ke titik b."""
    a, b = Vector(a), Vector(b)
    d = b - a
    rot = Vector((0, 0, 1)).rotation_difference(d.normalized())
    m = Matrix.LocRotScale((a + b) / 2, rot, None)
    _set_mat(_new_faces(bm, lambda: bmesh.ops.create_cone(
        bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r1,
        radius2=r1 if r2 is None else r2, depth=d.length, matrix=m)), mat)


def capsule(bm, a, b, r, mat=0):
    cylinder(bm, a, b, r, mat=mat)
    sphere(bm, a, (r, r, r), mat, seg=(24, 12))
    sphere(bm, b, (r, r, r), mat, seg=(24, 12))


def to_object(name, bm, mats, subsurf=1, bevel=None, outline=0.012):
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    for m in mats:
        mesh.materials.append(m)
    if bevel:
        mod = obj.modifiers.new("Bevel", "BEVEL")
        mod.width, mod.segments = bevel, 3
        mod.limit_method = "ANGLE"
    if subsurf:
        mod = obj.modifiers.new("Subsurf", "SUBSURF")
        mod.levels = mod.render_levels = subsurf
    if outline:
        add_outline(obj, outline)
    return obj


# ---------- bagian tubuh ----------

def build_head(m):
    bm = bmesh.new()
    sphere(bm, HEAD_C, HEAD_R, seg=(40, 24))
    for v in bm.verts:  # dagu sedikit meruncing: bagian bawah dipersempit
        t = max(0.0, (HEAD_C.z - v.co.z) / HEAD_R.z)
        v.co.x = HEAD_C.x + (v.co.x - HEAD_C.x) * (1 - 0.28 * t * t)
        v.co.y = HEAD_C.y + (v.co.y - HEAD_C.y) * (1 - 0.12 * t * t)
    # telinga kecil (sebagian besar tertutup rambut)
    for s in (-1, 1):
        sphere(bm, (s * 0.46, 0.02, HEAD_C.z - 0.04), (0.06, 0.04, 0.09), seg=(16, 8))
    cylinder(bm, (0, 0.02, 1.30), (0, 0.02, 1.50), 0.11)  # leher
    return to_object("P_Head", bm, [m["skin"]])


def head_front_y(z):
    """Koordinat y permukaan depan kepala (sudah termasuk dagu meruncing) pada ketinggian z."""
    t = max(-1.0, min(1.0, (z - HEAD_C.z) / HEAD_R.z))
    taper = 1 - 0.12 * t * t if t < 0 else 1.0
    return HEAD_C.y - HEAD_R.y * math.sqrt(1 - t * t) * taper


def build_face_temp(m):
    """Mata titik sementara, hanya untuk menilai proporsi (diganti tahap 3)."""
    bm = bmesh.new()
    for s in (-1, 1):
        z = HEAD_C.z - 0.08
        sphere(bm, (s * 0.17, head_front_y(z) + 0.035, z), (0.055, 0.03, 0.075), seg=(16, 8))
    return to_object("P_Eyes_Temp", bm, [m["eye"]], subsurf=0, outline=0)


def build_goatee(m):
    bm = bmesh.new()
    z = HEAD_C.z - 0.43
    sphere(bm, (0, head_front_y(z) + 0.012, z), (0.065, 0.025, 0.035), seg=(16, 8))
    return to_object("P_Goatee", bm, [m["goatee"]], subsurf=1, outline=0)


def _head_point(phi, elev, grow):
    """Titik di permukaan kepala (elips) diperbesar `grow`. phi=0 depan (-Y), positif ke +X."""
    ce = math.cos(elev)
    return Vector((
        HEAD_C.x + (HEAD_R.x + grow) * ce * math.sin(phi),
        HEAD_C.y - (HEAD_R.y + grow) * ce * math.cos(phi),
        HEAD_C.z + (HEAD_R.z + grow) * math.sin(elev),
    ))


def build_hair_cap(m):
    bm = bmesh.new()
    sphere(bm, HEAD_C, HEAD_R + Vector((0.035, 0.035, 0.035)), seg=(64, 32))
    # buka area wajah berbentuk lengkung: tinggi di tengah (dahi), turun ke pipi
    kill = []
    for v in bm.verts:
        rel = v.co - HEAD_C
        front = -rel.y / (HEAD_R.y + 0.035)
        u = rel.x / (HEAD_R.x + 0.035)
        w = rel.z / (HEAD_R.z + 0.035)
        if (front > 0.2 and w < 0.40 - 0.62 * u * u) or w < -0.7:
            kill.append(v)
    bmesh.ops.delete(bm, geom=kill, context="VERTS")
    # haluskan tepi garis rambut (hapus verteks bikin tangga), lalu proyeksikan balik ke elips cap
    rim = [v for v in bm.verts if v.is_boundary]
    cap_r = HEAD_R + Vector((0.035, 0.035, 0.035))
    for _ in range(12):
        bmesh.ops.smooth_vert(bm, verts=rim, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
        for v in rim:
            rel = v.co - HEAD_C
            k = math.sqrt((rel.x / cap_r.x) ** 2 + (rel.y / cap_r.y) ** 2 + (rel.z / cap_r.z) ** 2)
            v.co = HEAD_C + rel / k
    for v in bm.verts:  # belah tengah: alur dangkal di garis x=0 bagian atas-depan
        rel = v.co - HEAD_C
        if abs(rel.x) < 0.05 and rel.z > 0.1 and rel.y < 0.1:
            v.co -= rel.normalized() * 0.025 * (1 - abs(rel.x) / 0.05)
    obj = to_object("P_Hair_Cap", bm, [m["hair"]], subsurf=1, outline=0)
    sol = obj.modifiers.new("Thick", "SOLIDIFY")
    sol.thickness, sol.offset = 0.03, 1.0
    obj.modifiers.move(len(obj.modifiers) - 1, 0)
    add_outline(obj, 0.012)
    return obj


def _strand_points(phi, rng):
    """Satu helai: dari ubun-ubun, menyusuri kepala, jatuh di depan/samping/belakang bahu."""
    s = 1 if phi >= 0 else -1
    a = abs(phi)
    pts = [
        _head_point(s * min(a, math.radians(40)) * 0.3, math.radians(78), 0.04),
        _head_point(phi, math.radians(40), 0.03),
        _head_point(phi, math.radians(0), 0.045),
        _head_point(phi, math.radians(-30), 0.06),
    ]
    # titik jatuh di bawah dagu: depan bahu (helai pembingkai wajah) atau samping/belakang
    front = a < math.radians(95)
    drops = ((1.25, 1.0), (1.08, 0.97), (0.96, 0.94)) if front else ((1.25, 1.0), (1.05, 0.97), (0.90, 0.93))
    for z, k in drops:
        if front:
            u = (math.degrees(a) - 50) / 45  # 0 di dekat wajah .. 1 di samping
            x = s * (0.30 + 0.20 * u) * k
            y = -0.34 + 0.34 * u * u
        else:
            x = 0.52 * math.sin(phi) * k
            y = max(0.30, -0.42 * math.cos(phi)) * k
        pts.append(Vector((x, y, z)))
    # gelombang: geser tegak lurus arah jatuh, fase acak per helai
    perp = Vector((math.cos(phi), math.sin(phi), 0))
    ph = rng.uniform(0, math.tau)
    for i in range(3, len(pts)):
        pts[i] += perp * 0.035 * math.sin(ph + i * 1.7)
    pts[-1].z += rng.uniform(-0.06, 0.06)
    return pts


def build_hair_strands(m):
    rng = random.Random(SEED)
    radii = [0.9, 1.2, 1.3, 1.3, 1.15, 0.9, 0.3]
    objs = []
    angles = []
    for i in range(HAIR_STRANDS_PER_SIDE):
        a = 52 + (180 - 52) * i / (HAIR_STRANDS_PER_SIDE - 1) + rng.uniform(-3, 3)
        angles += [math.radians(a), -math.radians(a + rng.uniform(-2, 2))]
    for i, phi in enumerate(angles):
        cu = bpy.data.curves.new(f"strand{i}", "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth = 0.05
        cu.bevel_resolution = 2
        cu.resolution_u = 8
        cu.use_fill_caps = True
        sp = cu.splines.new("BEZIER")
        pts = _strand_points(phi, rng)
        sp.bezier_points.add(len(pts) - 1)
        for bp, co, r in zip(sp.bezier_points, pts, radii):
            bp.co = co
            bp.handle_left_type = bp.handle_right_type = "AUTO"
            bp.radius = r
        ob = bpy.data.objects.new(f"strand{i}", cu)
        bpy.context.scene.collection.objects.link(ob)
        caramel = rng.random() < 0.3
        objs.append((ob, 1 if caramel else 0))
    # gabung semua helai jadi satu mesh dengan 2 slot material
    deps = bpy.context.evaluated_depsgraph_get()
    bm = bmesh.new()
    for ob, mi in objs:
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(deps))
        faces = _new_faces(bm, lambda: bm.from_mesh(me))
        _set_mat(faces, mi)
        bpy.data.meshes.remove(me)
    for ob, _ in objs:
        cu = ob.data
        bpy.data.objects.remove(ob)
        bpy.data.curves.remove(cu)
    return to_object("P_Hair_Strands", bm, [m["hair"], m["caramel"]], subsurf=0)


def build_torso(m):
    bm = bmesh.new()
    # badan: silinder pipih membulat, bahu sedikit lebih lebar dari pinggang
    cylinder(bm, (0, 0, 0.58), (0, 0, 1.38), 0.30, 0.34, seg=32)
    for v in bm.verts:
        v.co.y = 0.02 + v.co.y * 0.72
    for s in (-1, 1):  # lengan kaos pendek mengikuti arah lengan
        d = Vector((s * math.sin(ARM_ANGLE), 0, -math.cos(ARM_ANGLE)))
        a = Vector((s * (SHOULDER.x - 0.04), 0, SHOULDER.z))
        cylinder(bm, a, a + d * 0.28, 0.13, 0.125)
    return to_object("P_Torso_Tee", bm, [m["tee"]], subsurf=2, bevel=0.08)


def build_arms(m):
    out = []
    for s, side in ((-1, "R"), (1, "L")):  # L = sisi +X (kiri karakter dilihat dari depan = kanan layar)
        d = Vector((s * math.sin(ARM_ANGLE), 0, -math.cos(ARM_ANGLE)))
        a = Vector((s * SHOULDER.x, 0, SHOULDER.z))
        bm = bmesh.new()
        capsule(bm, a, a + d * ARM_LEN, 0.085)
        out.append(to_object(f"P_Arm_{side}", bm, [m["skin"]], subsurf=1))
        bm = bmesh.new()
        h = a + d * (ARM_LEN + 0.07)
        sphere(bm, h, (0.10, 0.08, 0.115), seg=(24, 12))
        out.append(to_object(f"P_Hand_{side}", bm, [m["skin"]], subsurf=1))
    return out


def build_legs(m):
    bm = bmesh.new()
    for s in (-1, 1):
        cylinder(bm, (s * 0.17, 0.02, 0.62), (s * 0.18, 0.0, 0.12), 0.15, 0.14)
    return to_object("P_Legs", bm, [m["pants"]], subsurf=1, bevel=0.05)


def build_shoes(m):
    out = []
    for s, side in ((-1, "R"), (1, "L")):
        bm = bmesh.new()
        cube(bm, (s * 0.18, -0.06, 0.10), (0.14, 0.22, 0.075))
        cube(bm, (s * 0.18, -0.06, 0.025), (0.15, 0.235, 0.025), mat=1)
        out.append(to_object(f"P_Shoe_{side}", bm, [m["shoe"], m["sole"]], subsurf=1, bevel=0.05))
    return out


def materials():
    return {
        "skin": toon("M_Skin", P.SKIN, P.SKIN_SH),
        "hair": toon("M_Hair", P.HAIR, P.HAIR_SH),
        "caramel": toon("M_Caramel", P.CARAMEL, P.CARAMEL_SH),
        "tee": toon("M_Tee", P.TEE, P.TEE_SH),
        "pants": toon("M_Pants", P.PANTS, P.PANTS_SH),
        "shoe": toon("M_Shoe", P.SHOE, P.SHOE_SH),
        "sole": flat("M_Sole", P.SOLE),
        "eye": flat("M_Eye_Temp", P.EYE),
        "goatee": toon("M_Goatee", P.GOATEE, P.HAIR_SH),
    }


def build():
    """Kosongkan scene lalu bangun seluruh presenter. Mengembalikan dict nama -> objek."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    m = materials()
    objs = [build_head(m), build_face_temp(m), build_goatee(m), build_hair_cap(m),
            build_hair_strands(m), build_torso(m), *build_arms(m), build_legs(m), *build_shoes(m)]
    return {o.name: o for o in objs}
