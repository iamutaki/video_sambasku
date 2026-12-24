"""Illustrated props in the characters' style (Tuan, after 11): flat colours, thick dark outline, drawn at 4x and
scaled down, cached per size. No brand logos (a generic chat bubble stands for a messaging app).

    import props as PR
    PR.get('ambulance', 420)        # RGBA layer, 420 px wide
    PR.get('pin', 90, col=(232,58,58))

Kinds: ambulance, firetruck, pin, phone, chat, siren (the light bar alone), cross (star-of-life style medical sign),
sawah, sign (blank board on a post), apple, server, globe, banknote (generic, no real design), calendar, store
(generic app-store tile, mark='play'|'bag'); 15: laptop (lines=code on screen), padlock (open_), safe (brankas,
open_ 0..1), jar (sambal), printer, hand (gloved thief's hand reaching right); 16: smartphone (the
phone kind is a call icon); 22: magnifier, paperplane, funnel, bulb (lit=).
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


def laptop(w, lines=True, col=(70, 78, 96)):
    """open laptop seen from the front: screen with coloured code lines (lines=False: blank dark screen), keyboard base"""
    h = int(w * 0.72)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.025))
    d.rounded_rectangle((W_ * 0.1, lw, W_ * 0.9, H_ * 0.78), radius=int(W_ * 0.04), fill=col, outline=DARK, width=lw)
    d.rounded_rectangle((W_ * 0.15, H_ * 0.07, W_ * 0.85, H_ * 0.71), radius=int(W_ * 0.02), fill=(20, 24, 38), outline=DARK, width=max(2, lw // 2))
    if lines:
        cols = [(120, 200, 255), YEL, (240, 120, 160), GREEN, (200, 200, 210), (120, 200, 255), YEL]
        for k in range(7):
            y = H_ * (0.13 + k * 0.08); x0 = W_ * (0.2 + (0.05 if k in (2, 3, 5) else 0))
            ln = W_ * (0.18 + 0.32 * ((k * 37) % 10) / 10)
            d.rounded_rectangle((x0, y, x0 + ln, y + H_ * 0.035), radius=int(H_ * 0.015), fill=cols[k])
    d.polygon([(W_ * 0.02, H_ * 0.8), (W_ * 0.98, H_ * 0.8), (W_ * 0.92, H_ - lw), (W_ * 0.08, H_ - lw)], fill=(150, 158, 176), outline=DARK)
    d.line([(W_ * 0.02, H_ * 0.8), (W_ * 0.98, H_ * 0.8), (W_ * 0.92, H_ - lw), (W_ * 0.08, H_ - lw), (W_ * 0.02, H_ * 0.8)], fill=DARK, width=lw)
    d.rounded_rectangle((W_ * 0.42, H_ * 0.84, W_ * 0.58, H_ * 0.9), radius=int(H_ * 0.02), fill=(120, 128, 146))
    return _done(im, w, h)


def padlock(w, open_=False, col=YEL):
    """padlock: gold body with a keyhole, steel shackle (open_=True: shackle lifted, unlocked)"""
    h = int(w * 1.25)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.05))
    sh = -H_ * 0.07 if open_ else 0
    d.arc((W_ * 0.2, H_ * 0.12 + sh, W_ * 0.8, H_ * 0.62 + sh), 180, 360, fill=DARK, width=int(lw * 3.2))
    d.arc((W_ * 0.2, H_ * 0.12 + sh, W_ * 0.8, H_ * 0.62 + sh), 180, 360, fill=(190, 196, 208), width=int(lw * 2))
    for x in (0.2, 0.8):
        if open_ and x == 0.2: continue
        d.line([(W_ * x, H_ * 0.37 + sh), (W_ * x, H_ * 0.48)], fill=DARK, width=int(lw * 3.2))
        d.line([(W_ * x, H_ * 0.37 + sh), (W_ * x, H_ * 0.48)], fill=(190, 196, 208), width=int(lw * 2))
    d.rounded_rectangle((lw, H_ * 0.42, W_ - lw, H_ - lw), radius=int(W_ * 0.12), fill=col, outline=DARK, width=lw)
    d.ellipse((W_ * 0.42, H_ * 0.58, W_ * 0.58, H_ * 0.72), fill=DARK)
    d.polygon([(W_ * 0.46, H_ * 0.68), (W_ * 0.54, H_ * 0.68), (W_ * 0.57, H_ * 0.84), (W_ * 0.43, H_ * 0.84)], fill=DARK)
    return _done(im, w, h)


def safe(w, open_=0.0, col=(92, 104, 132)):
    """steel safe (brankas) with a dial and handle; open_ 0..1 swings the door open (dark inside, door narrowing left)"""
    h = int(w * 1.0)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.035))
    d.rounded_rectangle((lw, lw, W_ - lw, H_ * 0.92), radius=int(W_ * 0.06), fill=col, outline=DARK, width=lw)
    for x in (0.16, 0.84):
        d.rectangle((W_ * x - W_ * 0.06, H_ * 0.9, W_ * x + W_ * 0.06, H_ - lw), fill=DARK)
    x0, y0, x1, y1 = W_ * 0.1, H_ * 0.08, W_ * 0.9, H_ * 0.84
    if open_ > 0:
        d.rectangle((x0, y0, x1, y1), fill=(30, 26, 34), outline=DARK, width=lw)
        dw = (x1 - x0) * (1 - 0.82 * open_)
        d.polygon([(x0, y0), (x0 - dw * 0.25 * open_, y0 - H_ * 0.03 * open_), (x0 - dw * 0.25 * open_, y1 + H_ * 0.03 * open_), (x0, y1)], fill=(120, 132, 160), outline=DARK)
        d.rectangle((x0, y0, x0 + dw, y1), fill=(120, 132, 160), outline=DARK, width=lw)
    else:
        d.rounded_rectangle((x0, y0, x1, y1), radius=int(W_ * 0.04), fill=(120, 132, 160), outline=DARK, width=lw)
        r = W_ * 0.16; cx, cy = W_ * 0.5, H_ * 0.46
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(210, 214, 224), outline=DARK, width=lw)
        for k in range(8):
            a = k * math.pi / 4
            d.line([(cx + math.cos(a) * r * 0.62, cy + math.sin(a) * r * 0.62), (cx + math.cos(a) * r * 0.9, cy + math.sin(a) * r * 0.9)], fill=DARK, width=max(2, lw // 2))
        d.ellipse((cx - r * 0.3, cy - r * 0.3, cx + r * 0.3, cy + r * 0.3), fill=DARK)
        d.rounded_rectangle((W_ * 0.76, H_ * 0.3, W_ * 0.82, H_ * 0.62), radius=int(W_ * 0.02), fill=(210, 214, 224), outline=DARK, width=max(2, lw // 2))
    return _done(im, w, h)


def jar(w, col=RED):
    """glass jar of sambal: red filling, lid, blank label"""
    h = int(w * 1.2)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.04))
    d.rounded_rectangle((W_ * 0.08, H_ * 0.2, W_ * 0.92, H_ - lw), radius=int(W_ * 0.16), fill=(225, 238, 245), outline=DARK, width=lw)
    d.rounded_rectangle((W_ * 0.13, H_ * 0.34, W_ * 0.87, H_ - lw * 2.2), radius=int(W_ * 0.12), fill=col)
    for k in range(6):
        x, y = W_ * (0.22 + (k * 0.13) % 0.6), H_ * (0.45 + (k * 0.17) % 0.4)
        d.ellipse((x, y, x + W_ * 0.05, y + W_ * 0.05), fill=(250, 210, 120))
    d.rounded_rectangle((W_ * 0.04, H_ * 0.06, W_ * 0.96, H_ * 0.24), radius=int(W_ * 0.05), fill=(200, 60, 50), outline=DARK, width=lw)
    d.rounded_rectangle((W_ * 0.22, H_ * 0.52, W_ * 0.78, H_ * 0.76), radius=int(W_ * 0.04), fill=WHITE, outline=DARK, width=max(2, lw // 2))
    return _done(im, w, h)


def printer(w, col=(210, 214, 224)):
    """desk printer with a sheet coming out of the top slot (the scene can animate a page in front)"""
    h = int(w * 0.8)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.03))
    d.rectangle((W_ * 0.22, lw, W_ * 0.78, H_ * 0.4), fill=WHITE, outline=DARK, width=lw)
    for k in range(3):
        y = H_ * (0.1 + k * 0.08)
        d.line([(W_ * 0.3, y), (W_ * (0.66 - k * 0.08), y)], fill=(150, 156, 170), width=lw)
    d.rounded_rectangle((lw, H_ * 0.3, W_ - lw, H_ * 0.82), radius=int(W_ * 0.06), fill=col, outline=DARK, width=lw)
    d.rounded_rectangle((W_ * 0.12, H_ * 0.66, W_ * 0.88, H_ - lw), radius=int(W_ * 0.04), fill=(150, 156, 170), outline=DARK, width=lw)
    d.ellipse((W_ * 0.78, H_ * 0.4, W_ * 0.86, H_ * 0.48), fill=GREEN, outline=DARK, width=max(2, lw // 2))
    return _done(im, w, h)


def hand(w, col=(60, 64, 78)):
    """sneaky cartoon hand in a dark glove reaching right (a thief's grab, no person shown), striped sleeve"""
    h = int(w * 0.6)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.03))
    d.rectangle((lw, H_ * 0.3, W_ * 0.42, H_ * 0.78), fill=WHITE, outline=DARK, width=lw)
    for k in range(3):
        x = W_ * (0.08 + k * 0.12)
        d.rectangle((x, H_ * 0.3, x + W_ * 0.06, H_ * 0.78), fill=DARK)
    d.rounded_rectangle((W_ * 0.38, H_ * 0.26, W_ * 0.72, H_ * 0.84), radius=int(H_ * 0.2), fill=col, outline=DARK, width=lw)
    for k in range(4):
        y = H_ * (0.24 + k * 0.145)
        d.rounded_rectangle((W_ * 0.62, y, W_ * (0.96 - abs(k - 1.2) * 0.05), y + H_ * 0.15), radius=int(H_ * 0.075), fill=col, outline=DARK, width=lw)
    d.rounded_rectangle((W_ * 0.5, H_ * 0.04, W_ * 0.66, H_ * 0.38), radius=int(H_ * 0.08), fill=col, outline=DARK, width=lw)
    return _done(im, w, h)


def smartphone(w, col=(34, 38, 50), screen=(20, 26, 44)):
    """16: a smartphone (the 'phone' kind is a call icon): dark body, screen, a small notch and a home bar; w = width,
    height 2x. Draw what is on the screen on top of it (the screen is x 9..91 %, y 7..93 % of the layer)"""
    h = w * 2
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.04))
    d.rounded_rectangle((lw, lw, W_ - lw, H_ - lw), radius=int(W_ * 0.16), fill=col, outline=DARK, width=lw)
    d.rounded_rectangle((W_ * 0.09, H_ * 0.07, W_ * 0.91, H_ * 0.93), radius=int(W_ * 0.08), fill=screen)
    d.rounded_rectangle((W_ * 0.38, H_ * 0.085, W_ * 0.62, H_ * 0.105), radius=int(W_ * 0.03), fill=DARK)
    d.rounded_rectangle((W_ * 0.36, H_ * 0.9, W_ * 0.64, H_ * 0.91), radius=int(W_ * 0.01), fill=(120, 128, 150))
    return _done(im, w, h)


def magnifier(w, col=YEL):
    """22: a search magnifier (the app's search icon as an object): thick rim, pale glass with a highlight, handle
    down-right; w = width = height. The glass centre is at (0.40 w, 0.40 w), its radius 0.30 w (for content behind)"""
    im = _canvas(w, w)
    d = ImageDraw.Draw(im)
    W_ = w * S
    lw = max(3, int(W_ * 0.035))
    cx = cy = W_ * 0.40
    r = W_ * 0.30
    hx0, hy0 = cx + r * 0.78, cy + r * 0.78
    pts = [(hx0 - W_ * 0.05, hy0 + W_ * 0.05), (hx0 + W_ * 0.05, hy0 - W_ * 0.05), (W_ * 0.95, W_ * 0.86), (W_ * 0.86, W_ * 0.95)]
    d.polygon(pts, fill=(70, 60, 54), outline=DARK)
    d.line(pts + [pts[0]], fill=DARK, width=lw, joint='curve')
    d.ellipse((cx - r - W_ * 0.07, cy - r - W_ * 0.07, cx + r + W_ * 0.07, cy + r + W_ * 0.07), fill=col, outline=DARK, width=lw)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GLASS + (120,), outline=DARK, width=lw)
    d.arc((cx - r * 0.72, cy - r * 0.72, cx + r * 0.72, cy + r * 0.72), 200, 260, fill=WHITE, width=int(lw * 1.4))
    return _done(im, w, w)


def paperplane(w, col=WHITE):
    """22: a folded paper plane flying right (a question sent out); w = width, height 0.62 w"""
    h = int(w * 0.62)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.03))
    nose, tail_t, tail_b, fold = (W_ * 0.96, H_ * 0.30), (W_ * 0.04, H_ * 0.06), (W_ * 0.22, H_ * 0.94), (W_ * 0.36, H_ * 0.60)
    d.polygon([tail_t, nose, fold], fill=col, outline=DARK)
    d.polygon([fold, nose, tail_b], fill=(200, 210, 226), outline=DARK)
    d.polygon([fold, tail_b, (W_ * 0.30, H_ * 0.66)], fill=(150, 162, 186), outline=DARK)
    for a, b in ((tail_t, nose), (nose, tail_b), (tail_b, fold), (fold, tail_t), (fold, nose)):
        d.line((a, b), fill=DARK, width=lw)
    return _done(im, w, h)


def funnel(w, col=(52, 120, 230)):
    """22: a filter funnel (sieve for search words): wide rim, cone, short spout; w = width, height 0.9 w"""
    h = int(w * 0.9)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.03))
    d.polygon([(W_ * 0.06, H_ * 0.16), (W_ * 0.94, H_ * 0.16), (W_ * 0.60, H_ * 0.62), (W_ * 0.40, H_ * 0.62)], fill=col, outline=DARK)
    d.line([(W_ * 0.06, H_ * 0.16), (W_ * 0.40, H_ * 0.62), (W_ * 0.60, H_ * 0.62), (W_ * 0.94, H_ * 0.16)], fill=DARK, width=lw, joint='curve')
    d.rectangle((W_ * 0.40, H_ * 0.60, W_ * 0.60, H_ * 0.94), fill=col, outline=DARK, width=lw)
    d.ellipse((W_ * 0.04, H_ * 0.06, W_ * 0.96, H_ * 0.26), fill=(30, 70, 150), outline=DARK, width=lw)
    for k in range(5):                                       # mesh holes in the rim
        x = W_ * (0.22 + k * 0.14)
        d.ellipse((x - W_ * 0.025, H_ * 0.145, x + W_ * 0.025, H_ * 0.175), fill=DARK)
    return _done(im, w, h)


def bulb(w, lit=True):
    """22: a light bulb (an idea, the answer in someone's head): glass, glow rays when lit, screw base; height 1.3 w"""
    h = int(w * 1.3)
    im = _canvas(w, h)
    d = ImageDraw.Draw(im)
    W_, H_ = w * S, h * S
    lw = max(3, int(W_ * 0.035))
    cx, cy, r = W_ * 0.5, H_ * 0.40, W_ * 0.30
    if lit:
        for k in range(8):
            a = math.pi * 2 * k / 8 - math.pi / 2
            d.line((cx + math.cos(a) * r * 1.3, cy + math.sin(a) * r * 1.3, cx + math.cos(a) * r * 1.62, cy + math.sin(a) * r * 1.62), fill=YEL, width=lw)
    glass = YEL if lit else (190, 196, 210)
    d.polygon([(cx - r * 0.55, cy + r * 0.6), (cx + r * 0.55, cy + r * 0.6), (cx + r * 0.42, H_ * 0.80), (cx - r * 0.42, H_ * 0.80)], fill=glass)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=glass, outline=DARK, width=lw)
    d.line([(cx - r * 0.55, cy + r * 0.75), (cx - r * 0.42, H_ * 0.80)], fill=DARK, width=lw)
    d.line([(cx + r * 0.55, cy + r * 0.75), (cx + r * 0.42, H_ * 0.80)], fill=DARK, width=lw)
    d.arc((cx - r * 0.6, cy - r * 0.6, cx + r * 0.6, cy + r * 0.6), 200, 250, fill=WHITE, width=int(lw * 1.2))
    for k in range(3):
        y = H_ * (0.80 + k * 0.055)
        d.rounded_rectangle((cx - r * 0.45, y, cx + r * 0.45, y + H_ * 0.05), radius=int(H_ * 0.02), fill=(150, 156, 168), outline=DARK, width=lw)
    return _done(im, w, h)


KINDS = dict(ambulance=ambulance, firetruck=firetruck, pin=pin, phone=phone, chat=chat, cross=cross, siren=siren,
             sawah=sawah, sign=sign, apple=apple, server=server, globe=globe, banknote=banknote, calendar=calendar,
             store=store, laptop=laptop, smartphone=smartphone, padlock=padlock, safe=safe, jar=jar, printer=printer, hand=hand,
             magnifier=magnifier, paperplane=paperplane, funnel=funnel, bulb=bulb)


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
