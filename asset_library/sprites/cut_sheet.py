"""Cut a SambasKu character sheet (1536x1024, cream background, same layout as Ibnul's sheet) into sprites.

    .venv-video/bin/python asset_library/sprites/cut_sheet.py SHEET.png NAME [slot=index ...]

Finds every figure on the sheet (anything that is not the cream background, the full-body panel on the left and the
palette on the right excluded), numbers them row by row, left to right, and saves them as
asset_library/sprites/NAME/raw/<slot>.png, then copies them to bust/, head/, chibi/ and peels the cream rim with
gufron/defringe.py. Any sheet size works: it is scaled (aspect kept) so the busts come out BUST_H px tall, like
Ibnul's. Default slots follow the usual sheet layout:

    row 1 (heads):  0 smile, 1 laugh, 2, 3        row 2 (busts): 4 point, 5 arms, 6 open, 7 think
    row 3 (chibi):  8 walk, 9 run, 10 cheer, 11 laptop (if the sheet has one), last = laptop scene panel

Override with slot=index, e.g. head_laugh=2 chibi_run=10 chibi_cheer=11 chibi_laptop=none; panel_x=PX (sheet px)
masks the full-body panel when it touches the first bust; outlined=1 = every figure has a dark outline all round, also
along the bottom, and long hair (Ibnul's sheet since 2026-12-24): the bottom edge is cleaned like the sides, the
cream gaps between the hair strands are opened (never inside the face: eye whites and teeth stay), and the place of
every sprite is noted for sprites_hd/matte_sheet.py, which makes the final smooth edges.
Prints the detected boxes; check raw/_contact.png before building the HD versions (SKILL.md "Karakter (pemeran)")."""
import json, os, shutil, sys
import numpy as np
from PIL import Image
from scipy import ndimage
from scipy.spatial import ConvexHull

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'gufron'))
from defringe import defringe  # noqa: E402

BUST_H = 320          # bust height of Ibnul's sprites: every sheet is scaled so its busts come out this tall
DEFAULT = dict(head_smile=0, head_laugh=1, bust_point=4, bust_arms=5, bust_open=6, bust_think=7,
               chibi_walk=8, chibi_run=9, chibi_cheer=10, chibi_laptop=11)
FOLDER = dict(head='head', bust='bust', chibi='chibi')


def background(a):
    """cream background colour: median of the sheet's border"""
    edge = np.concatenate([a[:4].reshape(-1, 3), a[-4:].reshape(-1, 3), a[:, :4].reshape(-1, 3), a[:, -4:].reshape(-1, 3)])
    return np.median(edge, 0)


def figures(a, bg, panel_x=None, close=1):
    """bounding boxes (x0, y0, x1, y1) of the figures, sorted into rows (a new row starts where a box begins below
    the previous row's middle). The full-body panel (the tall box from the left edge) and the palette swatches
    (narrow column) are left out; panel_x masks everything left of it when the panel touches a figure. close = gap
    (px) bridged inside one figure: small, so a hand reaching towards the next figure does not merge the two."""
    H, W = a.shape[:2]
    fg = np.abs(a.astype(int) - bg).sum(2) > 45
    if panel_x:
        fg[:, :panel_x] = False
    if close:
        fg = ndimage.binary_closing(fg, iterations=close)
    lab, _ = ndimage.label(fg)
    boxes = [(s[1].start, s[0].start, s[1].stop, s[0].stop, i + 1) for i, s in enumerate(ndimage.find_objects(lab))
             if (s[0].stop - s[0].start) * (s[1].stop - s[1].start) > 0.004 * W * H]
    boxes = [b for b in boxes if b[0] > 0.03 * W and b[2] - b[0] > 0.05 * W]
    figures.lab = lab                                     # label map: cut() drops pixels of every other figure
    boxes.sort(key=lambda b: b[1])
    rows, cur = [], []
    for b in boxes:
        if cur and b[1] > (cur[0][1] + cur[0][3]) / 2:
            rows.append(cur); cur = []
        cur.append(b)
    rows.append(cur)
    return [b for r in rows for b in sorted(r)]


def face_area(a, alpha):
    """(hull of the face, pixels near skin): the biggest skin area in the upper half is the face; arms and hands count
    as skin too. Eye whites, teeth and skin highlights are nearly the sheet's cream, so nothing in here is cleaned"""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    skin = alpha & (r > 215) & (r - b > 60) & (r - b < 150) & (g > 150)
    top = skin.copy()
    top[int(a.shape[0] * 0.62):] = False
    lab, n = ndimage.label(top)
    face = np.zeros(alpha.shape, bool)
    if n:
        ys, xs = np.nonzero(lab == 1 + int(np.argmax(ndimage.sum(top, lab, range(1, n + 1)))))
        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
        hull = ConvexHull(np.c_[xs, ys]).equations
        face = np.all(hull[:, :2] @ np.stack([xx.ravel(), yy.ravel()]) + hull[:, 2:3] <= 1.5, 0).reshape(alpha.shape)
    lab, n = ndimage.label(skin)
    big = np.isin(lab, [i for i in range(1, n + 1) if (lab == i).sum() >= 150])
    return face, ndimage.binary_dilation(big, iterations=4)


def open_gaps(a, alpha, chibi, least=3):
    """cream background enclosed by long hair -> transparent, down to slits one or two px wide (Tuan, 2026-12-24:
    leftover white between the strands). Returns alpha; the edge itself and the pale rim light on the strands are done
    on the upscaled sheet (sprites_hd/matte_sheet.py). Chibi: only the hair, above the trousers and the white soles"""
    face, _ = face_area(a, alpha)
    mn = a.min(2); ch = a.max(2) - mn; H = a.shape[0]
    hair = alpha & ~face
    if chibi:
        hair[int(H * 0.62):] = False
    lab, n = ndimage.label(hair & (mn > 195) & (ch < 55), structure=np.ones((3, 3)))
    gap = np.isin(lab, [i for i in range(1, n + 1) if (lab == i).sum() >= least])
    for _ in range(4):                                    # the half-light pixels between the gap and the dark outline
        gap |= ndimage.binary_dilation(gap) & hair & (mn > 125) & (ch < 75)
    lab, n = ndimage.label(gap, structure=np.ones((3, 3)))
    for i in range(1, n + 1):                             # a real gap has the dark outline on every side; a highlight on
        c = lab == i                                      # a strand has it on one side: that one stays
        ring = ndimage.binary_dilation(c, iterations=2, structure=np.ones((3, 3))) & ~c & alpha
        if ring.any() and (mn[ring] < 70).mean() < 0.7:         # Ibnul: gaps 0.73 to 0.95, highlight 0.65
            gap &= ~c
    return alpha & ~gap


def cutout(img, bg, chibi, pad, other=None, tol=54, hole_tol=30, hole_min=150, outlined=False):
    """flood the background in from the crop border, then keep only the biggest figure (drops neighbours' edges).
    Head/bust: the figure ends in a straight cut through the clothes, often without an outline; a cream shirt (Arman)
    would let the flood in from below, so the bottom rows are walled off between the outermost figure pixels.
    Chibi: background enclosed by the figure (between the legs) goes too when it is big and really cream (busts keep
    theirs: cream-coloured teeth in pixel art would go with it)."""
    a = np.asarray(img.convert('RGB')).astype(int)
    diff = np.abs(a - bg).sum(2)
    cand = diff < tol
    if other is not None:                                 # a neighbour's hand / the panel's edge inside the crop box
        cand |= other
    if not chibi and not outlined:
        y1 = a.shape[0] - pad
        for y in range(max(0, y1 - 3), y1):
            xs = np.nonzero(~cand[y])[0]
            if len(xs):
                cand[y, xs.min():xs.max() + 1] = False
    lab, _ = ndimage.label(cand)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    alpha = ~np.isin(lab, list(border))
    if other is not None:
        alpha &= ~other
    lab, n = ndimage.label(alpha, structure=np.ones((3, 3)))
    if n > 1:
        sz = ndimage.sum(alpha, lab, range(1, n + 1))
        alpha = lab == 1 + int(np.argmax(sz))
    alpha = ndimage.binary_fill_holes(alpha)
    lab, n = ndimage.label(alpha & (diff < hole_tol))
    if n and chibi:
        sz = ndimage.sum(np.ones_like(diff), lab, range(1, n + 1))
        hole = np.isin(lab, 1 + np.nonzero(sz >= hole_min)[0])
        alpha &= ~ndimage.binary_dilation(hole, iterations=1)
    if outlined:
        alpha = open_gaps(a, alpha, chibi)
    out = Image.fromarray(np.dstack([a.astype(np.uint8), np.where(alpha, 255, 0).astype(np.uint8)]))
    box = out.getbbox()
    cutout.at = box[:2]                                   # where the sprite sits inside the crop
    return out.crop(box)


def clean_rim(c, chibi, outlined=False):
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
    elif not outlined:
        k = max(8, int(a.shape[0] * 0.04))
        b[-k:] = a[-k:]
    return Image.fromarray(b)


def note(raw, slot, bx, clean, size=None):
    """for sprites_hd/matte_sheet.py: the sprite's place on the sheet (raw/_boxes.json) and its mask"""
    f = os.path.join(raw, '_boxes.json')
    d = json.load(open(f)) if os.path.exists(f) else {}
    d[slot] = [int(bx[0] + cutout.at[0]), int(bx[1] + cutout.at[1]), *map(int, size or clean.size)]
    json.dump(d, open(f, 'w'), indent=1)
    if clean:
        clean.getchannel('A').save(os.path.join(raw, slot + '_mask.png'))


def main():
    sheet, name = sys.argv[1], sys.argv[2]
    slots = dict(DEFAULT)
    panel_x = None
    outlined = False
    for arg in sys.argv[3:]:
        k, v = arg.split('=')
        if k == 'outlined':
            outlined = v == '1'
            continue
        if k == 'panel_x':
            panel_x = int(v)
            continue
        slots[k] = None if v == 'none' else int(v)
    im = Image.open(sheet).convert('RGB')
    a = np.asarray(im); bg = background(a)
    busts = figures(a, bg, panel_x)[slots['bust_point']:slots['bust_point'] + 4]
    f = BUST_H / float(np.median([b[3] - b[1] for b in busts]))
    if abs(f - 1) > 0.03:                                 # keep the aspect ratio: no squashed sheets
        im = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
        panel_x = round(panel_x * f) if panel_x else None
    W, H = im.size
    print('sheet', Image.open(sheet).size, 'scaled x%.3f ->' % f, (W, H))
    a = np.asarray(im)
    boxes = figures(a, bg, panel_x)
    panelish = np.zeros(a.shape[:2], bool)                # the panel's edge just right of panel_x: its pale sky /
    if panel_x:                                           # white house colours (skin and dark clothes stay)
        b_ = a[:, panel_x:panel_x + 14].astype(int); r_, g_, bb = b_[..., 0], b_[..., 1], b_[..., 2]
        mn = b_.min(2); ch = b_.max(2) - mn
        pale_teal = (r_ < 190) & (bb > r_ + 30) & (b_.sum(2) > 420)
        pale = (mn > 170) & (ch < 60)
        panelish[:, panel_x:panel_x + 14] = pale_teal | pale
        panelish[:, :panel_x] = True                      # the panel itself (crop boxes are padded)
    root = os.path.join(HERE, name)
    raw = os.path.join(root, 'raw')
    os.makedirs(raw, exist_ok=True)
    os.makedirs(os.path.join(root, 'sheet'), exist_ok=True)
    shutil.copy(sheet, os.path.join(root, 'sheet', 'character_sheet_asli' + os.path.splitext(sheet)[1]))
    for i, b in enumerate(boxes):
        print(i, b)
    contact = Image.new('RGBA', (2600, 380), (40, 60, 90, 255))
    x = 0
    for slot, idx in slots.items():
        if idx is None:
            continue
        x0, y0, x1, y1, lid = boxes[idx]
        pad = 6
        bx = (max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad))
        lab = figures.lab[bx[1]:bx[3], bx[0]:bx[2]]
        other = ((lab != 0) & (lab != lid)) | panelish[bx[1]:bx[3], bx[0]:bx[2]]
        c = cutout(im.crop(bx), bg, slot.startswith('chibi'), min(pad, H - y1), other=other,
                   outlined=outlined)
        c.save(os.path.join(raw, slot + '.png'))
        d = os.path.join(root, FOLDER[slot.split('_')[0]])
        os.makedirs(d, exist_ok=True)
        clean = clean_rim(c, slot.startswith('chibi'), outlined)
        clean.save(os.path.join(d, slot + '.png'))
        if outlined:
            note(raw, slot, bx, clean)
        contact.paste(clean, (x, 10), clean)
        x += clean.width + 10
        print(slot, '<- figure', idx, clean.size)
    x0, y0, x1, y1, _ = boxes[-1]
    im.crop((x0, y0, x1, y1)).save(os.path.join(raw, 'panel_mic.png'))
    if outlined:
        cutout.at = (0, 0)
        note(raw, 'panel_mic', (x0, y0), None, (x1 - x0, y1 - y0))
    im.crop((0, 0, panel_x or boxes[0][0] - 4, H)).save(os.path.join(raw, 'panel_full.png'))
    contact.save(os.path.join(raw, '_contact.png'))


if __name__ == '__main__':
    main()
