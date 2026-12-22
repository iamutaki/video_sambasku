"""Contact sheet of stills (SKILL.md "Cara membaca panduan ini"): one small image instead of opening every frame, for
checking layout, overlap and flow. Open a full frame only for what the sheet cannot show (small text, a marker's exact
spot). qa.contact() does the same for a finished mp4.

    python ../../engine/sheet.py                  # every work/frames/f_*.png
    python ../../engine/sheet.py 6.9 8.3 12       # times, as given to `render_video.py frames`
    python ../../engine/sheet.py --cols 3 --w 360 # bigger tiles (default 4 columns x 270 px)

Run from the episode folder. Writes work/frames/sheet.jpg (one sheet per 16 tiles: sheet.jpg, sheet_2.jpg, ...) and
prints the paths."""
import glob, os, sys
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as C


def _opt(args, name, default):
    if name in args:
        k = args.index(name); v = int(args[k + 1]); del args[k:k + 2]; return v
    return default


def frames(args):
    fd = C.WORK + 'frames/'
    if not args: return sorted(glob.glob(fd + 'f_*.png'))
    out = []
    for a in args:
        p = a if a.endswith('.png') else fd + 'f_%07.2f.png' % float(a)
        if os.path.exists(p): out.append(p)
        else: print('missing:', p)
    return out


def build(paths, cols=4, w=270, per=16):
    h = w * 16 // 9; gap = 6
    font = ImageFont.truetype(C.FD + 'Bold.ttf', max(14, w // 12))
    outs = []
    for s in range(0, len(paths), per):
        chunk = paths[s:s + per]; rows = (len(chunk) + cols - 1) // cols
        sheet = Image.new('RGB', (cols * (w + gap) + gap, rows * (h + gap) + gap), (20, 20, 20))
        d = ImageDraw.Draw(sheet)
        for k, p in enumerate(chunk):
            x = gap + (k % cols) * (w + gap); y = gap + (k // cols) * (h + gap)
            sheet.paste(Image.open(p).convert('RGB').resize((w, h), Image.LANCZOS), (x, y))
            name = os.path.basename(p)[:-4]
            try: label = '%g s' % float(name[2:]) if name.startswith('f_') else name
            except ValueError: label = name
            d.rectangle((x, y, x + d.textlength(label, font=font) + 12, y + font.size + 8), fill=(0, 0, 0))
            d.text((x + 6, y + 3), label, font=font, fill=(255, 214, 0))
        out = C.WORK + 'frames/sheet%s.jpg' % ('' if s == 0 else '_%d' % (s // per + 1))
        sheet.save(out, quality=82); outs.append(out)
    return outs


if __name__ == '__main__':
    a = sys.argv[1:]
    cols = _opt(a, '--cols', 4); w = _opt(a, '--w', 270)
    ps = frames(a)
    if not ps: print('no stills: run `render_video.py frames T ...` first'); sys.exit(1)
    for o in build(ps, cols, w): print(o)
