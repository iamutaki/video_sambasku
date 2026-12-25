"""Redrawn app screens (dark theme, forui 'neutral' palette) for episodes whose screen recording is missing
(requirement.md: "layar yang kurang digambar ulang vektor dengan teks persis dari ARB"). A Mock is a plain screenshot-
sized image (1080 x 2347 = 360 x 782 dp at 3x, the phone aspect of SW x SH), saved into the episode's input/ and used
like any screenshot: roles.json, sshot(), ui() OCR for every marker. Text comes from ../mobile/lib/l10n/app_id.arb,
never typed from memory; layout follows the widget code (gaps in dp). Poppins stands in for the app font.

    m = Mock()
    m.status(); y = m.header('Cari kata', actions=('filter',))
    y = m.field(y+8, value='sekok', prefix='Sambas', clear=True)
    m.save(C.IN + 'mock_cari_kosong.png')

Glyphs Poppins lacks (the arrow in "Sambas → Indonesia") are drawn as vectors: write '->' inside text runs.
"""
import os, math
from PIL import Image, ImageDraw, ImageFilter
from kit_base import font

S = 3                                     # px per dp
W, H = 360 * S, 782 * S
DARK = dict(bg=(10, 10, 10), fg=(250, 250, 250), primary=(229, 229, 229), primary_fg=(23, 23, 23),
            secondary=(38, 38, 38), muted=(38, 38, 38), muted_fg=(161, 161, 161), card=(23, 23, 23),
            border=(37, 37, 37), barrier=(0, 0, 0, 122))      # forui_palettes.dart neutral dark (border = 10 % white)
TYPE = dict(xs2=11, xs=12, sm=14, md=16, lg=18, xl=20)         # dp; forui typography steps used by the app


def _f(dp, wt='Regular'):
    return font(int(round(dp * S)), wt)


class Mock:
    def __init__(self, theme=DARK, w=W, h=H):
        self.t = theme; self.w, self.h = w, h
        self.im = Image.new('RGB', (w, h), theme['bg']); self.d = ImageDraw.Draw(self.im, 'RGBA')

    # ------------------------------------------------------------------ text with vector arrows
    def runs(self, x, y, txt, dp=TYPE['sm'], col=None, wt='Regular', anchor='l'):
        """text at dp position (x, y = vertical centre); '->' draws the arrow Poppins lacks. anchor l / c / r."""
        col = col or self.t['fg']; f = _f(dp, wt); parts = txt.split('->'); aw = dp * 0.95 * S
        widths = [f.getlength(p) for p in parts]; tot = sum(widths) + aw * (len(parts) - 1)
        px = x * S - (tot / 2 if anchor == 'c' else tot if anchor == 'r' else 0); py = y * S
        for i, p in enumerate(parts):
            if p: self.d.text((px, py), p, font=f, fill=col, anchor='lm')
            px += widths[i]
            if i < len(parts) - 1:
                self.arrow(px + aw * 0.12, py, aw * 0.76, col, max(2, int(dp * S / 9))); px += aw
        return tot / S

    def arrow(self, x, y, w, col, lw):
        """a right arrow (shaft + open head), canvas px"""
        d = self.d; h = w * 0.42
        d.line((x, y, x + w, y), fill=col, width=lw)
        d.line((x + w - h, y - h, x + w, y), fill=col, width=lw); d.line((x + w - h, y + h, x + w, y), fill=col, width=lw)

    def wrap(self, x, y, txt, maxw, dp=TYPE['sm'], col=None, wt='Regular', anchor='l', lh=1.45):
        """wrapped text block from top y (dp); returns the dp y under it"""
        f = _f(dp, wt); lines = []; cur = ''
        for w_ in txt.split():
            t = (cur + ' ' + w_).strip()
            if f.getlength(t) <= maxw * S or not cur: cur = t
            else: lines.append(cur); cur = w_
        lines.append(cur)
        for i, ln in enumerate(lines):
            self.runs(x, y + dp * lh * (i + 0.5), ln, dp, col, wt, anchor)
        return y + dp * lh * len(lines)

    # ------------------------------------------------------------------ icons (lucide-like strokes, dp)
    def icon(self, kind, cx, cy, sz=20, col=None):
        d = self.d; col = col or self.t['fg']; u = sz * S / 2; X, Y = cx * S, cy * S; lw = max(3, int(sz * S / 11))
        if kind in ('back', 'chev'):
            s = -1 if kind == 'back' else 1
            d.line((X - s * u * 0.25, Y - u * 0.55, X + s * u * 0.3, Y, X - s * u * 0.25, Y + u * 0.55), fill=col, width=lw, joint='curve')
        elif kind == 'x':
            for a in (1, -1): d.line((X - u * 0.5, Y - a * u * 0.5, X + u * 0.5, Y + a * u * 0.5), fill=col, width=lw)
        elif kind == 'search':
            r = u * 0.62; d.ellipse((X - r - u * 0.15, Y - r - u * 0.15, X + r - u * 0.15, Y + r - u * 0.15), outline=col, width=lw)
            d.line((X + u * 0.3, Y + u * 0.3, X + u * 0.85, Y + u * 0.85), fill=col, width=lw)
        elif kind == 'list':
            for i in range(3):
                yy = Y - u * 0.55 + i * u * 0.55
                d.ellipse((X - u * 0.9 - lw * 0.7, yy - lw * 0.7, X - u * 0.9 + lw * 0.7, yy + lw * 0.7), fill=col)
                d.line((X - u * 0.5, yy, X + u * 0.85, yy), fill=col, width=lw)
        elif kind == 'filter':
            for i, ww in enumerate((1.0, 0.65, 0.3)):
                yy = Y - u * 0.5 + i * u * 0.5; d.line((X - u * 0.85, yy, X - u * 0.85 + 1.7 * u * ww, yy), fill=col, width=lw)
        elif kind == 'swap':                                   # arrowLeftRight
            for s, yy in ((1, Y - u * 0.3), (-1, Y + u * 0.3)):
                a, b = X - s * u * 0.8, X + s * u * 0.8
                d.line((a, yy, b, yy), fill=col, width=lw)
                d.line((b - s * u * 0.32, yy - u * 0.3, b, yy, b - s * u * 0.32, yy + u * 0.3), fill=col, width=lw)
        elif kind == 'retry':                                  # rotateCcw
            r = u * 0.7; d.arc((X - r, Y - r, X + r, Y + r), 200, 520 - 40, fill=col, width=lw)
            ax, ay = X + r * math.cos(math.radians(200)), Y + r * math.sin(math.radians(200))
            d.line((ax, ay - u * 0.45, ax, ay, ax + u * 0.45, ay), fill=col, width=lw)
        elif kind == 'book':
            d.rounded_rectangle((X - u * 0.8, Y - u * 0.7, X + u * 0.8, Y + u * 0.7), radius=int(u * 0.15), outline=col, width=lw)
            d.line((X, Y - u * 0.7, X, Y + u * 0.7), fill=col, width=lw)
        elif kind == 'reset':
            self.icon('retry', cx, cy, sz, col)
        elif kind == 'pen':                                    # penLine: a slanted pencil over a base line
            p = [(-0.75, 0.75), (-0.62, 0.22), (0.38, -0.78), (0.78, -0.38), (-0.22, 0.62)]
            d.line([(X + a * u, Y + b * u) for a, b in p + p[:2]], fill=col, width=lw, joint='curve')
            d.line((X + u * 0.1, Y + u * 0.82, X + u * 0.85, Y + u * 0.82), fill=col, width=lw)
        elif kind == 'bell':                                   # bellCheck without the tick: dome, rim, clapper
            d.arc((X - u * 0.6, Y - u * 0.85, X + u * 0.6, Y + u * 0.35), 180, 360, fill=col, width=lw)
            d.line((X - u * 0.57, Y - u * 0.25, X - u * 0.6, Y + u * 0.15, X - u * 0.85, Y + u * 0.42, X + u * 0.85, Y + u * 0.42,
                    X + u * 0.6, Y + u * 0.15, X + u * 0.57, Y - u * 0.25), fill=col, width=lw, joint='curve')
            d.arc((X - u * 0.25, Y + u * 0.4, X + u * 0.25, Y + u * 0.88), 20, 160, fill=col, width=lw)
        elif kind == 'chat':                                   # messageSquare
            d.rounded_rectangle((X - u * 0.8, Y - u * 0.75, X + u * 0.8, Y + u * 0.45), radius=int(u * 0.2), outline=col, width=lw)
            d.line((X - u * 0.75, Y + u * 0.3, X - u * 0.78, Y + u * 0.85, X - u * 0.3, Y + u * 0.42), fill=col, width=lw, joint='curve')
        elif kind == 'heart':
            q = [(16 * math.sin(a) ** 3 / 19, -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 19)
                 for a in [k * math.pi / 24 for k in range(49)]]
            d.line([(X + a * u, Y + b * u) for a, b in q], fill=col, width=lw, joint='curve')
        elif kind == 'repeat':                                 # two half loops with arrow heads
            for s in (1, -1):
                d.line((X - s * u * 0.8, Y - s * u * 0.02, X - s * u * 0.8, Y - s * u * 0.45, X + s * u * 0.75, Y - s * u * 0.45), fill=col, width=lw, joint='curve')
                d.line((X + s * u * 0.42, Y - s * u * 0.8, X + s * u * 0.78, Y - s * u * 0.45, X + s * u * 0.42, Y - s * u * 0.1), fill=col, width=lw, joint='curve')
        elif kind == 'flag':
            d.line((X - u * 0.6, Y + u * 0.85, X - u * 0.6, Y - u * 0.75, X + u * 0.7, Y - u * 0.75, X + u * 0.7, Y + u * 0.15, X - u * 0.6, Y + u * 0.15),
                   fill=col, width=lw, joint='curve')
        elif kind in ('userplus', 'usercheck'):
            d.ellipse((X - u * 0.72, Y - u * 0.8, X + u * 0.02, Y - u * 0.06), outline=col, width=lw)
            d.arc((X - u * 0.95, Y + u * 0.2, X + u * 0.25, Y + u * 1.4), 180, 360, fill=col, width=lw)
            if kind == 'userplus':
                d.line((X + u * 0.62, Y - u * 0.55, X + u * 0.62, Y + u * 0.15), fill=col, width=lw)
                d.line((X + u * 0.27, Y - u * 0.2, X + u * 0.97, Y - u * 0.2), fill=col, width=lw)
            else:
                d.line((X + u * 0.25, Y - u * 0.2, X + u * 0.5, Y + u * 0.08, X + u * 0.97, Y - u * 0.45), fill=col, width=lw, joint='curve')
        elif kind == 'eye':
            d.arc((X - u, Y - u * 0.55, X + u, Y + u * 1.0), 205, 335, fill=col, width=lw)
            d.arc((X - u, Y - u * 1.0, X + u, Y + u * 0.55), 25, 155, fill=col, width=lw)
            d.ellipse((X - u * 0.28, Y - u * 0.28, X + u * 0.28, Y + u * 0.28), outline=col, width=lw)
        elif kind == 'pin':                                    # mapPin
            d.arc((X - u * 0.62, Y - u * 0.9, X + u * 0.62, Y + u * 0.34), 150, 390, fill=col, width=lw)
            d.line((X - u * 0.54, Y + u * 0.03, X, Y + u * 0.88, X + u * 0.54, Y + u * 0.03), fill=col, width=lw, joint='curve')
            d.ellipse((X - u * 0.2, Y - u * 0.48, X + u * 0.2, Y - u * 0.08), outline=col, width=lw)
        else:
            raise SystemExit('mockui: unknown icon ' + kind)

    # ------------------------------------------------------------------ chrome
    def status(self, clock='09:41'):
        """status bar (iOS-like, 44 dp): clock left, battery right; returns the dp y under it"""
        self.runs(30, 24, clock, 15, self.t['fg'], 'Bold')
        d = self.d; x1 = (self.w / S - 22) * S; y = 24 * S
        d.rounded_rectangle((x1 - 26 * S, y - 6 * S, x1, y + 6 * S), radius=3 * S, outline=self.t['fg'], width=S)
        d.rounded_rectangle((x1 - 24 * S, y - 4 * S, x1 - 8 * S, y + 4 * S), radius=2 * S, fill=self.t['fg'])
        return 44

    def header(self, title, y=44, back=True, actions=(), align='c'):
        """FHeader.nested: back chevron left, title centred, action icons right (56 dp); returns the dp y under it"""
        cy = y + 28
        if back: self.icon('back', 22, cy, 22)
        self.runs(self.w / S / 2 if align == 'c' else 48, cy, title, TYPE['lg'], self.t['fg'], 'Bold', align)
        for i, a in enumerate(actions): self.icon(a, self.w / S - 26 - i * 40, cy, 20)
        return y + 56

    def field(self, y, value=None, hint=None, label=None, prefix=None, clear=False, x=16, w=None, h=44, focus=False):
        """FTextField: optional label above (sm medium), rounded box with value or muted hint; returns dp y under it"""
        w = w or self.w / S - 2 * x; t = self.t
        if label:
            self.runs(x, y + 10, label, TYPE['sm'], t['fg'], 'Medium'); y += 26
        d = self.d
        d.rounded_rectangle((x * S, y * S, (x + w) * S, (y + h) * S), radius=8 * S, fill=t['bg'],
                            outline=(t['primary'] if focus else (60, 60, 60)), width=S if not focus else 2 * S)
        tx = x + 12; cy = y + h / 2
        if prefix:
            tx += self.runs(tx, cy, prefix, TYPE['sm'], t['fg'], 'Medium') + 6
            self.icon('swap', tx + 8, cy, 16, t['muted_fg']); tx += 24
            d.line((tx * S, (cy - 10) * S, tx * S, (cy + 10) * S), fill=t['border'] + (255,), width=S); tx += 10
        if value: self.runs(tx, cy, value, TYPE['sm'], t['fg'])
        elif hint: self.runs(tx, cy, hint, TYPE['sm'], t['muted_fg'])
        if clear: self.icon('x', x + w - 18, cy, 16, t['muted_fg'])
        return y + h

    def button(self, y, label, variant='primary', x=None, w=None, h=40, icon=None):
        """FButton (primary = light fill, outline = border only), centred when x is None; returns dp y under it"""
        t = self.t; f = _f(TYPE['sm'], 'Medium')
        tw = f.getlength(label) / S + (26 if icon else 0)
        w = w or tw + 32; x = (self.w / S - w) / 2 if x is None else x
        fill = t['primary'] if variant == 'primary' else t['bg']; tc = t['primary_fg'] if variant == 'primary' else t['fg']
        self.d.rounded_rectangle((x * S, y * S, (x + w) * S, (y + h) * S), radius=8 * S, fill=fill,
                                 outline=None if variant == 'primary' else (64, 64, 64), width=S)
        lx = x + (w - tw) / 2
        if icon: self.icon(icon, lx + 8, y + h / 2, 16, tc); lx += 26
        self.runs(lx, y + h / 2, label, TYPE['sm'], tc, 'Medium')
        return y + h

    def row(self, y, title, subtitle=None, x=12, chev=True, h=60):
        """SimpleListRow: title (md semibold) over a muted subtitle (xs), chevron right; returns dp y under it"""
        t = self.t
        if subtitle:
            self.runs(x + 4, y + h * 0.36, title, TYPE['md'], t['fg'], 'Medium')
            self.runs(x + 4, y + h * 0.70, subtitle, TYPE['xs'], t['muted_fg'])
        else:
            self.runs(x + 4, y + h / 2, title, TYPE['md'], t['fg'], 'Medium')
        if chev: self.icon('chev', self.w / S - x - 12, y + h / 2, 16, t['muted_fg'])
        return y + h

    def avatar(self, cx, cy, r, img, fill=(94, 160, 176)):
        """UserAvatar: a picture (RGBA cut-out, e.g. a character's head) in a circle; cx, cy, r in dp"""
        n = int(2 * r * S); k = 4; m = Image.new('L', (n * k, n * k), 0); ImageDraw.Draw(m).ellipse((0, 0, n * k - 1, n * k - 1), fill=255)
        a = Image.new('RGB', (n, n), fill); h = img.crop(img.getbbox()); w_ = int(n * 1.04); h = h.resize((w_, round(h.height * w_ / h.width)), Image.LANCZOS)
        a.paste(h, ((n - h.width) // 2, int(n * 0.06)), h); self.im.paste(a, (int((cx - r) * S), int((cy - r) * S)), m.resize((n, n), Image.LANCZOS))

    def switch(self, x, cy, on, w=44, h=24):
        """FSwitch with its left edge at x (dp)"""
        t = self.t; d = self.d; r = h / 2
        d.rounded_rectangle((x * S, (cy - r) * S, (x + w) * S, (cy + r) * S), radius=int(r * S), fill=t['primary'] if on else (62, 62, 62))
        kx = x + w - r if on else x + r; rr = r - 2
        d.ellipse(((kx - rr) * S, (cy - rr) * S, (kx + rr) * S, (cy + rr) * S), fill=t['bg'])

    def divider(self, y, x=12):
        self.d.line((x * S, y * S, self.w - x * S, y * S), fill=t_border(self.t), width=S)

    def cover(self, y, img, title, subtitle, inset=12, aspect=1032 / 534, radius=16):
        """CoverHero: picture in a rounded card (inset 12, aspect 1032/534) + frosted glass band at its base"""
        cw = self.w / S - 2 * inset; ch = cw / aspect
        X0, Y0, X1, Y1 = int(inset * S), int(y * S), int((inset + cw) * S), int((y + ch) * S)
        src = img.convert('RGB'); sw, sh = src.size; k = max((X1 - X0) / sw, (Y1 - Y0) / sh)
        r = src.resize((int(sw * k) + 1, int(sh * k) + 1), Image.LANCZOS)
        ox, oy = (r.width - (X1 - X0)) // 2, (r.height - (Y1 - Y0)) // 2
        r = r.crop((ox, oy, ox + X1 - X0, oy + Y1 - Y0))
        m = Image.new('L', r.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, r.width - 1, r.height - 1), radius=radius * S, fill=255)
        # glass band: bottom 12 dp inset, blur of the picture under it, black 42 %, white 14 % border, 4 dp strip
        f1, f2 = _f(TYPE['sm'], 'Bold'), _f(TYPE['xs2']); maxw = r.width - 12 * S * 2 - 36 * S; sub = ['']
        for w_ in subtitle.split():                                   # subtitle: max 2 lines (maxLines: 2)
            t_ = (sub[-1] + ' ' + w_).strip()
            if f2.getlength(t_) <= maxw or not sub[-1]: sub[-1] = t_
            elif len(sub) < 2: sub.append(w_)
        bh = 40 + 15 * len(sub); bx0, by0, bx1, by1 = 12 * S, r.height - (12 + bh) * S, r.width - 12 * S, r.height - 12 * S
        blur = r.crop((bx0, by0, bx1, by1)).filter(ImageFilter.GaussianBlur(10 * S))
        r.paste(blur, (bx0, by0)); dd = ImageDraw.Draw(r, 'RGBA')
        dd.rounded_rectangle((bx0, by0, bx1, by1), radius=14 * S, fill=(0, 0, 0, 107), outline=(255, 255, 255, 36), width=S)
        dd.rounded_rectangle((bx0 + 10 * S, by0 + 12 * S, bx0 + 14 * S, by1 - 12 * S), radius=2 * S, fill=(250, 250, 250, 230))
        dd.text((bx0 + 24 * S, by0 + 19 * S), title, font=f1, fill=(255, 255, 255), anchor='lm')
        for i, ln in enumerate(sub):
            dd.text((bx0 + 24 * S, by0 + (37 + 15 * i) * S), ln, font=f2, fill=(255, 255, 255, 235), anchor='lm')
        self.im.paste(r, (X0, Y0), m)
        return y + ch

    def dim(self):
        """modal barrier over everything drawn so far"""
        ov = Image.new('RGBA', self.im.size, self.t['barrier']); self.im.paste(ov, (0, 0), ov)

    def sheet(self, tiles, pad=12, bottom=34):
        """modal bottom sheet holding one FTileGroup: tiles = [(title, subtitle or None), ...]; returns dp y of its top"""
        t = self.t; th = [60 if s else 48 for _, s in tiles]; gh = sum(th)
        top = self.h / S - bottom - gh - pad * 2
        self.d.rounded_rectangle((0, top * S, self.w, self.h + 40), radius=16 * S, fill=t['bg'])
        x0, x1 = pad, self.w / S - pad; y = top + pad
        self.d.rounded_rectangle((x0 * S, y * S, x1 * S, (y + gh) * S), radius=8 * S, fill=t['bg'], outline=(52, 52, 52), width=S)
        for i, ((ti, su), h) in enumerate(zip(tiles, th)):
            if i: self.d.line((x0 * S, y * S, x1 * S, y * S), fill=(52, 52, 52), width=S)
            if su:
                self.runs(x0 + 14, y + h * 0.36, ti, TYPE['sm'], t['fg'], 'Medium')
                self.runs(x0 + 14, y + h * 0.70, su, TYPE['xs'], t['muted_fg'])
            else:
                self.runs(x0 + 14, y + h / 2, ti, TYPE['sm'], t['fg'], 'Medium')
            y += h
        return top

    def save(self, path):
        os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
        self.im.save(path, quality=94) if path.lower().endswith(('.jpg', '.jpeg')) else self.im.save(path)
        return path


def t_border(t):
    return tuple(t['border']) + (255,)
