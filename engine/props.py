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
    # Distant terraces, water and staggered planting rows widen towards the viewer.
    def plot(coords, fill):
        d.polygon([(x * W_, y * H_) for x, y in coords], fill=fill)
    plot([(0.035,.39),(.31,.08),(.48,.21),(.68,.04),(.965,.38)],(39,107,78))
    plot([(.035,.39),(.26,.25),(.47,.31),(.79,.19),(.965,.38)],(105,172,82))
    bounds = [(.035,.39),(.965,.35),(.965,.95),(.035,.95)]
    plot(bounds,(157,202,87))
    plot([(.04,.51),(.96,.47),(.96,.61),(.04,.67)],(84,164,136))
    plot([(.04,.69),(.96,.63),(.96,.94),(.04,.94)],(103,184,81))
    for a,b in ((.42,.15),(.58,.78)):
        plot([(a,.38),(a+.023,.38),(b+.094,.95),(b,.95)],(218,174,89))
    for y in (.49,.68):
        d.line((W_*.04,H_*y,W_*.96,H_*(y-.045)),(254,212,116),lw)
    for y, n, size in ((.48,10,.038),(.64,8,.06),(.89,7,.092)):
        for i in range(n):
            x=.10+i*.8/(n-1)
            if any(a-.04 < x < a+.09 for a in (.42-(y-.38)*.47,.58+(y-.38)*.35)): continue
            foot=(W_*x,H_*(y-.045*x))
            for dx in (-.52,0,.52):
                d.line([foot,(foot[0]+W_*dx*size,foot[1]-W_*size*(1-abs(dx)*.65))],
                       GREEN_D,max(2,round(W_*size*.22)))
    d.line([(x*W_,y*H_) for x,y in bounds+[bounds[0]]],DARK,lw,joint='curve')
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
    d.rounded_rectangle((lw,lw,W_-lw,H_-lw),radius=int(W_*.08),fill=(172,193,218),outline=DARK,width=lw)
    for k in range(3):
        y=H_*(.08+.3*k)
        d.rounded_rectangle((W_*.09,y,W_*.91,y+H_*.24),radius=lw,fill=(48,65,91),outline=DARK,width=lw//2)
        for j in range(5):
            x=W_*(.16+.069*j)
            d.rounded_rectangle((x,y+.065*H_,x+.03*W_,y+.175*H_),radius=lw//3,fill=(159,183,203))
        for x,light in ((.64,(90,231,175)),(.79,YEL if k==1 else (130,169,210))):
            r=.056*W_
            d.ellipse((W_*x-r,y+.12*H_-r,W_*x+r,y+.12*H_+r),fill=light,outline=DARK,width=lw//2)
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
    # Reserve the right-hand field for the amount supplied by the scene.
    for y in (.19,.81):
        for i in range(11):
            x=W_*(.39+.048*i)
            d.line((x,H_*y,x+W_*.016,H_*(y+.06)),GREEN_D,max(1,lw//3))
    cx,cy=W_*.21,H_*.5
    for r,fill in ((.14,GREEN_D),(.118,(213,238,194)),(.094,(108,173,117))):
        d.ellipse((cx-r*W_,cy-r*W_,cx+r*W_,cy+r*W_),fill=fill)
    d.polygon([(cx,cy-.075*W_),(cx+.048*W_,cy),(cx,cy+.075*W_),(cx-.048*W_,cy)],fill=(233,249,192))
    return _done(im, w, h)


def calendar(w, col=RED, day=0):
    """Symbolic calendar. Day is a zero-based highlight index on a 7 x 4 grid."""
    h=w
    im=_canvas(w,h)
    d=ImageDraw.Draw(im)
    W_=w*S
    lw=max(2,round(W_*.033))
    d.rounded_rectangle((lw,.08*W_,W_-lw,W_-lw),radius=2*lw,fill=(187,202,223),outline=DARK,width=lw)
    d.rounded_rectangle((lw,.08*W_,W_-lw,.91*W_),radius=2*lw,fill=WHITE,outline=DARK,width=lw)
    d.rounded_rectangle((lw,W_*.08,W_-lw,.34*W_),radius=2*lw,fill=col,outline=DARK,width=lw)
    d.rectangle((2*lw,.24*W_,W_-2*lw,.32*W_),fill=col)
    for x in (.27,.73):
        d.rounded_rectangle((W_*x-lw,.014*W_,W_*x+lw,.2*W_),lw,fill=(208,223,242),outline=DARK,width=max(1,lw//2))
    for i in range(28):
        x,y=W_*(.144+.118*(i%7)),W_*(.433+.127*(i//7))
        r=W_*.035
        if i==day%28:
            d.ellipse((x-1.65*r,y-1.65*r,x+1.65*r,y+1.65*r),fill=col)
            d.line([(x-.8*r,y),(x-.2*r,y+.55*r),(x+.85*r,y-.65*r)],WHITE,max(2,lw//2))
        else:
            d.rounded_rectangle((x-r,y-r,x+r,y+r),radius=max(1,lw//3),
                                fill=(247,181,162) if i%7==6 else (138,159,190))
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
    # Rotate the shackle away from the left socket, leaving a visible gap.
    cx=W_*(.41 if open_ else .50)
    r=.262*W_
    cy=H_*(.28 if open_ else .345)
    for width,colour in ((.154,DARK),(.094,(199,218,237))):
        line=max(2,round(W_*width))
        d.arc((cx-r,cy-r,cx+r,cy+r),180,360,fill=colour,width=line)
        for sign in (-1,1):
            x=cx+sign*(r-.077*W_)
            end=H_*.305 if open_ and sign<0 else H_*.50
            d.line((x,cy-1,x,end),colour,line)
    d.rounded_rectangle((lw,H_*.435,W_-lw,H_-lw),radius=int(W_*.12),fill=col,outline=DARK,width=lw)
    if open_:
        d.rounded_rectangle((.23*W_,.428*H_,.4*W_,.483*H_),radius=lw//2,fill=DARK)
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
    d.rounded_rectangle((W_*.12,H_*.58,W_*.88,H_*.75),lw,fill=(46,57,81),outline=DARK,width=lw)
    d.rounded_rectangle((W_*.14,H_*.8,W_*.86,H_-lw),lw,fill=(112,132,164),outline=DARK,width=lw)
    d.polygon([(W_*.26,H_*.66),(W_*.74,H_*.66),(W_*.8,H_*.93),(W_*.2,H_*.93)],fill=WHITE,outline=DARK,width=lw//2)
    for j,ink in enumerate((BLUE,RED,YEL)):
        x=W_*(.32+j*.126)
        d.rectangle((x,H_*.74,x+W_*.10,H_*.84),fill=ink)
    d.rounded_rectangle((W_*.13,H_*.39,W_*.38,H_*.51),lw,fill=GLASS,outline=DARK,width=lw//2)
    d.ellipse((W_*.78,H_*.39,W_*.86,H_*.49),fill=GREEN,outline=DARK,width=max(2,lw//2))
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
    # A bent thumb and staggered fingers curl around the object being grabbed.
    def stroke(points, size, colour):
        xy=[(round(x*W_),round(y*H_)) for x,y in points]
        r=round(size*W_/2)
        d.line(xy,colour,width=2*r,joint='curve')
        for x,y in xy:
            d.ellipse((x-r,y-r,x+r,y+r),colour)
    fingers=[[(.56,.34),(.79,.20),(.88,.27)],
             [(.61,.44),(.86,.37),(.94,.46)],
             [(.62,.56),(.82,.55),(.9,.64)],
             [(.60,.67),(.76,.72),(.81,.79)]]
    for colour,size in ((DARK,.132),(col,.089)):
        for finger in fingers: stroke(finger,size,colour)
        stroke([(.45,.54),(.58,.50)],size+.18,colour)
    for f in fingers[:3]:
        stroke([(f[0][0]+.06,f[0][1]+.08),(f[1][0],f[1][1]+.085)],.018,DARK)
    for colour,size in ((DARK,.15),(col,.106)):
        stroke([(.46,.45),(.54,.20),(.64,.16)],size,colour)
    d.rounded_rectangle((W_*.31,H_*.25,W_*.44,H_*.82),lw,fill=(113,132,165),outline=DARK,width=lw)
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
    d.rounded_rectangle((lw,lw,W_-lw,H_-lw),radius=int(W_*.16),outline=(170,200,236),width=lw//2)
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
    d.polygon(pts, fill=(128, 177, 221), outline=DARK)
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
