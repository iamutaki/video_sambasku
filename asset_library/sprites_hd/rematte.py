"""Smooth HD edges for a character whose rig already exists: same poses, same size, same place, only better pixels.

    U=/Applications/Upscayl.app/Contents/Resources
    $U/bin/upscayl-bin -i SHEET.png -o SHEET_HD.png -m $U/models -n digital-art-4x -s 4      (the WHOLE sheet, about 10 s)
    .venv-video/bin/python asset_library/sprites_hd/rematte.py NAME SHEET.png SHEET_HD.png [--out DIR] [--only bust,head]
                                                                          [--round 9]

The old HD sprites were cut at 1x and then enlarged, so their outline is a staircase (Tuan, 36 v1). matte_sheet.py fixes
that for a new sheet, but it cuts new boxes, and eyes, mouths and joints in engine/char4.py are measured on the old ones.
Here every 1x sprite is looked up on the sheet it came from; its box and its mask stay, and matte_sheet.matte() reads the
colour and the edge from the enlarged sheet. The 1x sprites are not written. Prints how well each sprite was found
(mean colour difference, 0 = the very same pixels): above MISS it stops, because then this is not the sheet it was cut from.
--round S (HD px) also rounds the outline itself, for a sheet that is real pixel art (Gufron): its blocks are 26 HD px wide,
so even a perfect edge is a staircase. Corners are cut or filled with the colour of the outline; the face is not touched.
Default --out is sprites_hd/NAME itself; look at the result on magenta and on a light colour before copying it to
engine/assets/hd/NAME/."""
import argparse
import glob
import os
from multiprocessing import get_context

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage

from matte_sheet import HERE, K, PAD, SPR, matte, up
from cut_sheet import BUST_H, background, figures

MISS = 6.0
FLOOR = 48            # HD rows added under a bust while its edge is read: the straight cut at the bottom is no edge


def find(sheet, sprite):
    """(x, y, mean difference) of a 1x sprite on the 1x sheet, compared on its opaque pixels only"""
    a = np.asarray(sprite)
    solid = (a[..., 3] > 250).astype(np.uint8)
    solid = cv2.erode(solid, np.ones((5, 5), np.uint8))                    # the old cleaning recoloured the rim
    r = cv2.matchTemplate(sheet.astype(np.float32), a[..., :3].astype(np.float32), cv2.TM_SQDIFF,
                          mask=np.repeat(solid[..., None], 3, 2).astype(np.float32))
    _, _, (x, y), _ = cv2.minMaxLoc(r)
    d = np.abs(sheet[y:y + a.shape[0], x:x + a.shape[1]].astype(int) - a[..., :3]).mean(2)
    return x, y, float(d[solid > 0].mean())


def scaled(sheet):
    """the 1x sheet at the size cut_sheet.py worked on (busts BUST_H px tall): candidates, the found one is taken"""
    a = np.asarray(sheet)
    out = [1.0]
    for close in (1, 0):
        b = figures(a, background(a), close=close)
        for lo in (4, 5):
            h = [q[3] - q[1] for q in b[lo:lo + 4]]
            if h:
                out.append(BUST_H / float(np.median(h)))
    return out


def leftovers(rgb, guide, bg, reach, cap=20000):
    """guide without the scraps of cream the 1x cut left between two strands or between arm and body: the colour of the
    sheet, small, within reach px of the outside or open to the bottom, and with the dark outline round it (a cream
    hoodie has none). The small figures get a short reach: the white soles of their shoes sit right behind the outline."""
    lum = rgb.astype(int).mean(2)
    lab, n = ndimage.label(guide & (np.abs(rgb.astype(int) - bg).sum(2) < 60), structure=np.ones((3, 3)))
    touch = set(np.unique(lab[ndimage.binary_dilation(~guide, iterations=reach)])) | set(np.unique(lab[-1]))
    out = np.zeros_like(guide)
    for i in touch - {0}:
        c = lab == i
        if 12 < c.sum() < cap:
            near = ndimage.binary_dilation(c, iterations=9) & ~ndimage.binary_dilation(c, iterations=5) & guide
            if (lum[near] < 95).mean() > 0.55:
                out |= c
    return guide & ~ndimage.binary_dilation(out, iterations=2)


def bare(rgb, guide, alpha):
    """where the clothes end without a dark outline the edge cannot be read from the sheet: there the old mask, smoothed"""
    dark = cv2.GaussianBlur((rgb.astype(int).mean(2) < 95).astype(np.float32), (0, 0), 6) > 0.12
    rim = ndimage.binary_dilation(guide, iterations=9) & ~ndimage.binary_erosion(guide, iterations=14)
    w = cv2.GaussianBlur((rim & ~dark).astype(np.float32), (0, 0), 4)
    soft = np.clip((cv2.GaussianBlur(guide.astype(np.float32), (0, 0), 5) - 0.5) * 5 + 0.35, 0, 1)
    return alpha * (1 - w) + soft * w


def rounded(c, alpha, s):
    """the silhouette with its corners rounded over about 2 x s px; what is added gets the colour of the nearest outline"""
    f = cv2.GaussianBlur(alpha.astype(np.float32), (0, 0), s)
    gy, gx = np.gradient(f)
    new = np.clip((f - 0.5) / np.maximum(np.hypot(gx, gy), 1e-4) / 2.4 + 0.5, 0, 1)          # an edge about 2.4 px soft
    new = np.where((f > 0.02) & (f < 0.98), new, np.round(f))
    thin = alpha - cv2.morphologyEx(alpha.astype(np.float32), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(3 * s),) * 2))
    lab, n = ndimage.label(thin > 0.5)                                     # strands and lashes stay, cut corners do not
    size = ndimage.sum(thin > 0.5, lab, range(1, n + 1))
    thin = np.isin(lab, 1 + np.nonzero(np.asarray(size) > 6 * s * s)[0]).astype(np.float32)
    new = np.maximum(new, alpha * np.clip(cv2.GaussianBlur(thin, (0, 0), 2) * 2, 0, 1))
    _, (iy, ix) = ndimage.distance_transform_edt(alpha < 0.99, return_indices=True)
    w = np.clip((new - alpha) * 4, 0, 1)[..., None]
    return c * (1 - w) + c[iy, ix] * w, new


def one(job):
    path, big, box, floor, dst, s, bg = job
    x, y, w, h = box
    keep = np.asarray(Image.open(path).convert('RGBA'))[..., 3] > 127
    crop = np.asarray(Image.open(big).crop((x * K - PAD, y * K - PAD, (x + w) * K + PAD, (y + h) * K + PAD)).convert('RGB'))
    guide = np.pad(up(keep), PAD)
    if floor:                                                              # continue the clothes downwards
        end = PAD + h * K - 6
        crop = np.vstack([crop[:end], np.repeat(crop[end - 1:end], FLOOR, 0)])
        guide = np.vstack([guide[:end], np.repeat(guide[end - 1:end], FLOOR, 0)])
    guide = leftovers(crop, guide, bg, 12 if floor else 3)
    c, alpha, _ = matte(crop, guide)
    ink = ndimage.distance_transform_edt(crop.astype(int).mean(2) >= 95)
    alpha[~guide & (ink > 2)] = 0                                          # a neighbour on the sheet, not our outline
    alpha = bare(crop, guide, alpha)
    if s:
        c, alpha = rounded(c, alpha, s)
    lab, n = ndimage.label(alpha > 0.1, structure=np.ones((3, 3)))         # loose dots
    size = ndimage.sum(alpha > 0.1, lab, range(1, n + 1))
    alpha[np.isin(lab, 1 + np.nonzero(np.asarray(size) < 200)[0])] = 0
    o = np.dstack([np.clip(c, 0, 255), alpha * 255]).round().astype(np.uint8)[PAD:PAD + h * K, PAD:PAD + w * K]
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    Image.fromarray(o).save(dst)
    return os.path.relpath(dst, os.path.dirname(os.path.dirname(dst))), o.shape[1::-1]


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('name')
    p.add_argument('sheet')
    p.add_argument('sheet_hd')
    p.add_argument('--out')
    p.add_argument('--only', default='bust,head,chibi')
    p.add_argument('--round', type=float, default=0)
    o = p.parse_args()
    out = o.out or os.path.join(HERE, o.name)
    sheet = Image.open(o.sheet).convert('RGB')
    paths = [f for kind in o.only.split(',') for f in sorted(glob.glob(os.path.join(SPR, o.name, kind, '*.png')))]
    probe = Image.open(next(f for f in paths)).convert('RGBA')
    size = lambda f: sheet.size if abs(f - 1) <= .03 else (round(sheet.width * f), round(sheet.height * f))
    fits = {s: find(np.asarray(sheet.resize(s, Image.LANCZOS)), probe)[2] for s in dict.fromkeys(map(size, scaled(sheet)))}
    best = min(fits, key=fits.get)
    print(o.name, 'sheet', sheet.size, '-> worked at', best, {k: round(v, 1) for k, v in fits.items()})
    small = np.asarray(sheet.resize(best, Image.LANCZOS))
    big = os.path.join(out, '_sheet_scaled.png')
    os.makedirs(out, exist_ok=True)
    Image.open(o.sheet_hd).convert('RGB').resize((best[0] * K, best[1] * K), Image.LANCZOS).save(big, compress_level=1)
    jobs = []
    for f in paths:
        s = Image.open(f).convert('RGBA')
        x, y, d = find(small, s)
        kind, name = f.split(os.sep)[-2:]
        print('  %-18s at %5d,%5d  difference %.1f' % (name, x, y, d))
        if d > MISS:
            raise SystemExit('%s is not on this sheet: nothing written for it or after it' % name)
        jobs.append((f, big, (x, y, *s.size), kind != 'chibi', os.path.join(out, kind, name), o.round, background(small)))
    with get_context('spawn').Pool(4) as pool:
        for r in pool.imap(one, jobs):
            print('  ', *r)
    os.remove(big)


if __name__ == '__main__':
    main()
