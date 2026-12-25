"""Shared checks for the acting layer: moods, listening, the opening dialog, the big audience, morphs and music beats.
Run from a prepared episode, e.g. videos/12_layanan_publik."""
from multiprocessing import get_context

import numpy as np
from PIL import Image, ImageDraw

import beats
import char4
import moods
from boot import kit


def mood_pose(job):
    """one pose, both orientations: every mood changes the face, only the face, and leaves no trace"""
    name, flip = job; B = char4.base(name, flip); rest = np.asarray(char4._face(B['img'], B, 0, 0)).astype(int); seen = {}
    eyes = moods._eyes(B); assert len(eyes) == 2, f'{name}: two eyes expected'
    for side in (0, 1):
        x, y, patch, m = moods._brow_cut(B, side); ex = sum(eyes[side][0]['box'][::2]) / 2
        assert m.sum() > 60, f'{name}: eyebrow {side} not found, check moods.BROWS'
        assert abs(x + m.shape[1] / 2 - ex) < 1.1 * B['eye_px'][0], f'{name}: eyebrow {side} is not over its eye'
    for kind, full in moods.MOODS.items():
        for u in (0.0, full):
            assert np.array_equal(np.asarray(moods.draw(B, kind, u, 0, 0)).astype(int), rest), f'{name} {kind}: jumps at u={u}'
        im = np.asarray(moods.draw(B, kind, full / 2, 0, 0)).astype(int); seen[kind] = im
        d = np.abs(im - rest).sum(2) > 60; assert d.sum() > 150, f'{name} {kind}: nothing to see'
        ys, xs = np.nonzero(d); ax, ay = B['A']
        assert xs.min() > ax - 0.75 * B['face'] and xs.max() < ax + 0.75 * B['face'], f'{name} {kind}: paints outside the face'
        assert ys.max() < B['M'][1] + 0.6 * B['e2m'], f'{name} {kind}: paints below the mouth'
        assert (im[..., 3] == rest[..., 3]).all(), f'{name} {kind}: changes the outline'
        if name.startswith('gufron'): continue                                # his moustache keeps the talking mouth
        assert (np.asarray(moods.draw(B, kind, full / 2, 0, 0.9)).astype(int) != im).any(), f'{name} {kind}: lips do not talk'
    kinds = list(seen)
    for i, a in enumerate(kinds):
        for b in kinds[i + 1:]:
            assert (np.abs(seen[a] - seen[b]).sum(2) > 60).sum() > 40, f'{name}: {a} and {b} look the same'
    return name


def check_moods(pool):
    names = [*char4.POSES, *char4.HEADS]; assert set(names) == set(moods.BROWS), 'moods.BROWS and the poses differ'
    pool.map(mood_pose, [(n, f) for n in names for f in (0, 1)], chunksize=2)
    lst = [(10, 'worried', 4.0), (20, 'laugh')]; half = moods.MOODS['worried'] / 2
    assert char4.react_at(12, lst) == ('worried', half) and char4.react_at(14.2, lst) is None
    assert abs(char4.react_at(13.9, lst)[1] - (moods.MOODS['worried'] - 0.1)) < 1e-6
    for k, full in moods.MOODS.items():
        us = np.arange(0, full, 1 / 60); p = np.array([char4.react_motion(k, u) for u in us])
        assert np.abs(np.diff(p, axis=0)).max() < 4 and np.abs(p[[0, -1]]).max() < 1, f'{k}: the body jumps'
        assert moods.motion(k, full / 2 - 1e-3)[1] - moods.motion(k, full / 2 + 1e-3)[1] < 0.2
    print(f'PASS {len(moods.MOODS)} moods on {len(names)} faces, both orientations, holding, talking and clean endings')


def check_dialog(scene):
    scene.update(DUO=[(0, 4)], ACTING=False); assert scene['duo_mix'](0) < 0.01                      # old episodes as they were
    scene['ACTING'] = True; assert scene['duo_mix'](0) == 1 and scene['duo_mix'](5) == 0
    voice = lambda t0, t1: (lambda g: 0.7 * abs(np.sin(g * 9)) if t0 <= g < t1 else 0.0)
    me, you = voice(6, 9), voice(1, 5)
    track = [(2, 3, 2, -1)]
    assert char4.gaze_at(2, track)[0] == char4.gaze_at(3, track)[0] == 0
    assert char4.gaze_at(2.5, track) == (1, 10, -7)
    assert 0 < char4.gaze_at(2.92, track)[0] < char4.gaze_at(2.08, track)[0] < 1
    for flip in (False, True):
        def frame(t, gaze):
            return char4.render_presenter(t, [(0, 'baim_arms', flip)], me, 340, 1400,
                                          partner=(you, -1, 1), gaze=gaze)[0].tobytes()
        for t in (2, 2.5, 3):
            assert (frame(t, track) != frame(t, ())) == (t == 2.5)
    print('PASS timed gaze, both directions, smooth return to listening')
    a = char4.listen(3, me, you, -1); b = char4.listen(7.5, me, you, -1)
    assert a['turn'] < b['turn'] < 0 and a['lean'] < b['lean'] < 0, 'the listener must turn and lean toward the speaker'
    nods = [t for t, _ in char4._talk(you)[1]]
    assert 2 <= len(nods) <= 4 and all(y - x >= 1.7 for x, y in zip(nods, nods[1:])), nods
    assert max(char4.listen(t, me, you, -1)['nod'] for t in np.arange(1, 5, 0.05)) > 2
    assert max(abs(char4.listen(t, me, you, -1)['nod']) for t in np.arange(6.6, 8.6, 0.05)) < 0.5, 'nods to itself'
    still = [np.asarray(char4.pose_canvas('baim_arms', 0, 0, 0, dict(turn=t))).astype(int) for t in (0, 10)]
    ys, xs = np.nonzero(np.abs(still[0] - still[1]).sum(2) > 30); assert (still[0][..., 3] == still[1][..., 3]).mean() > 0.996
    assert len(xs) > 1000 and xs.min() > char4.AX - 170 and xs.max() < char4.AX + 170, 'a head turn must stay in the face'
    print('PASS dialog on frame 0, listener turns, leans and nods, hair and shoulders stay put')


def check_audience(scene):
    scene['CROWD'] = 'stadium'; low = 0; tops = []
    for f in range(-12, 60):
        im = Image.new('RGB', (1080, 1920)); scene['crowd'](im, 3 + f / 30, [3, 3.55], 1000, claps=(3, 4)); x0, y0, x1, y1 = im.getbbox()
        low = max(low, y1); tops.append(y0); assert x0 >= 0 and x1 <= 960, (x0, x1)
    assert low <= scene['LY'].CAPTION_BAND[0] + 4 and min(tops) > 690, (low, min(tops))
    scene['CROWD'] = 'rows'; a, b = (Image.new('RGB', (1080, 1920)) for _ in range(2))
    scene['crowd'](a, 3.2, [3], 1000); scene['crowd'](b, 3.2, [3], 1000, t_in=1); assert a.tobytes() == b.tobytes()
    print(f'PASS audience between y {min(tops)} and {low}, clear of chips and captions')


def check_morph(scene):
    A = Image.new('RGB', (1080, 1920), (12, 24, 66)); B = Image.new('RGB', (1080, 1920), (8, 50, 60))
    ImageDraw.Draw(A).ellipse((200, 500, 600, 900), fill=(230, 120, 60)); ImageDraw.Draw(A).text((250, 460), 'x', fill='white')
    ImageDraw.Draw(B).rounded_rectangle((420, 760, 900, 1080), 30, fill=(250, 250, 250))
    box = ((190, 490, 610, 910), (400, 740, 920, 1100)); f = scene['morph']
    assert f(A, B, 0, box) is A and f(A, B, 1, box) is B
    area = []
    for p in (0.02, 0.25, 0.5, 0.75, 0.98):
        a = np.asarray(f(A, B, p, box)).astype(int); _, _, m, _ = scene['_cutout'](Image.fromarray(a.astype(np.uint8)), (150, 420, 950, 1130)); area.append(int(m.sum()))
    lo, hi = sorted((np.pi * 200 ** 2, 480 * 320)); assert all(0.75 * lo < v < 1.35 * hi for v in area), area
    for p, X in ((0.02, A), (0.98, B)): assert np.abs(np.asarray(f(A, B, p, box)).astype(int) - np.asarray(X)).mean() < 2.5
    print('PASS morph keeps one whole object from the first to the last frame', area)


def check_beats():
    n = np.arange(int(0.12 * beats.SR)); rs = np.random.RandomState(1)
    for bpm in (72, 96, 128):
        y = rs.randn(beats.SR * 40) * 0.01; tt = np.arange(0.4, 39.5, 60 / bpm)
        for t in tt: i = int(t * beats.SR); y[i:i + len(n)] += 0.5 * np.exp(-n / 300) * np.sin(n * 0.35)
        b, got, clear = beats.track(y.astype(np.float32))
        assert abs(got - bpm) < 1 and clear > beats.CLEAR and max(np.abs(tt - x).min() for x in b[2:-2]) < 0.02, (bpm, got, clear)
    assert beats.track((rs.randn(beats.SR * 40) * 0.1).astype(np.float32))[2] < beats.CLEAR, 'noise has no beat'
    gaps = [(1.0, 1.4), (2.0, 2.05), (5.0, 6.0)]; grid = [1.1, 2.1, 5.5]
    assert [n_ for _, n_, _ in beats.nudge([1.2, 2.03, 3.0, 5.2], grid, gaps, 0.12)] == [1.1, 2.03, 3.0, 5.2]
    b = np.arange(0.3, 60, 0.6); skip, grid, res = beats.best_start(b, 60.0, 80.0, 100, [2.0, 5.0, 8.0], [(1.9, 2.1), (4.9, 5.1), (7.9, 8.1)], 0.05)
    assert [w for *_, w in res] == ['on the beat'] * 3 and 0 <= skip < 1.2 and abs(max(grid) - 80) < 0.7, (skip, res)
    print('PASS beats within 20 ms at 72, 96 and 128 bpm, noise refused, cuts stay inside their silence')


if __name__ == '__main__':
    scene = {'__name__': 'check_acting'}; kit(scene, 'scene_kit'); kit(scene, 'scene_main')
    check_beats(); check_dialog(scene); check_morph(scene); check_audience(scene)
    with get_context('spawn').Pool(4) as p: check_moods(p)
