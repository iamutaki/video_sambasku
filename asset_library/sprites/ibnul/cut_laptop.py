"""Ibnul's chibi_laptop: his sheet (since 2026-12-24) has no sitting chibi, only the studio panel. This cuts him and his
laptop out of raw/panel_mic.png (written by cut_sheet.py), without the chair, the microphone, the desk and the wall.

    .venv-video/bin/python asset_library/sprites/ibnul/cut_laptop.py

He ends at the desk line, so the sprite is a half figure: stand it on a table, a card or the edge of a window.
The smooth edges and the final files come from sprites_hd/matte_sheet.py, like the other poses."""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from cut_sheet import open_gaps  # noqa: E402

# panel px. Exact along the chair (left), the desk (bottom) and the laptop; generous where the teal wall is behind him
POLY = [(35, 177), (36.5, 182), (37.3, 190), (37.3, 199), (38.5, 203), (38, 210), (34, 220), (30.5, 230), (27, 240), (23.7, 250),
        (23, 257), (25, 260.5), (30.5, 262), (30.5, 270), (31, 275), (33.5, 279), (37, 281.5), (75, 281.2), (90, 280.5),
        (105, 279.7), (118, 279.5), (119, 283), (121, 284.8), (172, 285.6), (255, 284.6), (260.5, 282), (264, 276),
        (266.5, 268), (270.2, 258), (276, 243), (282, 227), (281, 221), (277, 219.8), (238, 219.8), (233, 206.5), (237, 195), (237, 184),
        (231, 170), (229.5, 164), (239, 157), (245, 145), (247, 130), (247, 8), (60, 8), (60, 125), (28, 150)]
S = 8


def main():
    im = Image.open(os.path.join(HERE, 'raw', 'panel_mic.png')).convert('RGB')
    a = np.asarray(im).astype(int)
    m = Image.new('L', (im.width * S, im.height * S), 0)
    ImageDraw.Draw(m).polygon([((x + 0.0) * S, (y + 0.0) * S) for x, y in POLY], fill=255)
    alpha = np.asarray(m.resize(im.size, Image.BOX)) > 127
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mn, ch = a.min(2), a.max(2) - a.min(2)
    wall = (g > r + 8) & (b > r + 5) & (mn > 60)
    lab, n = ndimage.label(wall & alpha)
    wall = np.isin(lab, [i for i in range(1, n + 1) if (lab == i).sum() >= 12])
    xx, yy = np.meshgrid(np.arange(im.width), np.arange(im.height))
    wall |= (mn > 170) & (ch < 50) & ((xx < 95) | (xx > 222)) & (yy < 215)      # slivers between the outer hair strands
    for _ in range(4):                                    # the pale rim the panel draws round the dark outline
        wall |= ndimage.binary_dilation(wall) & (mn > 105) & (ch < 60)
    alpha &= ~wall
    free = np.zeros_like(alpha); free[:215, :95] = free[:125, :112] = free[:200, 222:] = True       # hair only, not the laptop
    alpha = np.where(free, open_gaps(a, alpha, False), alpha)
    lab, n = ndimage.label(alpha, structure=np.ones((3, 3)))
    alpha = lab == 1 + int(np.argmax(ndimage.sum(alpha, lab, range(1, n + 1))))
    glint = np.zeros_like(alpha); glint[259:267, 173:180] = True                 # a stray white dot by the hand
    a[glint & (mn > 60) & (ch < 50) & (xx + (yy - 263) * 0.35 < 179)] = (30, 22, 20)
    out = np.dstack([a.astype(np.uint8), np.where(alpha, 255, 0).astype(np.uint8)])
    raw = Image.fromarray(out)
    x0, y0, x1, y1 = raw.getbbox()
    raw = raw.crop((x0, y0, x1, y1))
    d = os.path.join(HERE, 'raw')
    raw.save(os.path.join(d, 'chibi_laptop.png'))
    raw.getchannel('A').save(os.path.join(d, 'chibi_laptop_mask.png'))
    m.crop((x0 * S, y0 * S, x1 * S, y1 * S)).resize((raw.width * 4, raw.height * 4), Image.BOX).save(
        os.path.join(d, 'chibi_laptop_clip.png'))
    big = np.kron(glint & (xx + (yy - 263) * 0.35 < 179), np.ones((4, 4))) > 0
    Image.fromarray((big[y0 * 4:y1 * 4, x0 * 4:x1 * 4] * 255).astype(np.uint8)).save(os.path.join(d, 'chibi_laptop_ink.png'))
    boxes = json.load(open(os.path.join(d, '_boxes.json')))
    px, py = boxes['panel_mic'][:2]
    boxes['chibi_laptop'] = [px + x0, py + y0, raw.width, raw.height]
    json.dump(boxes, open(os.path.join(d, '_boxes.json'), 'w'), indent=1)
    print('chibi_laptop', raw.size)


if __name__ == '__main__':
    main()
