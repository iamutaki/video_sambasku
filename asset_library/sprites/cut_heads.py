"""Cut the two head expressions that cut_sheet.py leaves out: slot 2 = eyes closed / calm, slot 3 = surprised.

    .venv-video/bin/python asset_library/sprites/cut_heads.py NAME SHEET.png [calm=2 shock=3 outlined=1]

Same detection, scaling and cleaning as cut_sheet.py (the sheet is scaled so its busts are BUST_H px tall), but it
writes ONLY sprites/NAME/raw/head_{calm,shock}.png and sprites/NAME/head/head_{calm,shock}.png: the busts, chibi and
the other heads are not touched. The surprised head's "!" marks are separate figures and drop out with the biggest-
figure rule. Then make the HD versions like the other sprites (SKILL.md "Menambah karakter baru" step 3):
asset_library/sprites_hd/bleed.py, upscayl-bin -n digital-art-4x -s 4, into sprites_hd/NAME/head/."""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cut_sheet import BUST_H, background, clean_rim, cutout, figures, note  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    name, sheet = sys.argv[1], sys.argv[2]
    slots = dict(calm=2, shock=3)
    outlined = False                                      # same meaning as in cut_sheet.py
    for arg in sys.argv[3:]:
        k, v = arg.split('=')
        if k == 'outlined':
            outlined = v == '1'
            continue
        slots[k] = int(v)
    im = Image.open(sheet).convert('RGB')
    a = np.asarray(im)
    bg = background(a)
    boxes = figures(a, bg)
    busts = boxes[4:8]
    f = BUST_H / float(np.median([b[3] - b[1] for b in busts]))
    if abs(f - 1) > 0.03:
        im = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
        a = np.asarray(im)
        boxes = figures(a, bg)
    W, H = im.size
    for kind, idx in slots.items():
        x0, y0, x1, y1, lid = boxes[idx]
        pad = 6
        bx = (max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad))
        lab = figures.lab[bx[1]:bx[3], bx[0]:bx[2]]
        other = (lab != 0) & (lab != lid)
        c = cutout(im.crop(bx), bg, False, min(pad, H - y1), other=other, outlined=outlined)
        clean = clean_rim(c, False, outlined)
        if outlined:
            note(os.path.join(HERE, name, 'raw'), 'head_' + kind, bx, clean)
        for sub, img in (('raw', c), ('head', clean)):
            d = os.path.join(HERE, name, sub)
            os.makedirs(d, exist_ok=True)
            img.save(os.path.join(d, 'head_%s.png' % kind))
        print(name, kind, '<- figure', idx, boxes[idx][:4], c.size)


if __name__ == '__main__':
    main()
