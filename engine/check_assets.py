"""Regression checks for shared assets. Run from a prepared episode, e.g. videos/12_layanan_publik."""
import os
from pathlib import Path

from PIL import Image, ImageChops

import char4
import config
import props
from boot import kit


def check_faces():
    for name in char4.POSES:
        for flip in (0, 1):
            base = char4.base(name, flip)
            # A rejected swap must leave the caller's eyes and mouth intact.
            face = base['img'].copy()
            for kind in char4.EXPR_OF:
                if char4._expr_swap(face, base, kind, char4.REACT_DUR[kind] - 0.06):
                    raise AssertionError(f'{name} {kind}: reaction did not end')
            if face.tobytes() != base['img'].tobytes():
                raise AssertionError(f'{name}: face changed after reaction expired')
            if name.startswith('baim_'):
                sad, laugh = (char4.pose_canvas(name, flip, 0, 0, react=(kind, 0.4))
                              for kind in ('sad', 'laugh'))
                if sad.tobytes() == laugh.tobytes():
                    raise AssertionError(f'{name} flip={flip}: sad and laugh are identical')
    print(f'PASS {len(char4.POSES)} poses, both orientations, reaction expiry and Baim expressions')


def check_chibi(scene):
    library = Path(os.getenv('SAMBASKU_LIBRARY') or Path(config.ENGINE).parent / 'asset_library')
    files = sorted(library.glob('sprites_hd/*/chibi/chibi_*.png'))
    if not files:
        raise AssertionError(f'No chibi sprites under {library}')
    for path in files:
        name, kind = path.parents[1].name, path.stem[len('chibi_'):]
        canvas = Image.new('RGB', (360, 240))
        scene['chibi'](canvas, name, kind, 180, 210, 170, 1, 0, sfx=None)
        if not canvas.getbbox():
            raise AssertionError(f'Empty sprite: {path}')
    print(f'PASS {len(files)} chibi sprites via chibi()')


def check_crowd(scene):
    cast = scene['CROWD_FRONT'] + scene['CROWD_BACK']
    if len({c for c, flip in cast}) != len(cast):
        raise AssertionError('Repeated character in default crowd')
    for height in (140, 180):
        for step in (0, 10):
            left, right = scene['_hand']((250, 195, 148), (69, 81, 106), height, step)
            overlap = ImageChops.darker(left.getchannel('A'), right.getchannel('A'))
            if (overlap.getextrema()[1] > 128) != (step == 0):
                raise AssertionError(f'Incorrect clap contact at height {height}, step {step}')
    for frame in range(36):
        im = Image.new('RGB', (1080, 1300))
        scene['claps_at'](im, frame / 30, 540, 1152, 180, (250, 195, 148), 0, 1)
        box = im.getbbox()
        if box and box[3] > scene['LY'].CAPTION_BAND[0]:
            raise AssertionError(f'Hands overlap captions at frame {frame}')
        if 5 <= frame < 30 and not box:
            raise AssertionError(f'Missing hands at frame {frame}')
    print(f'PASS {len(cast)} distinct audience members, 36 clap frames')


def check_props():
    for kind in props.KINDS:
        for width in (96, 400):
            art = props.get(kind, width)
            if art.width != width or not art.getbbox():
                raise AssertionError(f'Invalid prop: {kind} at {width}px')
    for kind, options in [('padlock', dict(open_=True)), ('calendar', dict(day=9))]:
        if props.get(kind, 96).tobytes() == props.get(kind, 96, **options).tobytes():
            raise AssertionError(f'No change in {kind} for {options}')
    print(f'PASS {len(props.KINDS)} props at two sizes, lock and calendar states')


if __name__ == '__main__':
    scene = {}
    kit(scene, 'scene_kit')
    check_chibi(scene)
    check_props()
    check_crowd(scene)
    check_faces()
