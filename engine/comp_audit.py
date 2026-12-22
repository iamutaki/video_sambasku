"""Composition audit (SKILL.md "Audit motion designer sosmed"): what the contact sheet shows by eye but qa.py never
measured. Per scene: how much of the content zone is filled, whether the presenter outweighs the content, whether the
scene uses the standard layout (headline on top + presenter at the bottom); per video: background colour families and
frames where the content zone is empty (mostly at cuts, where one scene has left before the next arrived).

    python ../../engine/comp_audit.py times                 # mid-scene times, paste them into `render_video.py frames`
    python ../../engine/comp_audit.py stills [--sparse 3,7] # work/frames/f_*.png (rendered WITHOUT --guides)
    python ../../engine/comp_audit.py "work/Name.mp4"       # finished video (the file without captions)

Run from the episode folder. --sparse = scene indexes that are empty on purpose (one big kinetic word, a hold).
Prints one row per scene, then PASS/WARN lines. Advisory, exit code 0: fix every WARN before the full render, or say
in the scene's comment why it stays. Baseline (14 / 15 v1): fill median 22 / 27 % (8 and 6 scenes under 20 %), presenter
heavier than content in 11/18 and 6/16 scenes, navy on 17/18 and 15/16 scenes, standard layout 8 and 5 scenes in a
row, empty content zone in 7.7 / 1.9 % of frames."""
import sys, os, re, glob, json, subprocess
import numpy as np
import config as C

W, H = 1080, 1920
ZONE = (470, 1140, 64, 1016)       # content zone under the headline/chip block, above the caption band
PRES = (1250, 1920, 0, 1080)       # where the parked presenter stands
HEAD = (330, 440, 100, 980)        # headline rows
DIFF = 60                          # summed RGB distance from the zone's own median colour = "something is drawn here"

FILL_MIN, FILL_MED = 0.20, 0.30    # per scene / median over the video
PRES_RATIO, PRES_SHARE = 1.5, 0.5  # presenter px / content px above this = presenter heavier; allowed share of scenes
STD_RUN, STD_SHARE = 3, 0.5        # standard layout: max scenes in a row, max share of scenes
BG_FAMILIES, BG_SHARE = 3, 0.6     # at least 3 colour families, none on more than 60 % of scenes
EMPTY_PCT, EMPTY_RUN = 3.0, 0.3    # empty content zone: max % of frames, max run in seconds


def coverage(a, box):
    y0, y1, x0, x1 = box
    z = a[y0:y1, x0:x1].astype(np.int32)
    bg = np.median(z.reshape(-1, 3), 0)
    return float((np.abs(z - bg).sum(2) > DIFF).mean())


def measure(a):
    fill = coverage(a, ZONE)
    pres = coverage(a, PRES)
    y0, y1, x0, x1 = HEAD
    head = int((a[y0:y1, x0:x1].min(2) > 215).any(1).sum()) >= 20
    zone_px = fill * (ZONE[1] - ZONE[0]) * (ZONE[3] - ZONE[2])
    pres_px = pres * (PRES[1] - PRES[0]) * (PRES[3] - PRES[2])
    bg = np.concatenate([np.median(a[0:260].reshape(-1, 3), 0), np.median(a[900:1100, 0:40].reshape(-1, 3), 0)])
    return dict(fill=fill, ratio=pres_px / max(zone_px, 1.0), std=head and pres > 0.12, bg=bg)


def scenes():
    bnd = C.load_targets()
    dur = C.duration(C.find_audio())
    return list(zip([0.0] + bnd, bnd + [dur]))


def frame_at(path, t):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.2f' % t, '-i', path, '-frames:v', '1', '-s', '%dx%d' % (W, H),
                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3) if len(raw) == W * H * 3 else None


def empty_frames(path):
    """10 fps scan of the content zone: % of frames with almost nothing drawn, and the runs of 0.3 s or more"""
    p = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'fps=10,scale=108:192', '-f', 'rawvideo',
                        '-pix_fmt', 'rgb24', '-'], capture_output=True)
    a = np.frombuffer(p.stdout, np.uint8).reshape(-1, 192, 108, 3).astype(np.int32)
    z = a[:, ZONE[0] // 10:ZONE[1] // 10, ZONE[2] // 10:ZONE[3] // 10]
    bg = np.median(z.reshape(len(z), -1, 3), 1)[:, None, None, :]
    low = (np.abs(z - bg).sum(3) > DIFF).mean((1, 2)) < 0.04
    runs, s = [], None
    for i, v in enumerate(list(low) + [False]):
        if v and s is None: s = i
        if not v and s is not None:
            if (i - s) / 10 >= EMPTY_RUN: runs.append((s / 10, i / 10))
            s = None
    return 100.0 * low.mean(), runs


def families(bgs, thr=30.0):
    reps, count = [], []
    for b in bgs:
        for k, r in enumerate(reps):
            if np.abs(b - r).max() < thr: count[k] += 1; break
        else: reps.append(b); count.append(1)
    return count


def report(rows, sparse, empty=None):
    print('scene  time    fill  pres/isi  layout')
    for i, t, m in rows:
        flag = ' <- isi kecil' if m['fill'] < FILL_MIN and i not in sparse else ''
        flag += ' <- presenter lebih berat' if m['ratio'] > PRES_RATIO else ''
        print('%5d %6.2f %5.0f%% %8.1fx  %s%s' % (i, t, m['fill'] * 100, m['ratio'], 'standar' if m['std'] else 'lain', flag))
    n = len(rows); res = []
    say = lambda ok, msg: res.append(('PASS' if ok else 'WARN', msg))
    fills = np.array([m['fill'] for i, _, m in rows if i not in sparse] or [0.0])
    small = [i for i, _, m in rows if m['fill'] < FILL_MIN and i not in sparse]
    say(not small and np.median(fills) >= FILL_MED,
        'isi zona konten: median %.0f%% (target >= %.0f%%), adegan < %.0f%%: %s' % (
            np.median(fills) * 100, FILL_MED * 100, FILL_MIN * 100, ', '.join(map(str, small)) or 'tidak ada'))
    heavy = sum(m['ratio'] > PRES_RATIO for _, _, m in rows)
    say(heavy <= PRES_SHARE * n, 'presenter lebih berat dari isi di %d/%d adegan (maks %.0f%%)' % (heavy, n, PRES_SHARE * 100))
    std = [m['std'] for _, _, m in rows]; run = best = 0
    for s in std: run = run + 1 if s else 0; best = max(best, run)
    say(best <= STD_RUN and sum(std) <= STD_SHARE * n,
        'tata letak standar (judul + presenter bawah) di %d/%d adegan, paling panjang %d berturut-turut (maks %d, maks %.0f%%)' % (
            sum(std), n, best, STD_RUN, STD_SHARE * 100))
    fam = families([m['bg'] for _, _, m in rows])
    say(len(fam) >= BG_FAMILIES and max(fam) <= BG_SHARE * n,
        'keluarga warna latar: %d, terbanyak di %d/%d adegan (min %d, maks %.0f%%)' % (len(fam), max(fam), n, BG_FAMILIES, BG_SHARE * 100))
    if empty is not None:
        pct, runs = empty
        say(pct <= EMPTY_PCT and not runs, 'frame zona konten kosong: %.1f%% (maks %.0f%%), rentang >= %.1f dtk: %s' % (
            pct, EMPTY_PCT, EMPTY_RUN, ', '.join('%.1f-%.1f' % r for r in runs) or 'tidak ada'))
    for s, msg in res: print('%-4s %s' % (s, msg))


def main():
    args = sys.argv[1:]
    if not args: sys.exit(__doc__)
    sparse = set()
    if '--sparse' in args:
        k = args.index('--sparse'); sparse = {int(x) for x in args[k + 1].split(',') if x}; del args[k:k + 2]
    sc = scenes()
    if args[0] == 'times':
        print(' '.join('%.2f' % (a + 0.6 * (b - a)) for a, b in sc)); return
    rows = []
    if args[0] == 'stills':
        from PIL import Image
        best = {}
        for f in glob.glob(C.WORK + 'frames/f_*.png'):
            t = float(re.findall(r'f_([\d.]+)\.png', f)[0])
            i = next((k for k, (a, b) in enumerate(sc) if a <= t < b), len(sc) - 1)
            a, b = sc[i]; d = abs(t - (a + 0.6 * (b - a)))
            if i not in best or d < best[i][0]: best[i] = (d, t, f)
        if not best: sys.exit('belum ada still: jalankan render_video.py frames $(comp_audit.py times), tanpa --guides')
        for i in sorted(best):
            _, t, f = best[i]
            rows.append((i, t, measure(np.asarray(Image.open(f).convert('RGB').resize((W, H))))))
        missing = [i for i in range(len(sc)) if i not in best]
        if missing: print('catatan: adegan tanpa still: %s' % ', '.join(map(str, missing)))
        report(rows, sparse); return
    path = args[0]
    for i, (a, b) in enumerate(sc):
        t = a + 0.6 * (b - a); fr = frame_at(path, t)
        if fr is not None: rows.append((i, t, measure(fr)))
    report(rows, sparse, empty_frames(path))


if __name__ == '__main__':
    main()
