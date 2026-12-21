"""Loads the shared scene kit into an episode's render_video.py namespace (see scene_kit.py)."""
import os

ENGINE = os.path.dirname(os.path.abspath(__file__))


def kit(g, name):
    """exec engine/<name>.py inside the globals g (the episode module), so its helpers see the episode's knobs"""
    p = os.path.join(ENGINE, name + '.py')
    exec(compile(open(p).read(), p, 'exec'), g)
