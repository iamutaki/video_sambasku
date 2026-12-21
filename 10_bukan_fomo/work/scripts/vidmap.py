"""Map a screen recording before writing scenes (Tuan, after 11): what happens when, and where the finger tapped.

    python work/scripts/vidmap.py input/REKAMAN.mp4 [--name vid] [--no-extract]

1. extracts 30 fps JPGs to work/<name>/f00001.jpg (what vframe()/vscreen() read; skipped with --no-extract)
2. finds events on a small grey copy:
   - scroll: the page moves up/down (phase correlation, dy in source px, + = content moves up = scrolling down)
   - change: the screen changes and it is not a scroll (new page, sheet opens, dialog)
   - tap: a small local change shortly before a change or the start of a scroll (Flutter/Android ripple or the
     pressed state of a button); x, y = its centre in source px. Candidates, so check them on the sheet.
3. writes work/<name>_map.json and work/frames/<name>_map.jpg: one thumbnail per event, tap marked with a gold ring.
Scenes use the times for vclip()/vscreen() and the tap points for taps=[(g,(x,y))] (render_video.py)."""
import json
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw

FPS = 30
SMALL_W = 192


def extract(src, out):
    os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        if f.endswith('.jpg'):
            os.remove(os.path.join(out, f))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', 'fps=%d' % FPS, '-q:v', '2',
                    os.path.join(out, 'f%05d.jpg')], check=True)


def frames(src):
    cap = cv2.VideoCapture(src)
    fps = cap.get(cv2.CAP_PROP_FPS) or FPS
    W = cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    step = fps / FPS
    out, i, nxt = [], 0, 0.0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        if i >= nxt - 1e-6:
            g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
            k = SMALL_W / g.shape[1]
            out.append(cv2.resize(g, (SMALL_W, int(g.shape[0] * k)), interpolation=cv2.INTER_AREA).astype(np.float32))
            nxt += step
        i += 1
    return out, W / SMALL_W


def analyse(F):
    """per frame: global diff, vertical shift, residual after the shift, mask of changed pixels"""
    H, W = F[0].shape
    band = slice(int(H * 0.12), int(H * 0.88))            # skip the status bar and the bottom nav
    win = cv2.createHanningWindow((W, band.stop - band.start), cv2.CV_32F)
    rows = [dict(d=0.0, dy=0.0, res=0.0, mask=None)]
    for a, b in zip(F, F[1:]):
        d = float(np.abs(b - a).mean())
        (sx, sy), resp = cv2.phaseCorrelate(a[band], b[band], win)
        dy = -sy if resp > 0.25 and abs(sx) < 1.5 else 0.0
        M = np.float32([[1, 0, 0], [0, 1, -dy]])
        bs = cv2.warpAffine(b, M, (W, H), borderMode=cv2.BORDER_REPLICATE) if abs(dy) >= 0.75 else b
        diff = np.abs(bs - a)
        diff[:int(H * 0.04)] = 0                           # clock / status icons tick by themselves
        res = float(diff[band].mean())
        rows.append(dict(d=d, dy=dy, res=res, mask=diff > 18))
    return rows


def events(rows, kx):
    """group active frames (scroll or change, gaps under 0.2 s joined) into events; drop the tiny ones"""
    n = len(rows)
    act = [abs(r['dy']) >= 0.75 or r['res'] > 2.2 for r in rows]
    ev, i = [], 1
    while i < n:
        if not act[i]:
            i += 1
            continue
        j, gap = i, 0
        while j + 1 < n and gap <= 6:
            j += 1
            gap = 0 if act[j] else gap + 1
        j -= gap
        dy = sum(r['dy'] for r in rows[i:j + 1]) * kx
        res = sum(r['res'] for r in rows[i:j + 1] if abs(r['dy']) < 0.75)
        e = dict(t0=round((i - 1) / FPS, 2), t1=round(j / FPS, 2))
        if abs(dy) >= 40 and res < 25:
            e.update(kind='scroll', dy=round(dy))
        elif res >= 6:
            e.update(kind='change')
            if abs(dy) >= 40:
                e['dy'] = round(dy)
        else:
            i = j + 1
            continue
        ev.append(e)
        i = j + 1
    taps = []
    for e in ev:                                           # a tap: small local change just before the event
        if e['kind'] == 'scroll' and abs(e.get('dy', 0)) < 40 * kx:
            continue
        i0 = int(e['t0'] * FPS) + 1
        best = None
        for k in range(max(1, i0 - int(0.7 * FPS)), i0 + 1):
            m = rows[k]['mask']
            if m is None:
                continue
            area = m.mean()
            if 0.0015 < area < 0.12:
                ys, xs = np.nonzero(m)
                if np.ptp(ys) < m.shape[0] * 0.3 and np.ptp(xs) < m.shape[1] * 0.9:
                    best = (k, float(np.median(xs)), float(np.median(ys)))
                    break
        if best:
            k, x, y = best
            taps.append(dict(kind='tap', t0=round((k - 1) / FPS, 2), x=round(x * kx), y=round(y * kx), before=e['t0']))
    return sorted(ev + taps, key=lambda e: e['t0'])


def sheet(src, ev, path):
    cap = cv2.VideoCapture(src)
    fps = cap.get(cv2.CAP_PROP_FPS) or FPS
    tw, cols = 150, 8
    shown = ev[:96]
    th = None
    tiles = []
    for e in shown:
        t = e['t0'] if e['kind'] == 'tap' else e['t1']
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(t * fps))
        ok, f = cap.read()
        if not ok:
            continue
        im = Image.fromarray(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
        k = tw / im.width
        th = int(im.height * k)
        im = im.resize((tw, th))
        d = ImageDraw.Draw(im)
        if e['kind'] == 'tap':
            x, y = e['x'] * k, e['y'] * k
            d.ellipse((x - 11, y - 11, x + 11, y + 11), outline=(255, 214, 10), width=3)
        lab = '%s %.2f' % (e['kind'], e['t0']) + (' dy%d' % e['dy'] if 'dy' in e else '')
        d.rectangle((0, 0, tw, 14), fill=(0, 0, 0))
        d.text((3, 1), lab, fill=(255, 214, 10))
        tiles.append(im)
    if not tiles:
        return
    rows_ = (len(tiles) + cols - 1) // cols
    o = Image.new('RGB', (cols * tw, rows_ * th), (20, 20, 20))
    for i, im in enumerate(tiles):
        o.paste(im, ((i % cols) * tw, (i // cols) * th))
    o.save(path, quality=85)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    name = 'vid'
    if '--name' in sys.argv:
        name = sys.argv[sys.argv.index('--name') + 1]
        args = [a for a in args if a != name]
    src = args[0]
    work = os.path.join(os.getcwd(), 'work')
    if '--no-extract' not in sys.argv:
        extract(src, os.path.join(work, name))
    F, kx = frames(src)
    ev = events(analyse(F), kx)
    json.dump(dict(src=os.path.basename(src), fps=FPS, frames=len(F), events=ev),
              open(os.path.join(work, name + '_map.json'), 'w'), indent=1)
    os.makedirs(os.path.join(work, 'frames'), exist_ok=True)
    sheet(src, ev, os.path.join(work, 'frames', name + '_map.jpg'))
    for e in ev:
        print('%-6s %6.2f %s' % (e['kind'], e['t0'], {k: v for k, v in e.items() if k not in ('kind', 't0')}))
    print('%d frames, %d events -> work/%s_map.json, work/frames/%s_map.jpg' % (len(F), len(ev), name, name))


if __name__ == '__main__':
    main()
