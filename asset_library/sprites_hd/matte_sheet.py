"""HD sprites with a natural edge, cut from the UPSCALED sheet (smooth line art with a dark outline: Ibnul since 2026-12-24).

    .venv-video/bin/python asset_library/sprites_hd/matte_sheet.py NAME SHEET_HD.png

Cutting at 1x and upscaling the cut-out gives stair-steps: at 1x a pixel is either there or not, and thin strands turn
wavy (Tuan: "terasa sangat kasar dan tidak natural"). Here the 1x cut (cut_sheet.py, cut_heads.py) only says WHERE
the background is; the edge itself is read from the sheet upscaled 4x as a whole: how far a pixel is on its way from
the cream to the dark outline = its opacity, and its colour becomes that of the outline (no cream left in it).
Pale rim light on the hair is toned to caramel with a soft mask, never on the face, hands, shirt or shoes.
Writes sprites_hd/NAME/{bust,head,chibi}/*.png and, scaled down from those, the 1x files in sprites/NAME/."""
import json
import os
import sys
from multiprocessing import get_context

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
SPR = os.path.join(HERE, '..', 'sprites')
sys.path.insert(0, SPR)
from cut_sheet import face_area  # noqa: E402

K, PAD = 4, 12


def step(v, a, b):
    t = np.clip((v - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def up(m, soft=0):
    m = np.kron(m.astype(np.float32), np.ones((K, K), np.float32))
    return cv2.GaussianBlur(m, (0, 0), soft) if soft else m > 0.5


def matte(rgb, guide, reach=7):
    """rgb: upscaled art, guide: True where the 1x cut keeps the figure (same size). Returns (rgb, alpha 0..1, slit ends to
    close with a dark line)"""
    c = rgb.astype(np.float32)
    lum = c.mean(2)
    lo = cv2.erode(lum, np.ones((11, 11), np.uint8))                      # the outline nearby
    lo = np.minimum(lo, 90)
    hi = 244.0
    t = np.clip((hi - lum) / (hi - lo), 0, 1)                             # 0 = background, 1 = outline
    zone = ndimage.distance_transform_edt(guide) <= reach                 # the 1x cut is right to within a pixel or two
    light = zone & (t < 0.5) & (c.max(2) - c.min(2) < 80)                 # skin is light too, where a figure ends without outline
    lab, _ = ndimage.label(light)
    seeds = np.unique(lab[~guide & (t < 0.25)])
    out = np.isin(lab, seeds[seeds > 0])
    d_in = ndimage.distance_transform_edt(~out)
    d_out = ndimage.distance_transform_edt(out)
    s = np.clip((t - 0.15) / 0.67, 0, 1)
    alpha = np.where(out, np.where(d_out <= 2.3, s, 0), np.maximum(s, np.clip((d_in - 0.6) / 1.8, 0, 1)))
    alpha[ndimage.distance_transform_edt(~guide) > reach] = 0
    tip = ndimage.binary_dilation(out, iterations=2) & ~zone & (t < 0.5)  # where a slit runs out inside a pale strand:
    tip = cv2.GaussianBlur(ndimage.binary_dilation(tip, iterations=2).astype(np.float32), (0, 0), 1.6)  # a dark end
    keep = alpha > 0.5                                                    # loose crumbs off
    lab, n = ndimage.label(keep, structure=np.ones((3, 3)))
    if n > 1:
        big = 1 + int(np.argmax(ndimage.sum(keep, lab, range(1, n + 1))))
        alpha[ndimage.distance_transform_edt(lab != big) > 3] = 0
    solid = (alpha >= 1) & ((t > 0.9) | (d_in > 6))                       # edge pixels take the colour of the outline
    _, (iy, ix) = ndimage.distance_transform_edt(~solid, return_indices=True)
    edge = (alpha < 1) | ((d_in < 4) & (t < 0.9) & (lum > lum[iy, ix] + 12))
    w = cv2.GaussianBlur(edge.astype(np.float32), (0, 0), 0.7)
    w = np.where(alpha < 1, 1.0, w)[..., None]
    return c * (1 - w) + c[iy, ix] * w, alpha, np.clip(tip * 1.6, 0, 1)


def close_slits(rgb, guide, wide=8.0, beyond=60):
    """a slit with the dark outline all round is a real gap: opened. A narrow one (under 2 x wide px) whose cream runs on
    into the rim light of a strand is not: cutting it leaves square ends, so it stays closed and tone() gives it the
    colour of the hair. Returns (guide with those slits closed, mask of what was closed)"""
    v = rgb.astype(int)
    light = (v.min(2) > 140) & (v.max(2) - v.min(2) < 95)
    lab, n = ndimage.label(np.pad(~guide, 1, constant_values=True), structure=np.ones((3, 3)))
    lab = lab[1:-1, 1:-1]
    around = ndimage.binary_dilation(lab == lab[0, 0], iterations=5)
    shut = np.zeros_like(guide)
    for i in range(1, n + 1):
        c = lab == i
        if c[0, 0] or not c.any():
            continue                                                      # the background around the figure
        reach = ndimage.binary_dilation(c, iterations=6)
        r = ndimage.distance_transform_edt(light & reach).max()
        blob, _ = ndimage.label((light & ~around) | c)
        run = np.isin(blob, np.unique(blob[c])) & ~reach
        if r < wide and run.sum() > beyond:
            shut |= c
    return guide | shut, ndimage.binary_dilation(shut, iterations=9)


def tone(c, hair):
    """pale rim light and thin cream slits -> a lighter shade of the hair around them, keeping their light and shade"""
    c = c.astype(np.float32)
    mn, ch, lum = c.min(2), c.max(2) - c.min(2), c.mean(2)
    m = ((hair > 0.5) & (lum > 48) & (mn < 105) & (c[..., 0] - c[..., 2] > 14)).astype(np.float32)
    den = cv2.GaussianBlur(m, (0, 0), 14)
    near = cv2.GaussianBlur(c * m[..., None], (0, 0), 14) / np.maximum(den, 1e-3)[..., None]
    near = np.where(den[..., None] > 0.01, near, np.array([120, 86, 64], np.float32))
    w = step(mn, 88, 135) * step(-ch, -120, -80) * hair
    w = cv2.GaussianBlur(w.astype(np.float32), (0, 0), 1.0)[..., None]
    k = np.clip(lum / 200.0, 0.6, 1.0)[..., None]
    return c * (1 - w) + np.minimum(near * 1.45, 205) * k * w


def hair_mask(a, alpha, chibi):
    face, skin = face_area(a, alpha)
    r, b = a[..., 0].astype(int), a[..., 2].astype(int)
    brown = ndimage.uniform_filter((alpha & (r - b > 22) & (r > 50) & (r < 200)).astype(float), 9) > 0.22
    m = alpha & brown & ~skin & ~ndimage.binary_dilation(face, iterations=4)
    if chibi:
        m[int(a.shape[0] * 0.55):] = False
    return m


def one_sprite(job):
    name, sheet, slot, (x, y, w, h) = job
    sheet = Image.open(sheet).convert('RGB')
    kind = slot.split('_')[0]
    f1 = os.path.join(SPR, name, 'raw', slot + '_mask.png')
    g = np.asarray(Image.open(f1)) > 127
    big = np.asarray(sheet.crop((x * K - PAD, y * K - PAD, (x + w) * K + PAD, (y + h) * K + PAD)))
    gu, shut = close_slits(big, np.pad(up(g), PAD))
    c, alpha, tip = matte(big, gu)
    g = gu[PAD:-PAD:K, PAD:-PAD:K]
    clip = os.path.join(SPR, name, 'raw', slot + '_clip.png')         # a hand-drawn border (ibnul/cut_laptop.py)
    if os.path.exists(clip):
        alpha = alpha * np.pad(np.asarray(Image.open(clip)) / 255.0, PAD)
    one = np.asarray(Image.open(os.path.join(SPR, name, 'raw', slot + '.png')).convert('RGB')).astype(int)
    hair = np.pad(up(hair_mask(one, g, kind == 'chibi'), 3), PAD)
    c = tone(c, np.maximum(hair, cv2.GaussianBlur(shut.astype(np.float32), (0, 0), 1.5)))
    dot = os.path.join(SPR, name, 'raw', slot + '_ink.png')           # stray light dots inside the figure: outline colour
    if os.path.exists(dot):
        dot = np.pad(np.asarray(Image.open(dot)) > 127, PAD) & (big.min(2) > 60) & (np.ptp(big.astype(int), 2) < 50)
        tip = np.maximum(tip, np.clip(cv2.GaussianBlur(ndimage.binary_dilation(dot).astype(np.float32), (0, 0), 0.8), 0, 1))
    tip = tip[..., None]
    c = c * (1 - tip) + np.array([30, 22, 20], np.float32) * tip
    s = PAD
    o = np.dstack([np.clip(c, 0, 255), alpha * 255]).round().astype(np.uint8)[s:-s, s:-s]
    im = Image.fromarray(o)
    d = os.path.join(HERE, name, kind)
    os.makedirs(d, exist_ok=True)
    im.save(os.path.join(d, slot + '.png'))
    a1 = np.asarray(im).astype(np.float32)                            # 1x: average of the opaque part of each 4x4
    aa = a1[..., 3:] / 255
    den = cv2.resize(aa, (w, h), interpolation=cv2.INTER_AREA)
    col = cv2.resize(a1[..., :3] * aa, (w, h), interpolation=cv2.INTER_AREA) / np.maximum(den, 1e-3)[..., None]
    near = cv2.resize(a1[..., :3], (w, h), interpolation=cv2.INTER_AREA)
    col = np.where(den[..., None] > 0.01, col, near)
    Image.fromarray(np.dstack([np.clip(col, 0, 255), den * 255]).round().astype(np.uint8)).save(
        os.path.join(SPR, name, kind, slot + '.png'))
    return slot, im.size


def main():
    name, sheet = sys.argv[1], sys.argv[2]
    boxes = json.load(open(os.path.join(SPR, name, 'raw', '_boxes.json')))
    with get_context('spawn').Pool(4) as p:
        for r in p.imap(one_sprite, [(name, sheet, s, b) for s, b in boxes.items() if not s.startswith('panel')]):
            print(*r)


if __name__ == '__main__':
    main()
