"""Remove the white sticker outline round sprites cut from the tokoh2 character sheet (the sheet draws a light rim
outside the dark pixel-art outline). Peels light, low-chroma pixels from the outside in, one ring per pass, and stops
at the dark outline, so grey hair inside the outline is never touched (a plain colour threshold would eat the hair).

    .venv-video/bin/python asset_library/sprites/tokoh2/defringe.py        # all sprites in presenter/ head/ chibi/
then rebuild HD: sprites_hd/bleed.py + upscayl-bin -n digital-art-4x -s 4 (see SKILL.md)."""
import glob, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
PASSES = 6


def defringe(a, floor_shadow=False):
    a = np.pad(a, ((2, 2), (2, 2), (0, 0)))           # transparent frame: rims touching the crop edge get peeled too
    rgb = a[..., :3].astype(int)
    mn = rgb.min(2); ch = rgb.max(2) - mn
    light = (mn > 120) & (ch < 60)                      # white / pale grey / cream rim
    for _ in range(PASSES):
        vis = a[..., 3] > 20
        outside = ~ndimage.binary_fill_holes(vis)
        ring = vis & ndimage.binary_dilation(outside, structure=np.ones((3, 3)))
        peel = ring & light
        if not peel.any(): break
        a[peel, 3] = 0
    # chibi floor: pale teal shadow / cream floor between the feet (the sheet's floor ellipse), bottom 18 % only
    H = a.shape[0]; R_, G_, B_ = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    floor = ((G_ > R_ + 12) & (B_ > R_ + 8) & (mn > 110)) | ((mn > 165) & (ch < 50))   # teal shadow or cream floor
    floor[:int(H * 0.82)] = False
    if not floor_shadow: floor[:] = False      # chibi only: bust/head bottoms hold grey beard and mic
    a[ndimage.binary_dilation(floor, iterations=1) & (mn > 90), 3] = 0
    vis = a[..., 3] > 20                                 # soft half-light pixels left on the rim -> darken to outline
    ring = vis & ndimage.binary_dilation(~ndimage.binary_fill_holes(vis), structure=np.ones((3, 3)))
    soft = ring & (mn > 90) & (ch < 70)
    a[soft, :3] = (rgb[soft] * 0.35).astype(np.uint8)
    lab, n = ndimage.label(a[..., 3] > 20, structure=np.ones((3, 3)))   # specks the peel cut loose
    if n > 1:
        sz = ndimage.sum(a[..., 3] > 20, lab, range(1, n + 1))
        a[np.isin(lab, 1 + np.nonzero(sz < 30)[0]), 3] = 0
    return a[2:-2, 2:-2]


if __name__ == '__main__':
    files = sys.argv[1:] or sorted(glob.glob(os.path.join(HERE, '*', '*.png')))
    for f in files:
        if '/raw/' in f or '/sheet/' in f: continue
        a = np.asarray(Image.open(f).convert('RGBA'))
        b = defringe(a, floor_shadow='/chibi/' in f); Image.fromarray(b).save(f)
        print(os.path.relpath(f, HERE), int(((a[..., 3] > 20) & (b[..., 3] <= 20)).sum()), 'px peeled')
