"""Start an episode on the shared engine: no scripts, sprites or fonts are copied.

  python engine/new_episode.py 13_nama_fitur "Judul Video"        (from content_video/)

Creates videos/13_nama_fitur/ with input/ (narration audio, screenshots, recordings go here) and
work/scripts/render_video.py (knobs + scene skeleton). Screenshot roles for this episode go in work/roles.json
({"role": ["keyword in file name", ...]}), not in engine/config.py."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'): raise SystemExit(__doc__)
ep = sys.argv[1].strip('/'); title = sys.argv[2] if len(sys.argv) > 2 else ep.split('_', 1)[-1].replace('_', ' ').title()
d = os.path.join(ROOT, 'videos', ep)
if os.path.exists(os.path.join(d, 'work', 'scripts', 'render_video.py')): raise SystemExit('already there: ' + d)
os.makedirs(os.path.join(d, 'input'), exist_ok=True); os.makedirs(os.path.join(d, 'work', 'scripts'), exist_ok=True)
tpl = open(os.path.join(ROOT, 'engine', 'templates', 'render_video.py')).read()
open(os.path.join(d, 'work', 'scripts', 'render_video.py'), 'w').write(tpl.replace('{{EP}}', ep).replace('{{TITLE}}', title))
print('videos/%s/  (input/ + work/scripts/render_video.py)\nnext: put the audio and screens in input/, then from that '
      'folder: python ../../engine/tighten.py --dry  (full order: engine/README.md)' % ep)
