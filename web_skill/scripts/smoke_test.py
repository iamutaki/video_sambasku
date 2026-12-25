"""Does the engine render here? Draws two stills of a throwaway episode (fake narration, redrawn app screen).
  python scripts/smoke_test.py WORKSPACE/content_video [--full]     --full also renders the video, joins it and runs QA
The result is videos/99_smoke/work/frames/sheet.jpg; delete videos/99_smoke afterwards."""
import json, os, subprocess, sys

cv = os.path.abspath(sys.argv[1]); full = '--full' in sys.argv; ep = os.path.join(cv, 'videos', '99_smoke'); E = os.path.join(cv, 'engine')
SCENES = '''def S0(g):
    im=bg4(g,'navy'); htxt(im,'Uji engine',540,HY,72,g,-0.4); prop(im,'calendar',470,800,420,g,-0.3)
    return im
def S1(g):
    ts=BND[1]; im=bg4(g,'teal'); htxt(im,'Cari kata',540,HY,66,g,ts+0.1); box=(130,560,830,740); ks=[(ts,(540,300,0.65))]
    picwin(im,V2.src('uji'),g,ks,box,ts+0.1); crowd(im,g,[ts+1.2],claps=(ts+1.0,ts+2.0))
    return im
SC4=[S0,S1]
'''


def run(*a):
    r = subprocess.run([sys.executable, *a], cwd=ep, capture_output=True, text=True)
    print(r.stdout[-900:].rstrip())
    if r.returncode: raise SystemExit('FAIL  %s\n%s' % (' '.join(map(os.path.basename, a[:1])), r.stderr[-1500:]))


if not os.path.isdir(ep):
    subprocess.run([sys.executable, os.path.join(E, 'new_episode.py'), '99_smoke', 'Uji engine'], check=True, capture_output=True)
W = os.path.join(ep, 'work')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i',
                "aevalsrc='0.3*sin(2*PI*180*t)*(0.6+0.4*sin(2*PI*5*t))*(lt(t,1.8)+between(t,2.3,4))':d=4.2:s=44100",
                os.path.join(ep, 'input', 'uji.wav')], check=True)
open(os.path.join(W, 'script.txt'), 'w').write('Muridku sekalian, ini cuma uji.\nCari kata Sambas di sini, ya!\n')
json.dump([2.05], open(os.path.join(W, 'targets.json'), 'w')); json.dump({'uji': ['uji_layar']}, open(os.path.join(W, 'roles.json'), 'w'))
rv = os.path.join(W, 'scripts', 'render_video.py'); s = open(rv).read()
if 'def S0' in s and 'Uji engine' in s and 'picwin' not in s:
    a = s.index('def S0(g):'); b = s.index('TRANS={'); s = s[:a] + SCENES + '\n' + s[b:]
    s = s.replace("VIDS={'vid':'REKAMAN.mp4'}", 'VIDS={}').replace('LCUES=[]', "LCUES=mk_cues([(0.0,'arman_open',1)])").replace('DUO=[]', 'DUO=[(-0.5,1.9)]').replace("screen=lambda: vscreen(2.0,(192,60,1.0))", "screen=lambda: sshot('uji',(192,60,1.0))")
    s = s.replace("pose='gufron_point')", "pose='gufron_open')")
    open(rv, 'w').write(s)
run('-c', "import sys; sys.path.insert(0,%r); from mockui import Mock; import config as C\n"
          "m=Mock(); m.status(); y=m.header('Cari kata'); m.field(y+8,value='semari'); m.save(C.IN+'uji_layar.png')" % E)
run(os.path.join(E, 'analyze_audio.py'))
if not os.path.exists(os.path.join(W, 'asr.json')): run(os.path.join(E, 'asr_estimate.py'))
run(rv, 'frames', '1.2', '3.4')
run(os.path.join(E, 'sheet.py'))
if full:
    run(rv, 'all'); run(os.path.join(E, 'assemble.py'), 'Uji.mp4')
    run(os.path.join(E, 'capt.py'), 'work/script.txt', 'work/Uji.mp4', 'work/Uji captions.mp4')
print('PASS  look at', os.path.join(W, 'frames', 'sheet.jpg'))
