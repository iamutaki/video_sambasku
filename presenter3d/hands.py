"""Tangan presenter 3D (tahap 4): mitten + jempol + telunjuk, dengan shape key.

Basis = kepalan longgar. Shape key: Hand_Point (telunjuk lurus, jempol terselip), Hand_Open (telapak
terbuka, jempol mengembang). Geometri dibuat di frame lokal pergelangan pada A-pose:
a = arah lengan (ke ujung jari), b = sisi jempol (depan, -Y), n = normal telapak (menghadap badan).
"""
import bmesh
from mathutils import Matrix, Vector

from build_model import ARM_LEN, _new_faces, _set_mat, add_shape_keys, arm_dir, shoulder, to_object, tube

HAND_LEN = 0.17  # panjang tulang tangan (pergelangan ke ujung jari)
NEUTRAL = dict(idx=0.0, open=0.0, tuck=0.0)
KEYS = {
    "Hand_Point": dict(idx=1.0, tuck=1.0),
    "Hand_Open": dict(open=1.0),
}


def hand_frame(s):
    a = arm_dir(s)
    n = Vector((-s * abs(a.z), 0, -abs(a.x))).normalized()  # tegak lurus a, menghadap badan
    b = Vector((0, -1, 0))
    w = shoulder(s) + a * ARM_LEN
    return w, a, b, n


def _lerp(p, q, t):
    return p + (q - p) * t


def _ell(bm, frame, uvw, radii, mat=0, seg=(20, 10)):
    w, a, b, n = frame
    u, v, ww = uvw
    ra, rb, rn = radii
    c = w + a * u + b * v + n * ww
    cols = [b * rb, n * rn, a * ra]
    if Matrix(cols).transposed().determinant() < 0:  # jaga normal tetap menghadap keluar (outline)
        cols[0] = -cols[0]
    m = Matrix.Translation(c) @ Matrix(cols).transposed().to_4x4()
    _set_mat(_new_faces(bm, lambda: bmesh.ops.create_uvsphere(
        bm, u_segments=seg[0], v_segments=seg[1], radius=1.0, matrix=m)), mat)


def _pt(frame, uvw):
    w, a, b, n = frame
    return w + a * uvw[0] + b * uvw[1] + n * uvw[2]


def _hand_bmesh(s, params):
    p = dict(NEUTRAL, **params)
    f = hand_frame(s)
    o = p["open"]
    bm = bmesh.new()
    _ell(bm, f, (0.07, 0.0, 0.0), (0.072, 0.066, 0.042))  # telapak
    # blok jari (mitten): menggulung ke telapak saat mengepal, memanjang saat terbuka
    _ell(bm, f, (_lerp(0.13, 0.17, o), -0.008, _lerp(0.022, 0.0, o)),
         (_lerp(0.05, 0.065, o), 0.058, _lerp(0.034, 0.026, o)))
    # telunjuk: tergulung (terbenam di blok jari) atau lurus
    curled = Vector((0.16, 0.036, 0.03))
    straight = Vector((0.29, 0.036, -0.005))
    tip = _lerp(curled, straight, max(p["idx"], o * 0.6))
    base = Vector((0.12, 0.036, 0.0))
    tube(bm, [_pt(f, base), _pt(f, _lerp(base, tip, 0.5)), _pt(f, tip)], 0.022, radii=[1, 1, 0.9])
    # jempol
    t_rest = Vector((0.12, 0.08, 0.03))
    t_open = Vector((0.1, 0.14, -0.01))
    t_tuck = Vector((0.13, 0.03, 0.045))
    t_tip = t_rest + (t_open - t_rest) * o + (t_tuck - t_rest) * p["tuck"]
    t_base = Vector((0.04, 0.05, -0.005))
    tube(bm, [_pt(f, t_base), _pt(f, _lerp(t_base, t_tip, 0.5)), _pt(f, t_tip)], 0.024, radii=[1.1, 1, 0.85])
    return bm


def build_hands(m):
    out = []
    for s, side in ((-1, "R"), (1, "L")):
        obj = to_object(f"P_Hand_{side}", _hand_bmesh(s, {}), [m["skin"]], subsurf=1)
        add_shape_keys(obj, lambda params, s=s: _hand_bmesh(s, params), KEYS)
        out.append(obj)
    return out
