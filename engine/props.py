"""Illustrated props in the characters' style (Tuan, after 11): flat colours, thick dark outline, drawn at 4x and
scaled down, cached per size. No brand logos (a generic chat bubble stands for a messaging app).

    import props as PR
    PR.get('ambulance', 420)        # RGBA layer, 420 px wide
    PR.get('pin', 90, col=(232,58,58))

Kinds: ambulance, firetruck, pin, phone, chat, siren (the light bar alone), cross (star-of-life style medical sign),
sawah, sign (blank board on a post), apple, server, globe, banknote (generic, no real design), calendar, store
(generic app-store tile, mark='play'|'bag').
render_video.py: prop() pops one in with a shadow and an idle bob; siren_glow() flashes red/blue at the screen edges."""
import math

from PIL import Image, ImageDraw

DARK = (24, 19, 18)
WHITE = (250, 250, 247)
RED = (226, 56, 52)
RED_D = (170, 34, 36)
BLUE = (52, 120, 230)
YEL = (255, 214, 10)
GREY = (64, 70, 84)
GLASS = (150, 200, 235)
S = 4
_CACHE = {}


def _canvas(w, h):
    return Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0))


def _done(im, w, h):
    return im.resize((w, h), Image.LANCZOS)


def _wheel(d, cx, cy, r, lw):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=DARK)
    d.ellipse((cx - r * 0.5, cy - r * 0.5, cx + r * 0.5, cy + r * 0.5), fill=(150, 156, 168), outline=DARK, width=lw)


def _star_of_life(d, cx, cy, r, col):
    for k in range(3):
        a = math.pi / 3 * k
        dx, dy = math.cos(a), math.sin(a)
        nx, ny = -dy, dx
        hw = r * 0.3
        pts = [(cx + dx * r + nx * hw, cy + dy * r + ny * hw), (cx + dx * r - nx * hw, cy + dy * r - ny * hw),
               (cx - dx * r - nx * hw, cy - dy * r - ny * hw), (cx - dx * r + nx * hw, cy - dy * r + ny * hw)]
        d.polygon(pts, fill=col)


def ambulance(w, lights=0):
    """side view, facing right. lights: 0 = off, 1 = red lit, 2 = blue lit"""
    h = int(w * 0.62)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.012))
    base = H_ * 0.8
    # body box + cab
    d.rounded_rectangle((W_ * 0.04, H_ * 0.22, W_ * 0.68, base), radius=int(W_ * 0.03), fill=WHITE, outline=DARK, width=lw)
    d.polygon([(W_ * 0.66, H_ * 0.36), (W_ * 0.84, H_ * 0.36), (W_ * 0.95, H_ * 0.56), (W_ * 0.96, base),
               (W_ * 0.66, base)], fill=WHITE, outline=DARK)
    d.line([(W_ * 0.66, H_ * 0.36), (W_ * 0.84, H_ * 0.36), (W_ * 0.95, H_ * 0.56), (W_ * 0.96, base), (W_ * 0.66, base)],
           fill=DARK, width=lw, joint='curve')
    d.ellipse((W_ * 0.915, H_ * 0.6, W_ * 0.965, H_ * 0.68), fill=YEL, outline=DARK, width=max(2, lw // 2))   # headlight
    d.polygon([(W_ * 0.71, H_ * 0.41), (W_ * 0.82, H_ * 0.41), (W_ * 0.9, H_ * 0.55), (W_ * 0.71, H_ * 0.55)],
              fill=GLASS, outline=DARK)
    d.line([(W_ * 0.71, H_ * 0.41), (W_ * 0.82, H_ * 0.41), (W_ * 0.9, H_ * 0.55), (W_ * 0.71, H_ * 0.55),
            (W_ * 0.71, H_ * 0.41)], fill=DARK, width=max(2, lw * 2 // 3))
    # stripe, window, sign
    d.rectangle((W_ * 0.04 + lw, H_ * 0.6, W_ * 0.96 - lw, H_ * 0.67), fill=RED)
    d.rounded_rectangle((W_ * 0.1, H_ * 0.3, W_ * 0.26, H_ * 0.47), radius=int(W_ * 0.012), fill=GLASS, outline=DARK,
                        width=max(2, lw * 2 // 3))
    _star_of_life(d, W_ * 0.44, H_ * 0.42, H_ * 0.13, BLUE)
    # light bar
    on_r = RED if lights == 1 else RED_D
    on_b = BLUE if lights == 2 else (30, 70, 150)
    d.rounded_rectangle((W_ * 0.3, H_ * 0.12, W_ * 0.42, H_ * 0.23), radius=int(W_ * 0.02), fill=on_r, outline=DARK, width=lw)
    d.rounded_rectangle((W_ * 0.42, H_ * 0.12, W_ * 0.54, H_ * 0.23), radius=int(W_ * 0.02), fill=on_b, outline=DARK, width=lw)
    for cx in (W_ * 0.2, W_ * 0.8):
        _wheel(d, cx, base, H_ * 0.12, lw)
    return _done(im, w, h)


def firetruck(w, lights=0):
    h = int(w * 0.55)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.011))
    base = H_ * 0.8
    d.rounded_rectangle((W_ * 0.03, H_ * 0.34, W_ * 0.72, base), radius=int(W_ * 0.02), fill=RED, outline=DARK, width=lw)
    d.polygon([(W_ * 0.7, H_ * 0.26), (W_ * 0.88, H_ * 0.26), (W_ * 0.97, H_ * 0.5), (W_ * 0.97, base), (W_ * 0.7, base)],
              fill=RED)
    d.line([(W_ * 0.7, H_ * 0.26), (W_ * 0.88, H_ * 0.26), (W_ * 0.97, H_ * 0.5), (W_ * 0.97, base), (W_ * 0.7, base),
            (W_ * 0.7, H_ * 0.26)], fill=DARK, width=lw)
    d.polygon([(W_ * 0.74, H_ * 0.31), (W_ * 0.86, H_ * 0.31), (W_ * 0.92, H_ * 0.48), (W_ * 0.74, H_ * 0.48)], fill=GLASS)
    d.line([(W_ * 0.74, H_ * 0.31), (W_ * 0.86, H_ * 0.31), (W_ * 0.92, H_ * 0.48), (W_ * 0.74, H_ * 0.48),
            (W_ * 0.74, H_ * 0.31)], fill=DARK, width=max(2, lw * 2 // 3))
    # ladder on top
    d.rectangle((W_ * 0.06, H_ * 0.22, W_ * 0.66, H_ * 0.3), fill=(205, 210, 218), outline=DARK, width=lw)
    for k in range(9):
        x = W_ * (0.1 + k * 0.064)
        d.line([(x, H_ * 0.22), (x, H_ * 0.3)], fill=DARK, width=max(2, lw // 2))
    d.rectangle((W_ * 0.03 + lw, H_ * 0.6, W_ * 0.97 - lw, H_ * 0.66), fill=WHITE)
    for k in range(3):                                     # equipment doors
        x0 = W_ * (0.08 + k * 0.2)
        d.rounded_rectangle((x0, H_ * 0.4, x0 + W_ * 0.16, H_ * 0.56), radius=int(W_ * 0.01), outline=DARK,
                            width=max(2, lw * 2 // 3), fill=RED_D)
    on_r = (255, 90, 80) if lights == 1 else RED_D
    d.rounded_rectangle((W_ * 0.76, H_ * 0.17, W_ * 0.88, H_ * 0.26), radius=int(W_ * 0.02), fill=on_r, outline=DARK, width=lw)
    for cx in (W_ * 0.17, W_ * 0.42, W_ * 0.83):
        _wheel(d, cx, base, H_ * 0.13, lw)
    return _done(im, w, h)


def pin(w, col=RED):
    h = int(w * 1.35)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.06))
    r = W_ * 0.42
    cx, cy = W_ / 2, r + lw
    d.polygon([(cx - r * 0.72, cy + r * 0.69), (cx + r * 0.72, cy + r * 0.69), (cx, H_ - lw)], fill=DARK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=DARK)
    ri = r - lw
    d.polygon([(cx - ri * 0.7, cy + ri * 0.7), (cx + ri * 0.7, cy + ri * 0.7), (cx, H_ - lw * 2.4)], fill=col)
    d.ellipse((cx - ri, cy - ri, cx + ri, cy + ri), fill=col)
    d.ellipse((cx - ri * 0.42, cy - ri * 0.42, cx + ri * 0.42, cy + ri * 0.42), fill=WHITE)
    return _done(im, w, h)


def phone(w, col=(46, 170, 96)):
    """call icon: handset from the top left (ear piece) down round the bottom left to the mouth piece"""
    im = _canvas(w, w)
    d = ImageDraw.Draw(im)
    W_ = w * S
    lw = max(3, int(W_ * 0.05))
    d.ellipse((lw, lw, W_ - lw, W_ - lw), fill=col, outline=DARK, width=lw)
    p0, c0, p1 = (0.36, 0.28), (0.26, 0.74), (0.72, 0.64)
    pts = []
    for k in range(25):
        t = k / 24
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c0[0] + t * t * p1[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c0[1] + t * t * p1[1]
        pts.append((x * W_, y * W_))
    d.line(pts, fill=WHITE, width=int(W_ * 0.1), joint='curve')
    for (x, y), (dx, dy) in (((0.36, 0.28), (-0.06, 0.05)), ((0.72, 0.64), (-0.05, 0.06))):
        for k in range(6):                                 # thick rounded pads across the ends
            t = k / 5 - 0.5
            cx, cy = (x + dx * t * 2.2) * W_, (y + dy * t * 2.2) * W_
            r = W_ * 0.075
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WHITE)
    return _done(im, w, w)


def chat(w, col=(46, 170, 96)):
    h = int(w * 0.92)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.05))
    d.rounded_rectangle((lw, lw, W_ - lw, H_ * 0.76), radius=int(W_ * 0.22), fill=col, outline=DARK, width=lw)
    d.polygon([(W_ * 0.22, H_ * 0.7), (W_ * 0.42, H_ * 0.72), (W_ * 0.16, H_ - lw)], fill=col)
    d.line([(W_ * 0.22, H_ * 0.76 - lw / 2), (W_ * 0.16, H_ - lw), (W_ * 0.42, H_ * 0.76 - lw / 2)], fill=DARK, width=lw)
    for k in range(3):
        x = W_ * (0.3 + 0.2 * k)
        d.ellipse((x - W_ * 0.06, H_ * 0.39 - W_ * 0.06, x + W_ * 0.06, H_ * 0.39 + W_ * 0.06), fill=WHITE)
    return _done(im, w, h)


def cross(w):
    im = _canvas(w, w)
    d = ImageDraw.Draw(im)
    W_ = w * S
    lw = max(3, int(W_ * 0.05))
    d.rounded_rectangle((lw, lw, W_ - lw, W_ - lw), radius=int(W_ * 0.2), fill=WHITE, outline=DARK, width=lw)
    _star_of_life(d, W_ / 2, W_ / 2, W_ * 0.34, BLUE)
    return _done(im, w, w)


def siren(w, lights=1):
    h = int(w * 0.45)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.03))
    d.rounded_rectangle((lw, H_ * 0.2, W_ / 2, H_ - lw), radius=int(H_ * 0.35), fill=RED if lights == 1 else RED_D,
                        outline=DARK, width=lw)
    d.rounded_rectangle((W_ / 2, H_ * 0.2, W_ - lw, H_ - lw), radius=int(H_ * 0.35),
                        fill=BLUE if lights == 2 else (30, 70, 150), outline=DARK, width=lw)
    return _done(im, w, h)


GREEN = (46, 170, 96)
GREEN_D = (30, 120, 66)
BROWN = (150, 96, 52)
SKY = (110, 180, 240)


def sawah(w):
    """rice field patch: stepped green plots with rows of paddy and a dike path (episode 14 'jual sawah')"""
    h = int(w * 0.62)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.025))
    d.rounded_rectangle((lw, lw, W_ - lw, H_ - lw), radius=int(W_ * 0.08), fill=(120, 196, 90), outline=DARK, width=lw)
    for k, x in enumerate((0.36, 0.66)):
        d.line([(W_ * x, lw), (W_ * (x - 0.08), H_ - lw)], fill=BROWN, width=int(lw * 2.2))
    d.line([(lw, H_ * 0.52), (W_ - lw, H_ * 0.46)], fill=BROWN, width=int(lw * 2.2))
    for r in range(4):
        y = H_ * (0.16 + r * 0.22)
        for c in range(9):
            x = W_ * (0.08 + c * 0.105) - r * W_ * 0.012
            d.line([(x, y + W_ * 0.035), (x - W_ * 0.012, y - W_ * 0.02)], fill=GREEN_D, width=lw)
            d.line([(x, y + W_ * 0.035), (x + W_ * 0.016, y - W_ * 0.018)], fill=GREEN_D, width=lw)
    return _done(im, w, h)


def sign(w, col=WHITE):
    """wooden sign on a post, blank board (the scene writes on it, e.g. DIJUAL)"""
    h = int(w * 1.05)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.04))
    d.rectangle((W_ * 0.44, H_ * 0.4, W_ * 0.56, H_ - lw), fill=BROWN, outline=DARK, width=lw)
    d.rounded_rectangle((lw, lw, W_ - lw, H_ * 0.52), radius=int(W_ * 0.06), fill=col, outline=DARK, width=lw)
    return _done(im, w, h)


def apple(w, col=RED):
    """apple with a leaf (the fruit, never a brand mark)"""
    h = int(w * 1.08)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.045))
    top = H_ * 0.2
    d.ellipse((lw, top, W_ * 0.58, H_ - lw), fill=col, outline=DARK, width=lw)
    d.ellipse((W_ * 0.42, top, W_ - lw, H_ - lw), fill=col, outline=DARK, width=lw)
    d.ellipse((W_ * 0.12, top + lw * 1.4, W_ * 0.88, H_ - lw * 2.4), fill=col)
    d.ellipse((W_ * 0.2, top + H_ * 0.1, W_ * 0.34, top + H_ * 0.3), fill=(255, 150, 140))
    d.line([(W_ * 0.5, top + H_ * 0.06), (W_ * 0.55, lw * 2)], fill=DARK, width=int(lw * 1.4))
    d.polygon([(W_ * 0.54, H_ * 0.17), (W_ * 0.6, H_ * 0.04), (W_ * 0.92, lw), (W_ * 0.84, H_ * 0.13)], fill=GREEN, outline=DARK, width=lw)
    return _done(im, w, h)


def server(w):
    """server rack: three units with status lights"""
    h = int(w * 1.25)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.04))
    d.rounded_rectangle((lw, lw, W_ - lw, H_ - lw), radius=int(W_ * 0.08), fill=GREY, outline=DARK, width=lw)
    for k in range(3):
        y0 = H_ * (0.08 + k * 0.3)
        d.rounded_rectangle((W_ * 0.1, y0, W_ * 0.9, y0 + H_ * 0.24), radius=int(W_ * 0.04), fill=(92, 100, 118), outline=DARK, width=lw)
        for j in range(3):
            x = W_ * (0.2 + j * 0.1)
            d.line([(x, y0 + H_ * 0.06), (x, y0 + H_ * 0.18)], fill=DARK, width=lw)
        r = W_ * 0.045
        for j, c in enumerate((GREEN, YEL)):
            cx, cy = W_ * (0.68 + j * 0.13), y0 + H_ * 0.12
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c, outline=DARK, width=max(2, lw // 2))
    return _done(im, w, h)


def globe(w, col=SKY):
    """globe with meridians (a web domain)"""
    im = _canvas(w, w)
    d = ImageDraw.Draw(im)
    W_ = w * S
    lw = max(3, int(W_ * 0.045))
    d.ellipse((lw, lw, W_ - lw, W_ - lw), fill=col, outline=DARK, width=lw)
    d.ellipse((W_ * 0.3, lw, W_ * 0.7, W_ - lw), outline=DARK, width=lw)
    d.line([(W_ / 2, lw), (W_ / 2, W_ - lw)], fill=DARK, width=lw)
    for y in (0.3, 0.5, 0.7):
        half = math.sqrt(max(0.0, 0.25 - (y - 0.5) ** 2)) * W_
        d.line([(W_ / 2 - half + lw, W_ * y), (W_ / 2 + half - lw, W_ * y)], fill=DARK, width=lw)
    return _done(im, w, w)


def banknote(w, col=(160, 200, 150)):
    """generic paper money (not a real banknote design): border, a disc, a value strip; the scene writes the value"""
    h = int(w * 0.5)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.025))
    d.rounded_rectangle((lw, lw, W_ - lw, H_ - lw), radius=int(W_ * 0.04), fill=col, outline=DARK, width=lw)
    d.rounded_rectangle((W_ * 0.06, H_ * 0.12, W_ * 0.94, H_ * 0.88), radius=int(W_ * 0.03), outline=GREEN_D, width=lw)
    r = H_ * 0.26
    d.ellipse((W_ * 0.2 - r, H_ / 2 - r, W_ * 0.2 + r, H_ / 2 + r), fill=(200, 228, 190), outline=GREEN_D, width=lw)
    return _done(im, w, h)


def calendar(w, col=RED):
    """monthly calendar page: coloured header with two rings, a grid of days"""
    h = int(w * 1.0)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.04))
    d.rounded_rectangle((lw, H_ * 0.08, W_ - lw, H_ - lw), radius=int(W_ * 0.08), fill=WHITE, outline=DARK, width=lw)
    d.rounded_rectangle((lw, H_ * 0.08, W_ - lw, H_ * 0.34), radius=int(W_ * 0.08), fill=col, outline=DARK, width=lw)
    for x in (0.3, 0.7):
        d.rounded_rectangle((W_ * x - lw, lw, W_ * x + lw, H_ * 0.18), radius=lw, fill=DARK)
    for r in range(3):
        for c in range(4):
            x, y = W_ * (0.16 + c * 0.2), H_ * (0.46 + r * 0.16)
            d.rounded_rectangle((x, y, x + W_ * 0.12, y + H_ * 0.1), radius=lw, fill=(220, 224, 232))
    return _done(im, w, h)


def store(w, col=(52, 120, 230), mark='play'):
    """generic app-store badge (rounded tile with a shopping bag; mark 'play' = a triangle, 'bag' = a handle): stands
    for a store without its logo"""
    im = _canvas(w, w)
    d = ImageDraw.Draw(im)
    W_ = w * S
    lw = max(3, int(W_ * 0.045))
    d.rounded_rectangle((lw, lw, W_ - lw, W_ - lw), radius=int(W_ * 0.24), fill=col, outline=DARK, width=lw)
    d.arc((W_ * 0.34, W_ * 0.18, W_ * 0.66, W_ * 0.54), 180, 360, fill=WHITE, width=int(lw * 1.3))
    d.polygon([(W_ * 0.22, W_ * 0.36), (W_ * 0.78, W_ * 0.36), (W_ * 0.74, W_ * 0.8), (W_ * 0.26, W_ * 0.8)], fill=WHITE, outline=DARK, width=lw)
    if mark == 'play':
        d.polygon([(W_ * 0.43, W_ * 0.46), (W_ * 0.43, W_ * 0.7), (W_ * 0.63, W_ * 0.58)], fill=col)
    else:
        d.rounded_rectangle((W_ * 0.4, W_ * 0.5, W_ * 0.6, W_ * 0.66), radius=int(W_ * 0.04), fill=col)
    return _done(im, w, w)


KINDS = dict(ambulance=ambulance, firetruck=firetruck, pin=pin, phone=phone, chat=chat, cross=cross, siren=siren,
             sawah=sawah, sign=sign, apple=apple, server=server, globe=globe, banknote=banknote, calendar=calendar,
             store=store)


def get(kind, w, **kw):
    k = (kind, int(w), tuple(sorted(kw.items())))
    if k not in _CACHE:
        if len(_CACHE) > 64:
            _CACHE.clear()
        _CACHE[k] = KINDS[kind](int(w), **kw)
    return _CACHE[k]


if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else 'props.png'
    items = [get('ambulance', 360, lights=1), get('ambulance', 360, lights=2), get('firetruck', 360, lights=1),
             get('pin', 80), get('pin', 80, col=BLUE), get('phone', 110), get('chat', 110), get('cross', 110),
             get('siren', 150, lights=1)]
    sheet = Image.new('RGBA', (1500, 560), (16, 30, 80, 255))
    x, y = 20, 20
    for it in items:
        if x + it.width > 1480:
            x, y = 20, y + 260
        sheet.alpha_composite(it, (x, y))
        x += it.width + 30
    sheet.convert('RGB').save(out)
