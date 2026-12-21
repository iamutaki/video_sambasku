"""Exact source coordinates for indicators (highlight boxes, taps, rings, arrows, loupes): OCR, never eyeballing.

Every indicator in a scene is written in SOURCE pixels of the screenshot / recording frame it points at. Do not read
those numbers off a picture with vision (it is often 30-200 px off, worse on small text): get them here.

Run from the episode folder (videos/NN_slug/):
  python ../../engine/locate.py SRC                      every text line: rect, centre, container box
                                                         + sheet work/frames/locate_<src>.png (numbered boxes, 50 px ruler)
  python ../../engine/locate.py SRC "Kirim usulan" ...   best match per query, printed ready to paste:
                                                         hl (x0,y0,x1,y1) = enclosing UI box, tap (x,y) = its centre
  python ../../engine/locate.py check SRC --rect 8,772,376,816 --tap 192,794 [--loupe 12,292,260,330]
                                                         reads back the text under each rect / tap and draws them as the
                                                         renderer will: work/frames/check_<src>.png
  python ../../engine/locate.py grid SRC                 50 px ruler only (for icons without text), then confirm with check

SRC: a file (input/x.png), an input role (config.ROLES, e.g. home), or a recording frame `vid@48.6` (work/vid at 48.6 s,
the same frame vframe(48.6) shows; another VIDS key works the same: `vid2@3.0`).

In scenes (scene_kit.py), no numbers at all for text targets:
  ui('vid@48.6','Kirim usulan')            -> (x0,y0,x1,y1) enclosing box   (mode='text' tight text, 'row' full width)
  tap_at('vid@48.6','Kirim usulan')        -> (x,y) centre of that box
Results are cached in work/locate_cache.json; a query that is not on the screen stops the render with the nearest
candidates (a wrong indicator is worse than none).
"""
import os, sys, re, json, subprocess, difflib, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as C

UP = 3                     # OCR on a 3x upscale: recordings are ~384 px wide, UI text ~11 px high
MIN_CONF = 45
CACHE = C.WORK + 'locate_cache.json'
_MEM = {}


# ------------------------------------------------------------------ sources
def resolve(spec):
    """spec -> (path, PIL RGB image). 'vid@48.6' = frame of work/vid at 48.6 s (30 fps, f%05d.jpg like vframe)."""
    if isinstance(spec, str) and '@' in spec and not os.path.exists(spec):
        d, t = spec.split('@', 1); t = float(t); fd = C.WORK + d
        if not os.path.isdir(fd): raise SystemExit("locate: %s missing (run vidmap.py on the recording first)" % fd)
        n = len([f for f in os.listdir(fd) if f.endswith('.jpg')])
        i = int(max(0.0, min(t, (n - 1) / 30)) * 30) + 1
        p = os.path.join(fd, 'f%05d.jpg' % i)
    elif os.path.exists(spec):
        p = spec
    elif spec in C.ROLES:
        p = C.find(spec)
        if p is None: raise SystemExit("locate: no input file for role '%s' (keywords %s)" % (spec, C.ROLES[spec]))
    else:
        raise SystemExit("locate: '%s' is not a file, an input role or <vid>@<seconds>" % spec)
    return p, Image.open(p).convert('RGB')


def _key(path):
    st = os.stat(path); return '%s|%d|%d' % (os.path.abspath(path), st.st_size, int(st.st_mtime))


# ------------------------------------------------------------------ OCR
def ocr(img):
    """-> list of lines {text, rect, words:[(text, rect)]} in source px (tesseract, Indonesian + English)"""
    g = img.convert('L').resize((img.width * UP, img.height * UP), Image.LANCZOS)
    a = np.asarray(g); found = []
    # both polarities: dark UI has light text, but its buttons/chips can be light with dark text (and the reverse)
    # and two page modes: 11 (sparse labels) misses some buttons that 3 (blocks) reads, and the reverse
    runs = []
    for k, arr in enumerate((a, 255 - a)):
        tmp = C.WORK + '.locate_ocr%d_%d.png' % (k, os.getpid()); Image.fromarray(arr).save(tmp)
        for psm in ('11', '3'):
            runs.append(subprocess.run(['tesseract', tmp, '-', '-l', 'ind+eng', '--psm', psm, 'tsv'],
                                       capture_output=True, text=True).stdout)
        os.remove(tmp)
    for out in runs:
        for row in out.splitlines()[1:]:
            c = row.split('\t')
            if len(c) < 12 or not c[11].strip() or float(c[10]) < MIN_CONF: continue
            x, y, w, h = (int(v) / UP for v in c[6:10])
            found.append((float(c[10]), c[11].strip(), (x, y, x + w, y + h)))
    words = []                                                    # one word per place: the more confident reading
    for conf, t, r in sorted(found, reverse=True):
        if all(_iou(r, q) < 0.4 for _, q in words): words.append((t, r))
    # group into lines: same baseline band, horizontal gap < 1.6 x text height
    words.sort(key=lambda w: (round((w[1][1] + w[1][3]) / 2), w[1][0]))
    lines = []
    for t, r in sorted(words, key=lambda w: w[1][0]):
        cy, h = (r[1] + r[3]) / 2, r[3] - r[1]
        for L in lines:
            lr = L['rect']; lh = lr[3] - lr[1]
            if abs((lr[1] + lr[3]) / 2 - cy) < 0.45 * max(h, lh) and 0 <= r[0] - lr[2] < 1.6 * max(h, lh):
                L['words'].append((t, r)); L['rect'] = (lr[0], min(lr[1], r[1]), r[2], max(lr[3], r[3])); break
        else:
            lines.append({'words': [(t, r)], 'rect': r})
    for L in lines:
        L['text'] = ' '.join(t for t, _ in L['words'])
        L['rect'] = tuple(int(round(v)) for v in L['rect'])
    lines.sort(key=lambda L: (L['rect'][1], L['rect'][0]))
    return lines


def _iou(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0])); iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    i = ix * iy; u = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i
    return i / u if u > 0 else 0.0


def _norm(s): return re.sub(r'[^0-9a-z]+', ' ', s.lower()).strip()


def matches(lines, query, min_score=0.8):
    """every place `query` appears: [(score, rect, text)] best first. A run that is the whole line beats the same words
    inside a longer sentence ('Usulkan' the button, not '... atau usulkan nomor ...')."""
    q = _norm(query); nq = len(q.split()); out = []
    for L in lines:
        ws = L['words']; best = None
        for i in range(len(ws)):
            for j in range(i + 1, min(len(ws), i + nq + 2) + 1):
                txt = ' '.join(t for t, _ in ws[i:j])
                sc = difflib.SequenceMatcher(None, q, _norm(txt)).ratio() - 0.03 * (len(ws) - (j - i))
                if best is None or sc > best[0]:
                    r = (ws[i][1][0], min(w[1][1] for w in ws[i:j]), ws[j - 1][1][2], max(w[1][3] for w in ws[i:j]))
                    best = (sc, tuple(int(round(v)) for v in r), txt)
        if best and best[0] >= min_score - 0.3: out.append(best)
    out.sort(key=lambda m: -m[0])
    return out


def match(lines, query):
    """best (score, rect, text) for query; (0, None, '') when nothing comes close"""
    m = matches(lines, query); return m[0] if m else (0.0, None, '')


# ------------------------------------------------------------------ the UI box around a text
def container(img, rect, max_grow=6.0):
    """smallest bordered/filled UI box (field, button, chip, list tile) that encloses rect; None if there is none"""
    import cv2
    a = np.asarray(img.convert('L')).astype(np.uint8)
    e = cv2.Canny(a, 30, 90); e = cv2.dilate(e, np.ones((3, 3), np.uint8))
    cs, _ = cv2.findContours(e, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    x0, y0, x1, y1 = rect; th = y1 - y0; W_, H_ = img.size; best = None
    for c in cs:
        x, y, w, h = cv2.boundingRect(c)
        if not (x <= x0 - 2 and y <= y0 - 2 and x + w >= x1 + 2 and y + h >= y1 + 2): continue
        if h > max(th * max_grow, th + 70) or w > W_ * 0.995 or h > H_ * 0.5: continue
        if best is None or w * h < best[2] * best[3]: best = (x, y, w, h)
    if best is None: return None
    x, y, w, h = best; return (x, y, x + w, y + h)


def below(img, rect, gap=24):
    """the UI box right under a label (an input field under 'Nomor telepon 1'): top within gap px of the label's
    bottom, overlapping it horizontally, at least as wide as the label"""
    import cv2
    a = np.asarray(img.convert('L')).astype(np.uint8)
    e = cv2.dilate(cv2.Canny(a, 20, 60), np.ones((3, 3), np.uint8))
    cs, _ = cv2.findContours(e, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    x0, y0, x1, y1 = rect; best = None
    for c in cs:
        x, y, w, h = cv2.boundingRect(c)
        if not (y1 - 2 <= y <= y1 + gap and x <= x1 and x + w >= x0 and w >= (x1 - x0) and 14 <= h <= 220): continue
        if w > img.size[0] * 0.995: continue
        k = (y - y1, -w)
        if best is None or k < best[0]: best = (k, (x, y, x + w, y + h))
    return best[1] if best else None


def pick(img, rect, mode='box', pad=6, src=False):
    """indicator rect for a text rect. mode: box = the UI element around it (field, button, chip; falls back to
    text + pad), below = the field under this label, row = full-width row, text = text + pad.
    src=True also returns where it came from ('box', 'below', 'row', 'text', or 'text (no box)')."""
    x0, y0, x1, y1 = rect; W_ = img.size[0]; tx = (max(0, x0 - pad), max(0, y0 - pad), min(W_, x1 + pad), y1 + pad)
    if mode == 'text': r, how = tx, 'text'
    elif mode == 'row': r, how = (8, max(0, y0 - 2 * pad - 4), W_ - 8, y1 + 2 * pad + 4), 'row'
    elif mode == 'below':
        b = below(img, rect)
        if b is None: raise SystemExit('locate: no box under the label at %s (use locate.py grid + check)' % (rect,))
        r, how = b, 'below'
    else:
        b = container(img, rect); r, how = (b, 'box') if b else (tx, 'text (no box)')
    return (r, how) if src else r


# ------------------------------------------------------------------ cached lookup used by the scenes
def _load():
    if not _MEM and os.path.exists(CACHE):
        try: _MEM.update(json.load(open(CACHE)))
        except ValueError: pass
    return _MEM


def find(spec, query, mode='box', pad=6, nth=None, min_score=0.8):
    """(x0,y0,x1,y1) in source px of the UI element showing `query` on `spec`; SystemExit if it is not there.
    The text appears more than once with the same score: pass nth (0 = top-most) or the render stops."""
    path, img = resolve(spec); mem = _load()
    k = hashlib.md5(('%s|%s|%s|%d|%s' % (_key(path), query, mode, pad, nth)).encode()).hexdigest()
    if k in mem: return tuple(mem[k])
    lines = ocr(img); ms = [m for m in matches(lines, query) if m[0] >= min_score]
    top = [m for m in ms if m[0] >= ms[0][0] - 0.02] if ms else []
    if len(top) > 1 and nth is None:
        raise SystemExit("locate: '%s' appears %d times on %s: %s. Pass nth=0..%d (top to bottom)."
                         % (query, len(top), spec, [m[1] for m in top], len(top) - 1))
    if top: top.sort(key=lambda m: (m[1][1], m[1][0]))
    s, r, txt = top[nth or 0] if top else match(lines, query)
    if r is None or s < min_score:
        near = sorted(((difflib.SequenceMatcher(None, _norm(query), _norm(L['text'])).ratio(), L['text'], L['rect'])
                       for L in lines), reverse=True)[:5]
        raise SystemExit("locate: '%s' not found on %s (best %.2f '%s'). Nearest lines:\n%s\nUse the exact on-screen "
                         "text, another frame, or locate.py grid + check for a non-text target."
                         % (query, spec, s, txt, '\n'.join('  %.2f %r %s' % n for n in near)))
    box = pick(img, r, mode, pad)
    mem[k] = list(box); tmp = CACHE + '.%d' % os.getpid()
    json.dump(mem, open(tmp, 'w')); os.replace(tmp, CACHE)
    return box


def centre(r): return (int(round((r[0] + r[2]) / 2)), int(round((r[1] + r[3]) / 2)))


# ------------------------------------------------------------------ sheets
GOLD = (214, 168, 46)


def _font(sz):
    try: return ImageFont.truetype(C.FD + 'Medium.ttf', sz)
    except OSError: return ImageFont.load_default()


def _sheet(img, scale):
    im = img.resize((int(img.width * scale), int(img.height * scale)), Image.LANCZOS).convert('RGBA')
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f = _font(max(11, int(5 * scale)))
    for x in range(0, img.width, 50):
        d.line((x * scale, 0, x * scale, im.height), fill=(255, 0, 160, 70 if x % 100 else 130), width=1)
        if x % 100 == 0: d.text((x * scale + 2, 2), str(x), font=f, fill=(255, 0, 160, 255))
    for y in range(0, img.height, 50):
        d.line((0, y * scale, im.width, y * scale), fill=(255, 0, 160, 70 if y % 100 else 130), width=1)
        if y % 100 == 0: d.text((2, y * scale + 2), str(y), font=f, fill=(255, 0, 160, 255))
    im.alpha_composite(ov); return im


def _scale(img): return max(1.0, min(3.0, 1400 / img.height))


def _out(spec, kind):
    os.makedirs(C.WORK + 'frames', exist_ok=True)
    return C.WORK + 'frames/%s_%s.png' % (kind, re.sub(r'[^0-9A-Za-z.@_-]+', '_', os.path.basename(str(spec))))


def text_under(lines, rect):
    x0, y0, x1, y1 = rect
    ws = [t for L in lines for t, r in L['words'] if r[0] >= x0 - 2 and r[2] <= x1 + 2 and r[1] >= y0 - 2 and r[3] <= y1 + 2]
    return ' '.join(ws)


def cmd_list(spec, queries):
    path, img = resolve(spec); lines = ocr(img); s = _scale(img)
    print('%s  (%s, %dx%d source px)' % (spec, os.path.relpath(path), img.width, img.height))
    if queries:
        for q in queries:
            ms = [m for m in matches(lines, q) if m[0] >= 0.8]
            if not ms:
                sc, r, txt = match(lines, q); print('  %-26r NOT FOUND (best %.2f %r)' % (q, sc, txt)); continue
            for n, (sc, r, txt) in enumerate(sorted(ms, key=lambda m: (m[1][1], m[1][0]))):
                b, how = pick(img, r, src=True)
                print('  %-26r %stext %s  hl %s [%s]  tap %s  (%.2f %r)'
                      % (q, ('nth=%d ' % n) if len(ms) > 1 else '', r, b, how, centre(b), sc, txt))
                try: print('  %-26s below-label field %s' % ('', pick(img, r, 'below')))
                except SystemExit: pass
        return
    im = _sheet(img, s); d = ImageDraw.Draw(im); f = _font(max(12, int(5 * s)))
    for i, L in enumerate(lines, 1):
        r = L['rect']; b = pick(img, r)
        print('  %3d  %-34s text %-22s tap %-11s hl %s' % (i, L['text'][:34], r, centre(r), b))
        d.rectangle([v * s for v in b], outline=GOLD + (200,), width=2)
        d.rectangle([v * s for v in r], outline=(40, 140, 255, 255), width=2)
        d.text((r[0] * s, r[1] * s - 14), str(i), font=f, fill=(40, 140, 255, 255))
    out = _out(spec, 'locate'); im.convert('RGB').save(out); print('sheet', out)


def cmd_check(spec, rects, taps, loupes):
    path, img = resolve(spec); lines = ocr(img); s = _scale(img)
    im = _sheet(img, s); d = ImageDraw.Draw(im)
    for r in rects + loupes:
        print('  rect  %-22s -> %r' % (tuple(r), text_under(lines, r) or '(no text: check the sheet)'))
        d.rounded_rectangle([v * s for v in r], radius=int(6 * s), outline=GOLD + (255,), width=3)
    for (x, y) in taps:
        hit = [L for L in lines if L['rect'][0] - 6 <= x <= L['rect'][2] + 6 and L['rect'][1] - 10 <= y <= L['rect'][3] + 10]
        print('  tap   %-22s -> %r' % ((x, y), hit[0]['text'] if hit else '(no text here: check the sheet)'))
        R = 9 * s / 3 + 6; d.ellipse((x * s - R, y * s - R, x * s + R, y * s + R), outline=GOLD + (255,), width=3)
        d.line((x * s - 2 * R, y * s, x * s + 2 * R, y * s), fill=(255, 40, 40, 255), width=1)
        d.line((x * s, y * s - 2 * R, x * s, y * s + 2 * R), fill=(255, 40, 40, 255), width=1)
    out = _out(spec, 'check'); im.convert('RGB').save(out); print('sheet', out)


def _nums(v): return tuple(int(float(x)) for x in v.split(','))


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'): print(__doc__); sys.exit()
    if a[0] == 'check':
        spec, rest = a[1], a[2:]; rects, taps, loupes = [], [], []
        for flag, val in zip(rest[::2], rest[1::2]):
            {'--rect': rects, '--tap': taps, '--loupe': loupes}[flag].append(_nums(val))
        cmd_check(spec, rects, taps, loupes)
    elif a[0] == 'grid':
        path, img = resolve(a[1]); out = _out(a[1], 'grid'); _sheet(img, _scale(img)).convert('RGB').save(out)
        print('sheet', out, '(magenta lines every 50 source px, labels every 100)')
    else:
        cmd_list(a[0], a[1:])
