"""Wajah beranimasi presenter 3D (tahap 3): satu objek `P_Face` dengan shape key.

Geometri wajah dibangun oleh satu fungsi parametrik (`_face_bmesh`) dengan topologi tetap;
tiap shape key = fungsi yang sama dengan parameter berbeda, jadi jumlah/urutan verteks identik.

Shape key (nilai 0..1, bisa dicampur):
- Blink, Eyes_Happy (mata ^^), Eyes_Wide
- Brow_Up, Brow_Frown
- Mouth_Small, Mouth_Mid, Mouth_Wide (tingkat lip-flap, sama dengan pipeline 2D), Mouth_O (kaget)
Basis = mata terbuka + senyum tertutup.
"""
import bmesh
import bpy
from mathutils import Vector

import palette as P
from build_model import HEAD_C, add_shape_keys, on_face, sphere, to_object, tube
from materials import flat, toon

EYE_Z = HEAD_C.z - 0.07
EYE_X = 0.16
MOUTH_Z = HEAD_C.z - 0.29
BURY = -0.05  # lift negatif: bagian tersembunyi masuk ke dalam kepala

NEUTRAL = dict(eye_open=1.0, eye_happy=0.0, eye_wide=0.0, brow_up=0.0, brow_frown=0.0,
               mouth_w=0.0, mouth_h=0.0, line_w=0.085, line_curve=0.03, teeth=0.0)

# bentuk mulut: lebar & tinggi rongga, lebar & lengkung garis bibir atas, gigi
MOUTHS = {
    "Mouth_Small": dict(mouth_w=0.065, mouth_h=0.04, line_w=0.075, line_curve=0.016),
    "Mouth_Mid": dict(mouth_w=0.08, mouth_h=0.068, line_w=0.085, line_curve=0.012),
    "Mouth_Wide": dict(mouth_w=0.1, mouth_h=0.1, line_w=0.1, line_curve=0.01, teeth=1.0),
    "Mouth_O": dict(mouth_w=0.05, mouth_h=0.075, line_w=0.05, line_curve=-0.014),
}
KEYS = {
    "Blink": dict(eye_open=0.0),
    "Eyes_Happy": dict(eye_open=0.0, eye_happy=1.0),
    "Eyes_Wide": dict(eye_wide=1.0),
    "Brow_Up": dict(brow_up=1.0),
    "Brow_Frown": dict(brow_frown=1.0),
    **MOUTHS,
}

# indeks material
M_IRIS, M_HI, M_BROW, M_LIP, M_IN, M_TONGUE, M_TEETH, M_GOATEE, M_NOSE = range(9)


def _lerp(a, b, t):
    return a + (b - a) * t


def _eye(bm, s, p):
    c = on_face(s * EYE_X, EYE_Z)
    k = 1.0 + 0.12 * p["eye_wide"]
    o = p["eye_open"]
    # iris: saat tertutup dipipihkan ke garis tengah dan dibenamkan ke kepala
    iris_c = on_face(s * EYE_X, EYE_Z - 0.01 * (1 - o), _lerp(BURY, 0.0, o))
    sphere(bm, iris_c, (0.058 * k, 0.03, max(0.004, 0.072 * k * o)), mat=M_IRIS, seg=(20, 10))
    hi = iris_c + Vector((s * 0.016, -0.026, 0.026 * k * o))
    sphere(bm, hi, (0.018, 0.012, max(0.002, 0.018 * o)), mat=M_HI, seg=(12, 6))
    # garis kelopak atas: terbuka = lengkung di atas iris; tertutup = lengkung turun (tidur);
    # happy = lengkung naik (^)
    xs = (-0.068, -0.02, 0.035, 0.082)
    open_z = (0.025, 0.06, 0.06, 0.035)
    closed_z = (0.0, -0.016, -0.016, 0.002)
    happy_z = (-0.012, 0.028, 0.028, -0.008)
    shut_z = [_lerp(cz, hz, p["eye_happy"]) for cz, hz in zip(closed_z, happy_z)]
    lash = []
    for dx, oz, sz in zip(xs, open_z, shut_z):
        dz = _lerp(sz, oz, o) + 0.015 * p["eye_wide"]
        lash.append(on_face(s * (EYE_X + dx), EYE_Z + dz, 0.028))
    tube(bm, lash, 0.017, radii=[0.6, 1.0, 1.0, 0.75], mat=M_BROW)


def _brow(bm, s, p):
    bz = EYE_Z + 0.135 + 0.045 * p["brow_up"]
    pts = []
    for x, base in ((0.07, 0.0), (0.15, 0.0), (0.24, -0.012)):
        inner = (0.24 - x) / 0.17  # 1 di ujung dalam .. 0 di ujung luar
        dz = base - 0.035 * p["brow_frown"] * inner + 0.01 * p["brow_frown"] * (1 - inner)
        pts.append(on_face(s * x, bz + dz, 0.004))
    tube(bm, pts, 0.022, radii=[0.9, 1.0, 0.8], mat=M_BROW)


def _mouth(bm, p):
    w, h = p["mouth_w"], p["mouth_h"]
    shown = 1.0 if h > 0 else 0.0
    top = MOUTH_Z + 0.004
    cz = top - h * 0.5
    lift = _lerp(BURY, 0.008, shown)
    # rongga, lidah, gigi atas: semuanya ada di setiap bentuk (topologi tetap), dibenamkan bila tak tampak
    sphere(bm, on_face(0, cz, lift), (max(w, 0.01), 0.03, max(h * 0.5, 0.004)), mat=M_IN, seg=(24, 12))
    sphere(bm, on_face(0, cz - h * 0.22, _lerp(BURY, 0.014, shown)),
           (max(w * 0.6, 0.006), 0.02, max(h * 0.24, 0.003)), mat=M_TONGUE, seg=(16, 8))
    t = p["teeth"]
    sphere(bm, on_face(0, top - 0.012, _lerp(BURY, 0.016, t)),
           (max(w * 0.75, 0.006), 0.015, 0.012 if t else 0.003), mat=M_TEETH, seg=(16, 8))
    # garis bibir atas
    lw, lc = p["line_w"], p["line_curve"]
    pts = [on_face(x, top + lc * (x / lw) ** 2 - (0.002 if h else 0.0), 0.006)
           for x in (-lw, -lw * 0.5, 0.0, lw * 0.5, lw)]
    tube(bm, pts, 0.011, radii=[0.6, 1, 1, 1, 0.6], mat=M_LIP)
    # goatee ikut turun saat rahang terbuka
    drop = h * 0.55
    sphere(bm, on_face(0, HEAD_C.z - 0.405 - drop, -0.01), (0.075, 0.022, 0.045), mat=M_GOATEE, seg=(20, 10))
    sphere(bm, on_face(0, HEAD_C.z - 0.36 - drop, -0.008), (0.022, 0.012, 0.035), mat=M_GOATEE, seg=(12, 6))


def _nose(bm):
    """Hidung: goresan pendek warna bayangan kulit (seperti sprite), tidak ikut berubah."""
    nz = HEAD_C.z - 0.18
    pts = [on_face(x, nz + dz, 0.004) for x, dz in ((-0.012, 0.0), (0.0, -0.01), (0.018, -0.004))]
    tube(bm, pts, 0.009, radii=[0.7, 1, 0.7], mat=M_NOSE)


def _face_bmesh(params):
    p = dict(NEUTRAL, **params)
    bm = bmesh.new()
    _nose(bm)
    for s in (-1, 1):
        _eye(bm, s, p)
        _brow(bm, s, p)
    _mouth(bm, p)
    return bm


def materials():
    return [flat("M_Iris", P.IRIS), flat("M_Eye_Hi", P.EYE_HI), flat("M_Brow", P.BROW),
            flat("M_Lip", P.MOUTH), flat("M_Mouth_In", P.MOUTH_IN), flat("M_Tongue", P.TONGUE),
            flat("M_Teeth", P.TEETH), toon("M_Goatee", P.GOATEE, P.HAIR_SH), flat("M_Nose", P.SKIN_SH)]


def build_face():
    obj = to_object("P_Face", _face_bmesh({}), materials(), subsurf=0, outline=0)
    add_shape_keys(obj, _face_bmesh, KEYS)
    return obj


def set_expression(obj, **values):
    """Atur nilai shape key (nama key -> 0..1); key yang tak disebut di-nol-kan."""
    for kb in obj.data.shape_keys.key_blocks[1:]:
        kb.value = values.get(kb.name, 0.0)


MOUTH_LEVELS = ((0.12, None), (0.35, "Mouth_Small"), (0.7, "Mouth_Mid"), (9.0, "Mouth_Wide"))
LIP_KEYS = ("Mouth_Small", "Mouth_Mid", "Mouth_Wide", "Mouth_O")


def lip_flap(obj, mouth, blink=0.0):
    """Lip-flap + kedip di atas ekspresi pose. `mouth` = nilai char4.mouth_at (0, 0.32, 0.6, 0.9):
    di bawah 0,12 mulut pose dibiarkan, di atasnya bentuk mulut diganti tingkat yang sesuai."""
    kbs = obj.data.shape_keys.key_blocks
    for th, name in MOUTH_LEVELS:
        if mouth < th:
            if name:
                for k in LIP_KEYS:
                    kbs[k].value = 1.0 if k == name else 0.0
            break
    kbs["Blink"].value = max(kbs["Blink"].value, blink)
