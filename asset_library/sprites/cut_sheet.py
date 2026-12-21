"""Cut a SambasKu character sheet (1536x1024, cream background, same layout as Ibnul's sheet) into sprites.

    .venv-video/bin/python asset_library/sprites/cut_sheet.py SHEET.png NAME [slot=index ...]

Finds every figure on the sheet (anything that is not the cream background, the full-body panel on the left and the
palette on the right excluded), numbers them row by row, left to right, and saves them as
asset_library/sprites/NAME/raw/<slot>.png, then copies them to bust/, head/, chibi/ and peels the cream rim with
gufron/defringe.py. Default slots follow the usual sheet layout:

    row 1 (heads):  0 smile, 1 laugh, 2, 3        row 2 (busts): 4 point, 5 arms, 6 open, 7 think
    row 3 (chibi):  8 walk, 9 run, 10 cheer, 11 laptop (if the sheet has one), last = laptop scene panel

Override with slot=index, e.g. head_laugh=2 chibi_run=10 chibi_cheer=11 chibi_laptop=none.
Prints the detected boxes; check raw/_contact.png before building the HD versions (SKILL.md "Karakter (pemeran)")."""
import os, shutil, sys
import numpy as np
from PIL import Image
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'gufron'))
from defringe import defringe  # noqa: E402

DEFAULT = dict(head_smile=0, head_laugh=1, bust_point=4, bust_arms=5, bust_open=6, bust_think=7,
               chibi_walk=8, chibi_run=9, chibi_cheer=10, chibi_laptop=11)
FOLDER = dict(head='head', bust='bust', chibi='chibi')


def background(a):
    """cream background colour: median of the sheet's border"""
    edge = np.concatenate([a[:4].reshape(-1, 3), a[-4:].reshape(-1, 3), a[:, :4].reshape(-1, 3), a[:, -4:].reshape(-1, 3)])
    return np.median(edge, 0)


def figures(a, bg):
    """bounding boxes (x0, y0, x1, y1) of the figures, sorted into rows"""
    H, W = a.shape[:2]
    fg = np.abs(a.astype(int) - bg).sum(2) > 45
    fg[:, :int(W * 0.296)] = False                        # full-body panel
    fg[:int(H * 0.34), int(W * 0.957):] = False           # palette swatches
    fg = ndimage.binary_closing(fg, iterations=3)
    lab, _ = ndimage.label(fg)
    boxes = [(s[1].start, s[0].start, s[1].stop, s[0].stop) for s in ndimage.find_objects(lab)
             if (s[0].stop - s[0].start) * (s[1].stop - s[1].start) > 8000]
    return sorted(boxes, key=lambda b: (b[1] // (H // 3.4), b[0]))


def cutout(img, bg, tol=54, hole_tol=30, hole_min=150):
    """flood the background in from the crop border, then keep only the biggest figure (drops neighbours' edges).
    Background enclosed by the figure (between the legs, inside a bent arm) goes too when it is big and really cream;
    eye whites and teeth are whiter than the cream (|diff| > hole_tol) and stay."""
    a = np.asarray(img.convert('RGB')).astype(int)
    diff = np.abs(a - bg).sum(2)
    lab, _ = ndimage.label(diff < tol)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    alpha = ~np.isin(lab, list(border))
    lab, n = ndimage.label(alpha, structure=np.ones((3, 3)))
    if n > 1:
        sz = ndimage.sum(alpha, lab, range(1, n + 1))
        alpha = lab == 1 + int(np.argmax(sz))
    alpha = ndimage.binary_fill_holes(alpha)
    lab, n = ndimage.label(alpha & (diff < hole_tol))
    if n:
        sz = ndimage.sum(np.ones_like(diff), lab, range(1, n + 1))
        hole = np.isin(lab, 1 + np.nonzero(sz >= hole_min)[0])
        alpha &= ~ndimage.binary_dilation(hole, iterations=1)
    out = Image.fromarray(np.dstack([a.astype(np.uint8), np.where(alpha, 255, 0).astype(np.uint8)]))
    return out.crop(out.getbbox())


def clean_rim(c, chibi):
    """defringe.py peel (stops at the dark outline). Gufron's cream-floor rule is not used: it eats white soles.
    Chibi: only the sheet's teal floor shadow is removed. Head/bust: the bottom rows are a straight cut through
    the clothes with no outline, so they are not peeled."""
    a = np.asarray(c).copy()
    b = defringe(a.copy(), floor_shadow=False)
    if chibi:
        rgb = a[..., :3].astype(int); H = a.shape[0]
        teal = (rgb[..., 1] > rgb[..., 0] + 12) & (rgb[..., 2] > rgb[..., 0] + 8) & (rgb.min(2) > 110)
        teal[:int(H * 0.82)] = False
        b[ndimage.binary_dilation(teal, iterations=1), 3] = 0
    else:
        k = max(8, int(a.shape[0] * 0.04))
        b[-k:] = a[-k:]
    return Image.fromarray(b)


def main():
    sheet, name = sys.argv[1], sys.argv[2]
    slots = dict(DEFAULT)
    for arg in sys.argv[3:]:
        k, v = arg.split('=')
        slots[k] = None if v == 'none' else int(v)
    im = Image.open(sheet).convert('RGB')
    if im.size != (1536, 1024):
        im = im.resize((1536, 1024), Image.LANCZOS)
    a = np.asarray(im)
    bg = background(a)
    boxes = figures(a, bg)
    root = os.path.join(HERE, name)
    raw = os.path.join(root, 'raw')
    os.makedirs(raw, exist_ok=True)
    os.makedirs(os.path.join(root, 'sheet'), exist_ok=True)
    shutil.copy(sheet, os.path.join(root, 'sheet', 'character_sheet_asli.png'))
    for i, b in enumerate(boxes):
        print(i, b)
    contact = Image.new('RGBA', (2400, 330), (40, 60, 90, 255))
    x = 0
    for slot, idx in slots.items():
        if idx is None:
            continue
        x0, y0, x1, y1 = boxes[idx]
        pad = 6
        c = cutout(im.crop((max(0, x0 - pad), max(0, y0 - pad), min(1536, x1 + pad), min(1024, y1 + pad))), bg)
        c.save(os.path.join(raw, slot + '.png'))
        d = os.path.join(root, FOLDER[slot.split('_')[0]])
        os.makedirs(d, exist_ok=True)
        clean = clean_rim(c, slot.startswith('chibi'))
        clean.save(os.path.join(d, slot + '.png'))
        contact.paste(clean, (x, 10), clean)
        x += clean.width + 10
        print(slot, '<- figure', idx, clean.size)
    x0, y0, x1, y1 = boxes[-1]
    im.crop((x0, y0, x1, y1)).save(os.path.join(raw, 'panel_mic.png'))
    im.crop((0, 0, 452, 1024)).save(os.path.join(raw, 'panel_full.png'))
    contact.save(os.path.join(raw, '_contact.png'))


if __name__ == '__main__':
    main()
