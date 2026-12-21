"""Rebuild the presenter sprites as clean pixel art (same character, same poses).

The source sprites are AI pixel art cut 1:1 from the character sheet: blocks of about 6.45 px that are not on a strict
grid, JPEG-like noise inside each block, soft edges and ~15k colours. This script snaps every sprite to ONE uniform grid
(a third of the nominal block, so the face details survive), builds ONE shared palette for all sprites (skin, hair, shirt and
outline are identical in every pose), removes speckle noise and gives every sprite a clean 1-px outline.

Writes ASSETS/px/<name>.png (native resolution, 1 px = 1 art pixel, binary alpha) and ASSETS/px/grid.json
(per sprite: cell size and grid origin in source-sprite px, so the rig's hand-measured eye/mouth/joint points map with
native = (x - x0) / cell). The source sprites stay untouched.
usage: python3 sprite_refine.py [--colors 32] [--sheet OUT.png]"""
import os, sys, json
import numpy as np, cv2
from PIL import Image
import config as C

NAMES = ['bust_point', 'bust_arms', 'bust_open', 'bust_think', 'head_smile', 'head_laugh',
         'chibi_cheer', 'chibi_walk', 'chibi_run', 'chibi_laptop']
BLOCK = 6.45          # nominal block of the source art (edge-profile autocorrelation peaks at 6.3-6.6 in every sprite)
CELL = BLOCK / 3      # target grid: a third of a block. Half a block (3.2 px) turned the eyes into blobs and broke the
                      # smile line; at 2.15 px the catch-lights, lashes and mouth survive
def cell_of(name): return CELL
OUT = C.ASSETS + 'px/'


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def edge_profile(a, axis):
    rgb = a[..., :3].astype(np.float32); al = a[..., 3] > 0
    d = np.abs(np.diff(rgb, axis=axis)).sum(-1)
    m = (al[:, 1:] & al[:, :-1]) if axis == 1 else (al[1:] & al[:-1])
    return (d * m).sum(0 if axis == 1 else 1)


def phase(E, p=BLOCK):
    """grid offset whose lines sit on the strongest colour edges"""
    n = len(E); best = (-1, 0.0)
    for o in np.arange(0, p, 0.125):
        s = E[np.round(np.arange(o, n, p)).astype(int).clip(0, n - 1)].mean()
        if s > best[0]: best = (s, o)
    return best[1]


def luma(c): return c[..., 0] * 0.299 + c[..., 1] * 0.587 + c[..., 2] * 0.114


def downsample(a, ox, oy, CELL):
    """one colour per CELL x CELL cell. Thin dark lines (outline, brows, mouth, iris) win when they cover a third of the
    cell, otherwise the median of the cell; alpha by majority (binary)"""
    x0 = ox % CELL - CELL; y0 = oy % CELL - CELL
    xs = np.arange(x0, a.shape[1], CELL); ys = np.arange(y0, a.shape[0], CELL)
    out = np.zeros((len(ys), len(xs), 4), np.uint8)
    for j, ya in enumerate(ys):
        for i, xa in enumerate(xs):
            c = a[max(0, int(round(ya))):max(1, int(round(ya + CELL))), max(0, int(round(xa))):max(1, int(round(xa + CELL)))].reshape(-1, 4)
            if len(c) == 0: continue
            op = c[c[:, 3] > 127]
            if len(op) * 2 < len(c): continue
            rgb = op[:, :3].astype(np.float32); y = luma(rgb); med = np.median(y)
            dark = rgb[y < med - 60]; light = rgb[y > med + 55]
            if len(dark) * 3 >= len(op): col = np.median(dark, 0)
            elif len(light) * 4 >= len(op) and len(op) == len(c): col = np.median(light, 0)   # eye whites, catch-lights, hair shine
            else: col = np.median(rgb, 0)
            out[j, i, :3] = col; out[j, i, 3] = 255
    return out, (float(x0), float(y0))


def largest_part(o):
    from scipy import ndimage
    m = o[..., 3] > 0; lab, n = ndimage.label(m)
    if n > 1:
        sizes = ndimage.sum(m, lab, range(1, n + 1)); keep = lab == (1 + int(np.argmax(sizes)))
        o[..., 3] = np.where(keep, 255, 0)
    return o


def palette(imgs, k):
    """k-means over DISTINCT colours (5-bit buckets), not pixels: large flat areas (shirt, skin) would otherwise eat
    the palette and the small accents (hair shine, eye whites, lips) would be lost"""
    px = np.concatenate([o[o[..., 3] > 0][:, :3] for o in imgs]).astype(np.uint8)
    _, first = np.unique((px >> 3).astype(np.int32) @ np.array([1024, 32, 1]), return_index=True)
    px = np.concatenate([px[first], px[np.random.RandomState(7).rand(len(px)) < 0.15]])   # + a pixel sample keeps the big areas' shades
    lab = cv2.cvtColor(px[None], cv2.COLOR_RGB2LAB)[0].astype(np.float32)
    cv2.setRNGSeed(7)
    _, _, cen = cv2.kmeans(lab, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 80, 0.1), 8, cv2.KMEANS_PP_CENTERS)
    return cen, cv2.cvtColor(cen.astype(np.uint8)[None], cv2.COLOR_LAB2RGB)[0]


def quantize(o, cen):
    lab = cv2.cvtColor(o[..., :3].reshape(1, -1, 3), cv2.COLOR_RGB2LAB)[0].astype(np.float32)
    return np.argmin(((lab[:, None, :] - cen[None]) ** 2).sum(-1), 1).reshape(o.shape[:2])


def despeckle(idx, m, protect):
    """a lone pixel whose 8 neighbours mostly (>=5) share one other colour takes that colour; never on the edge of
    the sprite or on protected colours (the lightest ones: catch-lights). Real lines are connected, so they stay"""
    h, w = idx.shape; out = idx.copy()
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            if not m[y, x] or idx[y, x] in protect: continue
            nb = idx[y - 1:y + 2, x - 1:x + 2].ravel(); nm = m[y - 1:y + 2, x - 1:x + 2].ravel()
            if not nm.all(): continue
            nb = np.delete(nb, 4)
            if (nb == idx[y, x]).sum() > 0: continue
            v, c = np.unique(nb, return_counts=True)
            if c.max() >= 5: out[y, x] = v[np.argmax(c)]
    return out


def outline(idx, m, outline_i):
    """1-px outline: transparent pixels next to the sprite (4-neighbour) become the outline colour, so every pose has the
    same crisp edge on any background"""
    h, w = m.shape; pm = np.pad(m, 1)
    near = pm[:-2, 1:-1] | pm[2:, 1:-1] | pm[1:-1, :-2] | pm[1:-1, 2:]
    ring = near & ~m
    idx = np.where(ring, outline_i, idx); return idx, m | ring


def main():
    k = int(arg('--colors', 32)); os.makedirs(OUT, exist_ok=True)
    names = [n for n in NAMES if os.path.exists(C.ASSETS + n + '.png')]
    nat, grid = {}, {}
    for n in names:
        a = np.asarray(Image.open(C.ASSETS + n + '.png').convert('RGBA'))
        ox, oy = phase(edge_profile(a, 1)), phase(edge_profile(a, 0))
        o, (x0, y0) = downsample(a, ox, oy, cell_of(n))
        nat[n] = largest_part(o); grid[n] = dict(cell=cell_of(n), x0=round(x0, 3), y0=round(y0, 3), src=list(a.shape[1::-1]))
    cen, pal = palette(list(nat.values()), k)
    L = cv2.cvtColor(pal[None], cv2.COLOR_RGB2LAB)[0][:, 0]
    order = np.argsort(L); outline_i = int(order[0])                 # darkest palette colour = outline
    protect = set(int(i) for i in order[-2:])                         # lightest colours: eye catch-lights survive
    for n in names:
        o = nat[n]; m = o[..., 3] > 0
        idx = despeckle(quantize(o, cen), m, protect)
        idx, m2 = outline(np.pad(idx, 1), np.pad(m, 1), outline_i)   # 1 px border room for the outline
        rgba = np.zeros(idx.shape + (4,), np.uint8); rgba[..., :3] = pal[idx]; rgba[..., 3] = np.where(m2, 255, 0)
        Image.fromarray(rgba).save(OUT + n + '.png')
        grid[n]['x0'] -= cell_of(n); grid[n]['y0'] -= cell_of(n)                 # the pad shifted the origin by one cell
        grid[n]['size'] = [rgba.shape[1], rgba.shape[0]]
        used = len(np.unique(idx[m2]))
        print(f'{n:13s} native {rgba.shape[1]}x{rgba.shape[0]}  colours {used}  grid origin ({grid[n]["x0"]:.2f},{grid[n]["y0"]:.2f})')
    json.dump(dict(cell=cell_of('bust_point'), palette=pal.tolist(), outline=pal[outline_i].tolist(), sprites=grid), open(OUT + 'grid.json', 'w'), indent=1)
    sheet = arg('--sheet', None)
    if sheet:
        tiles = []
        for n in names:
            src = Image.open(C.ASSETS + n + '.png').convert('RGBA'); px = Image.open(OUT + n + '.png')
            h = 3 * src.height; a = src.resize((3 * src.width, h), Image.NEAREST)
            b = px.resize((int(px.width * h / px.height), h), Image.NEAREST)
            t = Image.new('RGBA', (a.width + b.width + 30, h), (16, 30, 80, 255)); t.alpha_composite(a, (0, 0)); t.alpha_composite(b, (a.width + 30, 0))
            tiles.append(t)
        W_ = max(t.width for t in tiles); cv = Image.new('RGB', (W_, sum(t.height + 20 for t in tiles)), (16, 30, 80)); y = 0
        for t in tiles: cv.paste(t.convert('RGB'), (0, y)); y += t.height + 20
        cv.save(sheet); print(sheet)
    print(OUT + 'grid.json', f'cell {cell_of("bust_point"):.3f} px, {k} colours')


if __name__ == '__main__':
    main()
