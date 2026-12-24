"""Moods: quiet acting for the characters (since 2026-12-24). REACT / LREACT kinds next to the loud ones in char4.py:
  worried   cemas   inner brows up, wavy mouth, one sweat drop, small tremble
  proud     bangga  eyes closed, brows and chin up, wide smile, a glint
  sheepish  malu    head turned away and down, blush, crooked smile, sweat drop
  cheeky    usil    one brow up (it wiggles), the other eye half shut, smirk
  relieved  lega    a breath in, "fuuh" with a puff, shoulders drop, soft smile
The brows are the illustrator's own: cut from the sprite, moved and put back, so every character keeps their style. A
mood lasts MOODS[kind] s; a third item holds it for a whole line: REACT=[(12.4,'worried',3.0)]. The lips keep talking
under a mood, blinks go on, and it never moves the camera on its own.
BROWS = the two eyebrows of each sprite (x, y, w, h in sprite px, image left first; a fifth number = the box height at
the outer end, where an eyelash sits close under the brow; '<character>_head' = the smile
head used by closeup()). A new character needs its rows here, then look at `char4.py faceqa`."""
import math
import cv2
import numpy as np
from PIL import Image, ImageDraw
import char4 as C4

MOODS = {'worried': 2.2, 'proud': 2.0, 'sheepish': 2.2, 'cheeky': 1.8, 'relieved': 2.0}
BROWS = {
    'ibnul_point': ((103, 91, 44, 13), (165, 81, 34, 20)),
    'ibnul_arms': ((64, 87, 40, 14), (123, 76, 36, 22)),
    'ibnul_open': ((108, 73, 37, 18), (163, 86, 31, 12)),
    'ibnul_think': ((71, 101, 49, 13), (135, 78, 36, 26, 13)),
    'gufron_point': ((80, 82, 31, 16), (125, 71, 39, 18)),
    'gufron_arms': ((56, 76, 29, 16), (104, 70, 34, 15)),
    'gufron_open': ((97, 66, 34, 15), (146, 71, 22, 11)),
    'gufron_think': ((40, 82, 29, 15), (85, 72, 38, 16)),
    'baim_point': ((107, 101, 43, 10), (169, 96, 32, 14)),
    'baim_arms': ((48, 104, 38, 11), (110, 94, 35, 16)),
    'baim_open': ((97, 97, 43, 15), (162, 101, 28, 12)),
    'baim_think': ((30, 107, 38, 11), (86, 94, 37, 19)),
    'napi_point': ((89, 103, 49, 13), (165, 97, 39, 16)),
    'napi_arms': ((55, 98, 45, 14), (127, 95, 40, 16)),
    'napi_open': ((84, 93, 47, 19), (153, 100, 33, 15)),
    'napi_think': ((44, 106, 47, 13), (110, 87, 42, 25, 12)),
    'santri_point': ((66, 85, 35, 10), (123, 81, 32, 11)),
    'santri_arms': ((35, 84, 33, 11), (91, 80, 31, 10)),
    'santri_open': ((57, 82, 35, 12), (113, 90, 26, 11)),
    'santri_think': ((26, 95, 36, 11), (76, 79, 36, 18)),
    'arman_point': ((88, 82, 35, 18), (142, 69, 36, 15)),
    'arman_arms': ((60, 76, 31, 16), (108, 68, 38, 14)),
    'arman_open': ((109, 65, 35, 15), (159, 70, 25, 14)),
    'arman_think': ((62, 91, 32, 13), (111, 82, 40, 13)),
    'enggar_point': ((86, 80, 35, 18), (139, 66, 38, 18)),
    'enggar_arms': ((59, 78, 32, 15), (109, 69, 40, 17)),
    'enggar_open': ((100, 64, 38, 15), (153, 70, 22, 13)),
    'enggar_think': ((40, 87, 34, 15), (89, 76, 40, 17)),
    'rino_point': ((88, 78, 34, 15), (140, 66, 33, 14)),
    'rino_arms': ((64, 74, 31, 13), (112, 67, 33, 13)),
    'rino_open': ((115, 63, 34, 14), (164, 68, 24, 12)),
    'rino_think': ((46, 82, 31, 15), (93, 72, 36, 17)),
    'ibnul_head': ((77, 96, 42, 15), (142, 92, 39, 18)),
    'gufron_head': ((71, 101, 38, 19), (133, 99, 41, 19)),
    'baim_head': ((61, 109, 41, 13), (132, 108, 41, 13)),
    'napi_head': ((50, 103, 49, 18), (127, 102, 51, 18)),
    'santri_head': ((32, 89, 36, 11), (92, 88, 37, 12)),
    'arman_head': ((77, 102, 44, 17), (149, 102, 43, 17)),
    'enggar_head': ((77, 105, 45, 16), (146, 104, 46, 17)),
    'rino_head': ((78, 95, 43, 16), (147, 95, 43, 16)),
}
# the inside of both lenses (sprite px) where the drawn eye touches the frame: closing it must leave the frame alone
LENS = {'rino_open': (((115, 86), (122, 84), (138, 84), (143, 87), (146, 95), (145, 106), (137, 112), (121, 112), (113, 106), (110, 97)),
                      ((166, 93), (168, 89), (183, 89), (186, 95), (186, 115), (172, 113), (166, 105)))}
# (inner, outer) end of each brow, in eye-to-mouth units, down = positive. cheeky: [raised brow, the other one]
BROW_MOVE = {'worried': ((-0.20, 0.10),) * 2, 'proud': ((-0.12, -0.12),) * 2, 'sheepish': ((-0.13, 0.05),) * 2,
             'cheeky': ((-0.13, -0.24), (0.02, 0.0)), 'relieved': ((-0.07, 0.05),) * 2}
sm = lambda x: float(C4._sm(x))


def at(t, kind, dur, g):
    """seconds into the mood at g, or None. A longer `dur` waits at the middle, where nothing is moving"""
    full = MOODS[kind]; dur = max(dur or full, full); u = g - t
    if not 0 <= u <= dur: return None
    half = full / 2
    return u if u < half else max(half, u - (dur - full))


def ease(kind, u):
    """0..1: how far the face is in the mood"""
    return sm(u / 0.20) * sm((MOODS[kind] - u) / 0.28)


def motion(kind, u):
    """whole-body offset in screen px (dx, dy; negative dy = up)"""
    e = ease(kind, u); s = lambda f: math.sin(2 * math.pi * f * u)
    if kind == 'worried': return 2.4 * s(7) * math.exp(-1.8 * u) * e, 6 * e
    if kind == 'proud': return 0.0, -(15 + 9 * math.exp(-5 * u) * s(1.6)) * e
    if kind == 'sheepish': return 5 * s(1.1) * math.exp(-1.6 * u) * e, 9 * e
    if kind == 'cheeky': return 0.0, -11 * abs(s(1.0)) * math.exp(-1.4 * u) * e
    return 0.0, (-10 * sm(u / 0.3) + 22 * sm((u - 0.38) / 0.4)) * e          # relieved: breath in, then it all drops


def head(kind, u, flip=False):
    """extra head motion for gesture(): nod (px, down = +), tilt (degrees), turn and look (screen px)"""
    e = ease(kind, u)
    if kind == 'worried': return dict(nod=1.6 * e, tilt=-2.0 * e)
    if kind == 'proud': return dict(nod=-4.0 * e, tilt=-2.5 * e, look=-5 * e)
    if kind == 'sheepish': return dict(nod=3.0 * e, tilt=4.0 * e, turn=10 * e, look=5 * e)
    if kind == 'cheeky': return dict(nod=0.8 * e, tilt=5.0 * e, turn=-4 * e)
    return dict(nod=(-2.5 * sm(u / 0.3) + 5.5 * sm((u - 0.38) / 0.4)) * e, tilt=1.5 * e)


def _eyes(B):
    """(eye, is it drawn open) from image left to right"""
    return sorted([(e, True) for e in B['eyes'] if e] + [(e, False) for e in B['winks'] if e], key=lambda v: v[0]['box'][0])


def _roll(B):
    """how far the drawn head leans (radians), from the line through both eyes"""
    (a, _), (b, _) = _eyes(B)[0], _eyes(B)[-1]; c = lambda e: ((e['box'][0] + e['box'][2]) / 2, (e['box'][1] + e['box'][3]) / 2)
    return math.atan2(c(b)[1] - c(a)[1], c(b)[0] - c(a)[0])


_AREA = {}
def _face_area(B):
    """0..1 mask of the face inside its outline (hair, hat, neck stay out): hull of the skin around eyes, nose and mouth"""
    k = (B['name'], B['flip'])
    if k not in _AREA:
        a = np.asarray(B['img']).astype(np.int32); H, W = a.shape[:2]
        skin = (np.abs(a[..., :3] - np.int32(B['skin'])).sum(2) < 75) & (a[..., 3] > 200)
        _, lab = cv2.connectedComponents(skin.astype(np.uint8), connectivity=4)
        (ax, ay), e2m, f = B['A'], B['e2m'], B['face']                       # many seeds: glasses cut the skin in pieces
        ids = {lab[min(H - 1, max(0, int(ay + dy * e2m))), min(W - 1, max(0, int(ax + dx * f)))]
               for dx in (-0.32, -0.2, -0.08, 0.08, 0.2, 0.32) for dy in (-0.6, 0.4, 0.55, 0.75)} - {0}
        m = np.isin(lab, [i for i in ids if (lab == i).sum() > 60]).astype(np.uint8)
        out = np.zeros((H, W), np.uint8)
        if m.any(): cv2.fillConvexPoly(out, cv2.convexHull(cv2.findNonZero(m)), 1)
        _AREA[k] = cv2.erode(out, np.ones((5, 5), np.uint8)).astype(np.float32) * (a[..., 3] > 200)
    return _AREA[k]


def _sweep(im, B, skin, box, thr=46, light=False):
    """inpaint what is still not skin in an ellipse (loose lashes, brow crumbs), inside the face only; light = only
    what is brighter than ink (behind glasses: the white of the eye goes, the frame stays)"""
    x0, y0, x1, y1 = [int(round(v)) for v in box]; x0 = max(0, x0); y0 = max(0, y0); x1 = min(im.width, x1); y1 = min(im.height, y1)
    a = np.asarray(im.crop((x0, y0, x1, y1))).astype(np.int32); h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    m = np.abs(a[..., :3] - np.int32(skin)).sum(2) > thr
    if light: m &= a[..., :3].sum(2) > 330
    m &= ((xx - w / 2 + 0.5) / (w / 2)) ** 2 + ((yy - h / 2 + 0.5) / (h / 2)) ** 2 <= 1
    m &= _face_area(B)[y0:y1, x0:x1] > 0.5
    if m.any(): C4._inpaint(im, (x0, y0, m), 2, fill=skin)


def _back(im, B):
    """hair, hat and outline as they were: erasing an eye that touches the hair must not grow the face"""
    k = 9 if C4.CHARS[C4.char_of(B['name'])].get('ink') else 3               # ink: brows run into the hair outline, no stub stays
    f = cv2.GaussianBlur(cv2.dilate(_face_area(B).astype(np.float32), np.ones((k, k), np.uint8)), (0, 0), 0.8)[..., None]
    a = np.asarray(im).astype(np.float32); o = np.asarray(B['img']).astype(np.float32)
    return Image.fromarray((a * f + o * (1 - f)).round().astype(np.uint8))


_PLATE = {}
def plate(B, shut=False, mute=False):
    """the sprite without its eyebrows (they are drawn back moved), shut = and with both eyes closed, mute = and
    without its mouth (a worried character must not talk with the grin the sprite was drawn with)"""
    k = (B['name'], B['flip'], shut, mute)
    if k in _PLATE: return _PLATE[k]
    if mute:
        im = plate(B, shut).copy()
        C4._inpaint(im, B['mmask']) if B.get('mmask') is not None else C4._erase(im, B['mbox'], B['skin'], 0.15)
        _PLATE[k] = im; return im
    glasses = C4.CHARS[C4.char_of(B['name'])].get('glasses'); old = C4.char_of(B['name']) == 'gufron'
    if not shut:
        im = B['img'].copy()
        for side, (e, _) in enumerate(_eyes(B)):
            x, y, _, m = _brow_cut(B, side)
            C4._inpaint(im, (x, y, m), 4, ymax=y + m.shape[0] - 5 if glasses else None)              # never into the frame
            if not old and not glasses: _sweep(im, B, e['skin'], (x - 4, y - 2, x + m.shape[1] + 4, min(y + m.shape[0] + 8, e['erase'][1] - 2)))   # his wrinkles stay
    else:
        im = plate(B).copy(); before = im.copy(); ew, eh = B['eye_px']; kx, ky = (0.64, 0.62) if glasses else (0.80, 1.0)
        es = [e for e, _ in _eyes(B)] if B['eyes'][0] or B['eyes'][1] else []                       # both the same way,
        for e in es:                                                                               # a drawn pair stays
            C4._erase_e(im, e); x0, y0, x1, y1 = e['box']; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            if not old: _sweep(im, B, e['skin'], (cx - ew * kx, cy - eh * ky, cx + ew * kx, cy + eh * ky))
            if glasses: _sweep(im, B, e['skin'], (cx - ew * 0.72, cy - eh * 0.9, cx + ew * 0.72, cy + eh * 0.9), 30, light=True)
        if B['name'] in LENS:
            m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)
            for poly in LENS[B['name']]: d.polygon([((im.width - x * C4.K) if B['flip'] else x * C4.K, y * C4.K) for x, y in poly], fill=255)
            im = Image.composite(im, before, m)
    im = _back(im, B)
    if shut:
        for e in es: C4._closed_eye(im, e, B)
    _PLATE[k] = im; return im


def _open_eye(im, B, side, e):
    """a winking eye opens: the same eye from another pose of this character, centred on the wink"""
    c = C4.char_of(B['name'])
    for p in ('point', 'think', 'arms', 'open'):
        n = c + '_' + p
        if n == B['name'] or n not in C4.POSES: continue
        S = C4.base(n, B['flip']); es = _eyes(S)
        if len(es) < 2 or not es[side][1] or es[side][0].get('mask') is None: continue
        x, y, m = es[side][0]['mask']; x, y = int(round(x)), int(round(y)); q = 3
        a = np.zeros((m.shape[0] + 2 * q, m.shape[1] + 2 * q), np.uint8); a[q:-q, q:-q] = m * 255
        a = cv2.GaussianBlur(cv2.dilate(a, np.ones((3, 3), np.uint8)), (0, 0), 0.8)
        P = S['img'].crop((x - q, y - q, x - q + a.shape[1], y - q + a.shape[0])).convert('RGBA')
        P.putalpha(Image.fromarray(np.minimum(a, np.asarray(P.getchannel('A')))))
        x0, y0, x1, y1 = e['box']
        C4._erase_e(im, e); im.paste(_back(im, B))
        X, Y = max(0, int((x0 + x1 - P.width) / 2)), max(0, int((y0 + y1 - P.height) / 2))
        f = cv2.dilate(_face_area(B), np.ones((3, 3), np.uint8))[Y:Y + P.height, X:X + P.width]
        if f.shape != (P.height, P.width): return False
        P.putalpha(Image.fromarray((np.asarray(P.getchannel('A')) * f).astype(np.uint8))); im.alpha_composite(P, (X, Y))
        return True
    return False


def _brow_cut(B, side):
    """(x, y, RGBA patch, mask) of one eyebrow of the unmoved sprite; side 0 = image left"""
    K = C4.K; boxes = BROWS[B['name']]; im = B['img']
    x, y, w, h, *h2 = [v * K for v in (boxes[1 - side] if B['flip'] else boxes[side])]
    if B['flip']: x = im.width - x - w
    q = 5; x, y, w, h = int(round(x)), int(round(y)), int(round(w)), int(round(h))
    P = im.crop((x - q, y - q, x + w + q, y + h + q)); a = np.asarray(P).astype(np.float32)
    lum = a[..., :3] @ np.float32([.3, .59, .11]); sk = float(np.dot(B['skin'], (.3, .59, .11)))
    m = (sk - lum > 40) & (a[..., 3] > 200)
    m[:q] = m[-q:] = False; m[:, :q] = m[:, -q:] = False
    if h2:                                                                    # an eyelash right under the outer end
        t = np.linspace(0, 1, m.shape[1]) if side else np.linspace(1, 0, m.shape[1])
        m &= np.arange(m.shape[0])[:, None] - q < h + (h2[0] - h) * t[None]
    n, lab, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8), connectivity=8)
    big = max((st[i, 4] for i in range(1, n)), default=0)
    m = np.isin(lab, [i for i in range(1, n) if st[i, 4] >= 0.5 * big])      # stray lashes and wrinkles stay
    al = cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8) * 255, np.ones((3, 3), np.uint8)), (0, 0), 0.9)
    P.putalpha(Image.fromarray(np.minimum(al, np.asarray(P.getchannel('A')))))
    return x - q, y - q, P, m


def _brows(im, B, moves):
    """draw both eyebrows on the plate; moves[side] = (inner, outer) shift in px"""
    for side in (0, 1):
        x, y, P, m = _brow_cut(B, side)
        dn, do = moves[side]; w, h = P.size; q = int(max(abs(dn), abs(do))) + 3
        a = np.zeros((h + 2 * q, w, 4), np.float32); a[q:-q] = np.asarray(P).astype(np.float32)
        a[..., :3] *= a[..., 3:] / 255
        xs = np.nonzero(m.any(0))[0]; t = np.clip((np.arange(w) - xs[0]) / max(1, xs[-1] - xs[0]), 0, 1)
        dy = do + (dn - do) * t if side == 0 else dn + (do - dn) * t          # the inner end is next to the nose
        gx, gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h + 2 * q, dtype=np.float32))
        a = cv2.remap(a, gx, gy - dy.astype(np.float32)[None], cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        a[..., :3] *= 255 / np.maximum(a[..., 3:], 1)
        im.alpha_composite(Image.fromarray(a.clip(0, 255).astype(np.uint8)), (x, y - q))


def _mouth(im, B, kind, u):
    """the mood's own mouth, drawn while the character is silent. Gufron keeps his: it sits under the moustache"""
    if not C4.CHARS[C4.char_of(B['name'])]['erase_mouth'] or not B.get('mbox'): return
    C4._inpaint(im, B['mmask']) if B.get('mmask') is not None else C4._erase(im, B['mbox'], B['skin'], 0.15)
    x0, y0, x1, y1 = B['mbox']; mx = (x0 + x1) / 2; my = (y0 + y1) / 2; r = B['mw'] * 0.40
    tl = _roll(B); lw = max(3.0, B['eye_px'][1] * 0.12); sg = -1 if B['flip'] else 1
    v = C4._Vec(im, (mx - r * 1.4, my - r, mx + r * 1.4, my + r), 8)
    pt = lambda x, y: (mx + r * (x * math.cos(tl) - y * math.sin(tl)), my + r * (x * math.sin(tl) + y * math.cos(tl)))
    if kind == 'relieved' and u < 0.95:                                      # "fuuh": lips rounded while the puff leaves
        k = 0.65 + 0.35 * sm((u - 0.3) / 0.15); rx, ry = r * 0.30 * k, r * 0.26 * k
        v.ellipse((mx - rx, my - ry, mx + rx, my + ry), fill=C4.DARK_HD)
        v.ellipse((mx - rx * 0.5, my - ry * 0.1, mx + rx * 0.5, my + ry * 0.7), fill=C4.LIP_HD); v.done(); return
    curve = {'worried': lambda x: 0.11 * math.sin(x * 6.0 + 0.8) + 0.22 * x * x - 0.08,
             'proud': lambda x: 0.42 * (1 - x * x) - 0.24,
             'sheepish': lambda x: 0.20 * (1 - x * x) - 0.10 + 0.09 * math.sin(x * 6.0) - 0.13 * x * sg,
             'cheeky': lambda x: 0.14 - 0.46 * max(0.0, (x * sg + 0.35) / 1.35) ** 1.7,
             'relieved': lambda x: 0.30 * (1 - x * x) - 0.15}[kind]
    k = {'worried': 0.72, 'sheepish': 0.85, 'relieved': 0.85}.get(kind, 1.0)
    P = [pt(k * x, curve(x)) for x in np.linspace(-1, 1, 25)]
    v.line(P, C4.DARK_HD, lw)
    for q in (P[0], P[-1]): v.ellipse((q[0] - lw / 2, q[1] - lw / 2, q[0] + lw / 2, q[1] + lw / 2), fill=C4.DARK_HD)
    if kind in ('proud', 'cheeky'):                                          # the crease where a held-back smile ends
        for i in ((0, -1) if kind == 'proud' else ((-1,) if sg > 0 else (0,))):
            x, y = P[i]; s = -1 if i == 0 else 1; d = r * 0.13
            v.line([(x + s * d * 0.1, y - d), (x + s * d * 0.6, y + d * 0.1), (x + s * d * 0.1, y + d * 0.9)], C4.DARK_HD, lw * 0.7)
    v.done()


def _blush(im, B, a):
    if a <= 0.02: return
    ew, _ = B['eye_px']; e2m = B['e2m']; dn = 0.74 if C4.CHARS[C4.char_of(B['name'])].get('glasses') else 0.60
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); v = C4._Vec(lay, (0, 0, lay.width - 14, lay.height - 14), 0)
    for i, (e, _) in enumerate(_eyes(B)):
        cx = (e['box'][0] + e['box'][2]) / 2 + (-1 if i == 0 else 1) * ew * 0.10; cy = (e['box'][1] + e['box'][3]) / 2 + dn * e2m
        v.ellipse((cx - ew * 0.42, cy - ew * 0.19, cx + ew * 0.42, cy + ew * 0.19), fill=(238, 92, 84, int(125 * a)))
        for k in (-1, 0, 1):
            x = cx + k * ew * 0.19; v.line([(x + ew * 0.05, cy - ew * 0.09), (x - ew * 0.05, cy + ew * 0.09)], (196, 62, 58, int(210 * a)), 2.2)
    v.done(); L = np.asarray(lay).copy()
    ink = np.abs(np.asarray(im)[..., :3].astype(np.int32) - np.int32(B['skin'])).sum(2)                # on skin only: not on
    L[..., 3] = (L[..., 3] * _face_area(B) * np.clip((230 - ink) / 60, 0, 1)).astype(np.uint8)        # glasses or outlines
    im.alpha_composite(Image.fromarray(L))


def draw(B, kind, u, bl, mouth):
    """the sprite with this mood: eyelids, brows and blush, plus the talking mouth, or the mood's own while silent"""
    e = ease(kind, u); es = _eyes(B)
    if e <= 0.02: return C4._face(B['img'], B, bl, mouth)
    if kind in ('proud', 'relieved'): bl = max(bl, sm(u / 0.12) * sm((MOODS[kind] - u) / 0.16))
    shut = bl >= 0.6; mute = kind == 'worried' and B['open'] and C4.CHARS[C4.char_of(B['name'])]['erase_mouth'] and bool(B.get('mbox'))
    im = C4._face(plate(B, shut, mute), dict(B, open=False) if mute else B, 0.0 if shut else bl, mouth).copy()
    if kind in ('worried', 'sheepish') and e > 0.4 and not shut:             # these two look at someone: no winking
        for side, (eye, is_open) in enumerate(es):
            if not is_open: _open_eye(im, B, side, eye)
    mv = list(BROW_MOVE[kind])
    if kind == 'cheeky':
        up = 0 if B['flip'] else 1
        if not es[up][1] and es[1 - up][1]: up = 1 - up                       # the brow goes up over the open eye
        wig = 1 + 0.35 * math.sin(2 * math.pi * 2.4 * u) * math.exp(-1.7 * u)
        mv = [mv[1], mv[0]] if up else mv; mv[up] = tuple(v * wig for v in mv[up])
        if es[1 - up][1] and bl < 0.3: im = C4._face(im, dict(B, eyes=[es[1 - up][0]], open=False), 0.32 * e, 0)
    _brows(im, B, [[v * B['e2m'] * e for v in p] for p in mv])
    if kind == 'sheepish': _blush(im, B, e)
    (op, (_, h)) = C4._mshape(mouth)
    if op * h <= 0.12 and 0.07 < u < MOODS[kind] - 0.10: _mouth(im, B, kind, u)
    im.putalpha(B['img'].getchannel('A')); return im                         # no lash sticks out past the cheek


def lift_brows(B, a, bl, mouth):
    """a listener's small answer to a question: both brows up, nothing else (char4.listen)"""
    im = C4._face(plate(B), B, bl, mouth).copy(); d = -0.13 * B['e2m'] * a; _brows(im, B, [(d, d)] * 2); return im


# pixel stamps around the head, on the same art grid as the loud reactions (char4._fx)
def _outlined(pat):
    """a yellow stamp with a dark outline, readable on any background"""
    m = np.pad(np.array([[c != '.' for c in r] for r in pat]), 1); o = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    return [''.join('Y' if a else ('X' if b else '.') for a, b in zip(r, q)) for r, q in zip(m, o)]


NOTE = _outlined(["..YYYYYY", "..YYYYYY", "..Y....Y", "..Y....Y", "..Y....Y", "YYY..YYY", "YYY..YYY"])
SWEAT = ["...X...", "..XBX..", "..XBX..", ".XBBBX.", "XBBBBBX", "XBWBBBX", "XBWWBBX", ".XBBBX.", "..XXX.."]
PUFF = ["..WWW...", ".WWWWWW.", "WWWWWWWW", "WWWWWWWW", ".WW.WWW."]
PUFF_S = [".WW.", "WWWW", ".WW."]


def fx(a, ax, ay, kind, u, flip=False):
    cols = dict(C4.FX_COL, X=(24, 19, 18, 255)); s = -1 if flip else 1
    if kind in ('worried', 'sheepish') and 0.12 < u < 1.05:
        C4._stamp_a(a, SWEAT, ax - 28 * s, ay - 18 + int(15 * sm((u - 0.12) / 0.9)), cols)
    elif kind == 'proud':
        for t, ox, oy in ((0.22, 31, -27), (0.50, -33, -17)):
            v = u - t
            if 0 <= v < 0.5: C4._stamp_a(a, C4.STAR7 if 0.1 < v < 0.36 else C4.STAR3, ax + ox * s, ay + oy, {'W': cols['Y']})
    elif kind == 'cheeky' and 0.10 < u < 0.90:                                # a note: whistling, up to something
        C4._stamp_a(a, NOTE, ax + (29 + round(2 * math.sin(u * 9))) * s, ay - 24 - int(9 * sm(u / 0.9)), cols)
    elif kind == 'relieved' and 0.36 < u < 1.0:
        v = (u - 0.36) / 0.64; al = int(235 * (1 - v) ** 0.7)
        C4._stamp_a(a, PUFF if v > 0.18 else PUFF_S, ax + (12 + 20 * v) * s, ay + 19 - 5 * v, {'W': (255, 255, 255, al)})


def head_image(c, kind, u=0.6, h=620, flip=False):
    """the smile head with a mood, h px tall, for closeup()"""
    im = draw(C4.base(c + '_head', flip), kind, u, 0.0, 0.0)
    return im.resize((max(1, round(im.width * h / im.height)), h), Image.LANCZOS)
