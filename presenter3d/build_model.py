"""Model presenter 3D SambasKu, dibangun ulang penuh dari script (badan, wajah, tangan, rig).

Acuan: presenter3d/ref/character_sheet.png (rambut panjang lurus-berombak menempel kepala, belah
tengah, kaos hitam, celana arang longgar, sneaker hitam sol krem, goatee).
Skala: 1 unit = 1 tinggi kepala, kaki di z=0, wajah menghadap -Y, total sekitar 2,7 kepala (chibi).
Tahap berikut (wajah animasi, rig) mengimpor modul ini lalu memanggil `build()`.
"""
import math
import random

import bmesh
import bpy
from mathutils import Matrix, Vector

import palette as P
from materials import add_outline, flat, toon

HEAD_C = Vector((0.0, 0.0, 1.92))  # pusat kepala
HEAD_R = Vector((0.42, 0.42, 0.5))  # semi-sumbu kepala (x, y, z)
CHIN_TAPER_X, CHIN_TAPER_Y = 0.30, 0.12  # penyempitan kepala bagian bawah (wajah lonjong)
SHOULDER = Vector((0.33, 0.0, 1.30))
ARM_ANGLE = math.radians(24)  # A-pose: sudut lengan dari garis vertikal
ARM_LEN = 0.64  # bahu sampai pergelangan
UPPER_LEN = 0.31  # bahu sampai siku (sisanya lengan bawah)
HAIR_STRANDS_PER_SIDE = 18
CARAMEL_RATIO = 0.22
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


def sphere(bm, loc, scale, mat=0, seg=(32, 16), rot=None):
    m = Matrix.LocRotScale(Vector(loc), rot, Vector(scale))
    _set_mat(_new_faces(bm, lambda: bmesh.ops.create_uvsphere(
        bm, u_segments=seg[0], v_segments=seg[1], radius=1.0, matrix=m)), mat)


def cube(bm, loc, scale, mat=0):
    """Kubus dengan semi-sumbu `scale`."""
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


def tube(bm, pts, depth, radii=None, mat=0, res=8):
    """Tabung bezier halus melewati `pts` (helai rambut, alis, garis mulut), ditambahkan ke bm."""
    cu = bpy.data.curves.new("tmp_tube", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = depth
    cu.bevel_resolution = 2
    cu.resolution_u = res
    cu.use_fill_caps = True
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(len(pts) - 1)
    for i, (bp, co) in enumerate(zip(sp.bezier_points, pts)):
        bp.co = co
        bp.handle_left_type = bp.handle_right_type = "AUTO"
        bp.radius = radii[i] if radii else 1.0
    ob = bpy.data.objects.new("tmp_tube", cu)
    bpy.context.scene.collection.objects.link(ob)
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    _set_mat(_new_faces(bm, lambda: bm.from_mesh(me)), mat)
    bpy.data.objects.remove(ob)
    bpy.data.curves.remove(cu)
    bpy.data.meshes.remove(me)


def arm_dir(s):
    """Arah lengan A-pose (bahu ke pergelangan) untuk sisi s (+1 = L di +X, -1 = R)."""
    return Vector((s * math.sin(ARM_ANGLE), 0, -math.cos(ARM_ANGLE)))


def shoulder(s):
    return Vector((s * SHOULDER.x, SHOULDER.y, SHOULDER.z))


def add_shape_keys(obj, bmesh_fn, keys):
    """Shape key dari fungsi pembangun bmesh parametrik: tiap key = bmesh_fn(params), topologi wajib sama."""
    n = len(obj.data.vertices)
    obj.shape_key_add(name="Basis", from_mix=False)
    for name, params in keys.items():
        bm = bmesh_fn(params)
        co = [v.co.copy() for v in bm.verts]
        bm.free()
        assert len(co) == n, f"topologi shape key {obj.name}/{name} beda: {len(co)} != {n}"
        kb = obj.shape_key_add(name=name, from_mix=False)
        for i, c in enumerate(co):
            kb.data[i].co = c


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


# ---------- kepala dan wajah ----------

def _taper(t):
    """Faktor penyempitan (x, y) pada ketinggian relatif t = (z - pusat) / Rz."""
    if t >= 0:
        return 1.0, 1.0
    return 1 - CHIN_TAPER_X * t * t, 1 - CHIN_TAPER_Y * t * t


def head_surface_y(x, z):
    """y permukaan depan kepala di titik (x, z), sudah termasuk dagu meruncing."""
    t = max(-1.0, min(1.0, (z - HEAD_C.z) / HEAD_R.z))
    tx, ty = _taper(t)
    u = x / (HEAD_R.x * tx)
    k = max(0.0, 1 - t * t - u * u)
    return HEAD_C.y - HEAD_R.y * ty * math.sqrt(k)


def on_face(x, z, lift=0.0):
    return Vector((x, head_surface_y(x, z) - lift, z))


def build_head(m):
    bm = bmesh.new()
    sphere(bm, HEAD_C, HEAD_R, seg=(40, 24))
    for v in bm.verts:
        tx, ty = _taper((v.co.z - HEAD_C.z) / HEAD_R.z)
        v.co.x = HEAD_C.x + (v.co.x - HEAD_C.x) * tx
        v.co.y = HEAD_C.y + (v.co.y - HEAD_C.y) * ty
    cylinder(bm, (0, 0.02, 1.32), (0, 0.02, 1.55), 0.11)  # leher
    return to_object("P_Head", bm, [m["skin"]])


# ---------- rambut ----------

def _head_point(phi, elev, grow):
    """Titik di permukaan kepala diperbesar `grow`. phi=0 depan (-Y), positif ke +X."""
    t = math.sin(elev)
    tx, ty = _taper(t)
    ce = math.cos(elev)
    return Vector((
        HEAD_C.x + (HEAD_R.x * tx + grow) * ce * math.sin(phi),
        HEAD_C.y - (HEAD_R.y * ty + grow) * ce * math.cos(phi),
        HEAD_C.z + (HEAD_R.z + grow) * t,
    ))


CAP_GROW = 0.025


def build_hair_cap(m):
    bm = bmesh.new()
    sphere(bm, HEAD_C, HEAD_R + Vector((CAP_GROW,) * 3), seg=(64, 32))
    # buka wajah: lengkung tinggi di belah tengah, turun tajam ke pelipis (rambut menutup pipi luar)
    kill = []
    for v in bm.verts:
        rel = v.co - HEAD_C
        front = -rel.y / (HEAD_R.y + CAP_GROW)
        u = rel.x / (HEAD_R.x + CAP_GROW)
        w = rel.z / (HEAD_R.z + CAP_GROW)
        if (front > 0.3 and w < 0.42 - 1.1 * abs(u) ** 1.5) or w < -0.6:
            kill.append(v)
    bmesh.ops.delete(bm, geom=kill, context="VERTS")
    # haluskan tepi garis rambut (hapus verteks bikin tangga), proyeksikan balik ke elips cap
    rim = [v for v in bm.verts if v.is_boundary]
    cap_r = HEAD_R + Vector((CAP_GROW,) * 3)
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
    sol.thickness, sol.offset = 0.025, 1.0
    obj.modifiers.move(len(obj.modifiers) - 1, 0)
    add_outline(obj, 0.012)
    return obj


def _strand_points(phi, rng):
    """Satu helai: dari belah tengah, menempel kepala, jatuh lurus lalu berombak sampai dada."""
    s = 1 if phi >= 0 else -1
    a = abs(phi)
    front = a < math.radians(100)
    pts = [
        _head_point(s * math.radians(4), math.radians(80), 0.03),
        _head_point(phi * 0.85, math.radians(45), 0.035),
        _head_point(phi, math.radians(5), 0.04),
        _head_point(phi, math.radians(-35), 0.05),
    ]
    if front:  # helai depan: jatuh di depan bahu sampai dada
        u = (math.degrees(a) - 55) / 45  # 0 di tepi wajah .. 1 di samping
        x0, y0 = 0.30 + 0.16 * u, -0.30 + 0.28 * u * u
        drops = ((1.30, 1.0), (1.12, 1.03), (0.98, 1.06), (0.88, 1.08))
    else:  # helai belakang: menutup punggung
        x0, y0 = 0.42 * math.sin(phi), max(0.28, -0.40 * math.cos(phi))
        drops = ((1.30, 1.0), (1.10, 1.03), (0.94, 1.06), (0.84, 1.08))
    for z, k in drops:
        pts.append(Vector((s * x0 * k if front else x0 * k, y0, z)))
    # ombak: geser tegak lurus arah jatuh, makin ke ujung makin kuat
    perp = Vector((math.cos(phi), math.sin(phi), 0))
    ph = rng.uniform(0, math.tau)
    for i in range(4, len(pts)):
        pts[i] += perp * 0.03 * (i - 3) * 0.6 * math.sin(ph + i * 1.9)
    pts[-1].z += rng.uniform(-0.07, 0.05)
    return pts


def build_hair_strands(m):
    rng = random.Random(SEED)
    radii = [0.7, 1.1, 1.25, 1.25, 1.2, 1.1, 0.9, 0.35]
    bm = bmesh.new()
    for i in range(HAIR_STRANDS_PER_SIDE):
        a = 55 + (180 - 55) * i / (HAIR_STRANDS_PER_SIDE - 1)
        for s in (1, -1):
            phi = s * math.radians(a + rng.uniform(-3, 3))
            mat = 1 if rng.random() < CARAMEL_RATIO else 0
            tube(bm, _strand_points(phi, rng), 0.045, radii=radii, mat=mat)
    return to_object("P_Hair_Strands", bm, [m["hair"], m["caramel"]], subsurf=0)


# ---------- badan ----------

def build_torso(m):
    bm = bmesh.new()
    # kaos longgar: silinder pipih membulat, bahu sedikit lebih lebar dari pinggang
    cylinder(bm, (0, 0, 0.66), (0, 0, 1.40), 0.29, 0.31, seg=32)
    for v in bm.verts:
        v.co.y = 0.02 + v.co.y * 0.75
    return to_object("P_Torso_Tee", bm, [m["tee"]], subsurf=2, bevel=0.08)


def build_sleeves(m):
    """Lengan kaos pendek, lebar, sampai pertengahan lengan atas (objek sendiri: ikut tulang lengan atas)."""
    out = []
    for s, side in ((-1, "R"), (1, "L")):
        bm = bmesh.new()
        a = shoulder(s) - Vector((s * 0.03, 0, 0))
        cylinder(bm, a, a + arm_dir(s) * 0.27, 0.12, 0.125)
        out.append(to_object(f"P_Sleeve_{side}", bm, [m["tee"]], subsurf=2, bevel=0.06))
    return out


def build_arms(m):
    """Lengan = tabung bersegmen (banyak ring) supaya bisa ditekuk di siku."""
    out = []
    for s, side in ((-1, "R"), (1, "L")):
        a, d = shoulder(s), arm_dir(s)
        pts = [a + d * (ARM_LEN * k / 6) for k in range(7)]
        bm = bmesh.new()
        tube(bm, pts, 0.072, radii=[1.0, 1.0, 0.98, 0.95, 0.92, 0.9, 0.88], res=6)
        out.append(to_object(f"P_Arm_{side}", bm, [m["skin"]], subsurf=1))
    return out


def build_legs(m):
    bm = bmesh.new()
    for s in (-1, 1):  # celana longgar, melebar sedikit dan menumpuk di mata kaki
        cylinder(bm, (s * 0.15, 0.02, 0.72), (s * 0.17, 0.0, 0.26), 0.145, 0.15)
        cylinder(bm, (s * 0.17, 0.0, 0.30), (s * 0.17, 0.0, 0.21), 0.165, 0.16)
    return to_object("P_Legs", bm, [m["pants"]], subsurf=1, bevel=0.04)


def build_shoes(m):
    out = []
    for s, side in ((-1, "R"), (1, "L")):
        x = s * 0.17
        bm = bmesh.new()
        cube(bm, (x, -0.04, 0.13), (0.12, 0.19, 0.09), mat=0)  # upper hitam
        cube(bm, (x, -0.06, 0.035), (0.135, 0.225, 0.035), mat=1)  # sol krem
        sphere(bm, (x, -0.21, 0.075), (0.115, 0.07, 0.06), mat=1, seg=(20, 10))  # toe cap krem
        for i in range(3):  # tali putih melintang
            cube(bm, (x, -0.06 - i * 0.05, 0.215 - i * 0.02), (0.07, 0.012, 0.01), mat=2)
        out.append(to_object(f"P_Shoe_{side}", bm, [m["shoe"], m["sole"], m["lace"]], subsurf=1, bevel=0.04))
    return out


def materials():
    return {
        "skin": toon("M_Skin", P.SKIN, P.SKIN_SH),
        "hair": toon("M_Hair", P.HAIR, P.HAIR_SH),
        "caramel": toon("M_Caramel", P.CARAMEL, P.CARAMEL_SH),
        "tee": toon("M_Tee", P.TEE, P.TEE_SH),
        "pants": toon("M_Pants", P.PANTS, P.PANTS_SH),
        "shoe": toon("M_Shoe", P.SHOE, P.SHOE_SH),
        "sole": toon("M_Sole", P.SOLE, P.SOLE_SH),
        "lace": flat("M_Lace", P.LACE),
    }


def build():
    """Kosongkan scene lalu bangun seluruh presenter. Mengembalikan dict nama -> objek."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    m = materials()
    # impor lambat: modul-modul ini memakai helper dari modul ini
    from face import build_face
    from hands import build_hands
    from rig import build_rig

    objs = [build_head(m), build_face(), build_hair_cap(m), build_hair_strands(m), build_torso(m),
            *build_sleeves(m), *build_arms(m), *build_hands(m), build_legs(m), *build_shoes(m)]
    objs = {o.name: o for o in objs}
    objs["P_Rig"] = build_rig(objs)
    return objs
