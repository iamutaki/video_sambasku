"""Blur real people's faces and account names in supplied screenshots / recording frames before they are drawn.

Rules (see SKILL.md "Privasi"): blur ordinary users (profile avatars, user photos, article thumbnails with people);
do NOT blur a creator's own published work that the video credits (album covers, music videos in Karya).

Regions come from $SAMBASKU_INPUT/assets_meta.json, per file, in that file's pixel space:
  "blur": [{"box": [x0, y0, x1, y1], "shape": "circle" | "rect", "t": [t0, t1]}]   (t only for videos)
Face detection (YuNet) only SUGGESTS boxes: `python3 privacy.py` prints faces not covered by a region yet. It is not
applied automatically because it also fires on cartoon faces (mascots, illustrations) that must stay visible.
Recording frames are 589 px wide (the extracted frames in WORK/vid), so video boxes use that space.
The repo is PUBLIC: before input images are committed (and before collect_assets.py copies them into asset_library),
`privacy.py burn` writes the blur into the files themselves; the untouched original goes to WORK/vid_raw/ (not tracked,
**/work/vid*/ in .gitignore) and later burns start again from it, so running it twice never blurs twice.
usage: python3 privacy.py            prints the regions per file and writes WORK/frames/privacy_<file>.png previews
       python3 privacy.py burn       blur burned into input images that have regions (original kept in WORK/vid_raw/)"""
import os, sys, json, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import config as C

_META = None


def meta():
    global _META
    if _META is None:
        p = C.IN + 'assets_meta.json'
        _META = json.load(open(p)) if os.path.exists(p) else {}
    return _META


MODEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'models',
                     'face_detection_yunet_2023mar.onnx')     # OpenCV Zoo YuNet, MIT licence


def faces(img, score=0.6):
    """YuNet face boxes, padded; run at 2x so small avatars are found. Empty if cv2 or the model is missing"""
    try:
        import cv2
    except ImportError:
        return []
    if not os.path.exists(MODEL): return []
    a = np.asarray(img.convert('RGB').resize((img.width * 2, img.height * 2), Image.BICUBIC))[:, :, ::-1].copy()
    det = cv2.FaceDetectorYN.create(MODEL, '', (a.shape[1], a.shape[0]), score, 0.3, 5000)
    _, found = det.detect(a)
    out = []
    for f in (found if found is not None else []):
        x, y, w, h = [v / 2 for v in f[:4]]; p = max(w, h) * 0.35
        out.append({'box': [int(x - p), int(y - p), int(x + w + p), int(y + h + p)], 'shape': 'rect', 'auto': True})
    return out


def regions(name, img=None, t=None):
    m = meta().get(name, {})
    rs = [r for r in m.get('blur', []) if t is None or 't' not in r or r['t'][0] <= t <= r['t'][1]]
    return rs


def uncovered(name, img):
    """detected faces whose centre is not inside any configured region"""
    rs = regions(name)
    inside = lambda c, b: b[0] <= c[0] <= b[2] and b[1] <= c[1] <= b[3]
    return [f['box'] for f in faces(img)
            if not any(inside(((f['box'][0] + f['box'][2]) / 2, (f['box'][1] + f['box'][3]) / 2), r['box']) for r in rs)]


def apply(img, name, t=None):
    rs = regions(name, img, t)
    if not rs: return img
    img = img.convert('RGB').copy()
    for r in rs:
        x0, y0, x1, y1 = [int(v) for v in r['box']]
        x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(img.width, x1), min(img.height, y1)
        if x1 - x0 < 4 or y1 - y0 < 4: continue
        crop = img.crop((x0, y0, x1, y1))
        k = max(6, (x1 - x0) // 8)                       # pixelate then soften: unrecognisable, still reads as "a photo"
        small = crop.resize((max(1, crop.width // k), max(1, crop.height // k)), Image.BILINEAR)
        bl = small.resize(crop.size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(k * 0.6))
        mask = Image.new('L', crop.size, 0); d = ImageDraw.Draw(mask)
        if r.get('shape') == 'circle': d.ellipse((0, 0, crop.width - 1, crop.height - 1), fill=255)
        else: d.rectangle((0, 0, crop.width - 1, crop.height - 1), fill=255)
        img.paste(bl, (x0, y0), mask.filter(ImageFilter.GaussianBlur(1.5)))
    return img


def video_name():
    vs = [f for f in C.listing() if f.lower().endswith(('.mp4', '.mov', '.m4v', '.webm'))]
    return vs[0] if vs else ''


def burn():
    """write the blur into every input image with regions; the original is kept once in WORK/vid_raw/<file>"""
    raw = C.WORK + 'vid_raw/'; n = 0
    for f in C.listing():
        if not f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')) or not regions(f): continue
        os.makedirs(raw, exist_ok=True)
        if not os.path.exists(raw + f): shutil.copy2(C.IN + f, raw + f)
        im = apply(Image.open(raw + f).convert('RGB'), f)
        im.save(C.IN + f, **({'quality': 92} if f.lower().endswith(('.jpg', '.jpeg')) else {})); n += 1
        print('burned', f, len(regions(f)), 'regions (original:', raw + f + ')')
    print(n, 'file(s) burned; commit these, never the copies in', raw)


if __name__ == '__main__' and sys.argv[1:2] == ['burn']:
    burn()
elif __name__ == '__main__':
    os.makedirs(C.WORK + 'frames', exist_ok=True)
    for f in C.listing():
        if not f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')): continue
        im = Image.open(C.IN + f).convert('RGB'); rs = regions(f, im)
        print(f, len(rs), 'regions blurred')
        for b in uncovered(f, im): print('   check: face-like area not blurred', b, '(add it to assets_meta.json if it is a real person)')
        if rs: apply(im, f).save(C.WORK + 'frames/privacy_' + os.path.splitext(f)[0] + '.png')
