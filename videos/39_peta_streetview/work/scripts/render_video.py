"""Episode 39_peta_streetview: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/39_peta_streetview/:
  python work/scripts/render_video.py frames 3.5 12.0 --guides --marks     stills + safe-zone audit + indicator check
  python work/scripts/render_video.py hook                                 the first 3 s: who, which face, words, motion
  python work/scripts/render_video.py all                                  full render (parallel)
Override any engine helper by defining it again below the kit line. Reference episode: videos/12_layanan_publik."""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')

# ------------------------------------------------------------------ knobs (defaults in scene_kit.py, bottom)
CTA_T=DUR+1                      # iris reveal of the closing card: the pause before the CTA line, e.g. wt("yuk")-0.3
BG_GRID='lines'                  # canvas grid on the dark moods (Tuan, 16); 'dots' = the look of 03 to 15
SMOOTH_MOTION=True               # subpixel framing, one camera accent, sliding sheets and eased stack
ACTING=True                      # a dialog in DUO from 0 fills frame 0, the silent character listens (turns, leans, nods)
CROWD='stadium'                  # the BETUL / KEPROK audience: big, hops run through it as a wave
SUN=set()                        # sunset scenes (the last two, usually)
PIP=set()                        # recording / screenshot scenes: big phone, presenter becomes the circle
HOLD=[]; MUSIC_DIP=[]; CALM=[]; DUO=[]; POPOUT=[]; READ=[]; PUNCH=[]
GAZE=[]; LGAZE=[]                # (start, end, x, y) in seconds, -1..1 direction, positive right/down
CUES=mk_cues([(0.0,'gufron_open',0)])                # presenter poses (point / open / think / arms), SKILL "Pose bermakna"
LCUES=[]; REACT=[]; LREACT=[]     # (t,kind): shock laugh jump sparkle confused demn sad, or a mood (moods.py), which may hold for a
                                 # line: (t,'worried',3.0); worried proud sheepish cheeky relieved
VIDS={'vid':'REKAMAN.mp4'}       # input/REKAMAN.mp4 -> python ../../engine/vidmap.py input/REKAMAN.mp4 -> work/vid/

# ------------------------------------------------------------------ scenes: one function per cut (BND from work/targets.json)
# Indicators point at SOURCE px of the frame on the phone, never at numbers read off a picture:
#   text target   ui('vid@T','Label') -> box, tap_at('vid@T','Label') -> point (OCR, cached; stops if not on screen)
#   empty field   ui('vid@T','Label di atasnya', mode='below');  list row: mode='row'
#   icon          python ../../engine/locate.py grid vid@T  ->  locate.py check vid@T --tap x,y  (reads back what is there)
#   outside the phone (arrow, ring, box): mark(im,g,t0,t1,at,'arrow'|'ring'|'box') AFTER mphone(); loupe(...,src='phone')
#   keep the target on the visible part of the phone: view=view_on('vid@T',at)  (frames --marks prints MARK! if not)
def S0(g):
    im=bg4(g,'navy')
    htxt(im,'Peta Sambas: orang-orangan di peta buat apa?',540,HY,64,g,0.1)
    return im
def S1(g):
    ts=BND[1]; im=bg4(g,'navy'); T=2.0                # T = recording second shown when this scene starts
    htxt(im,'Ketuk tombolnya',540,HY,62,g,ts+0.15)
    tap=tap_at('vid@%.1f'%T,'Usulkan')
    mphone(im,g,ts,vclip(g,ts,T,view_on('vid@%.1f'%T,tap),1.0,hls=[(ts+0.5,ts+2.0,[ui('vid@%.1f'%T,'Usulkan')])],taps=[(T+1.0,tap)]))
    mark(im,g,ts+0.5,ts+2.0,tap,'arrow','right')
    return im
SC4=[S0,S1]                      # exactly one scene per segment: len(targets.json) + 1

TRANS={1:'zoom'}                 # one kind per cut, never the same kind twice in a row (SKILL "Transisi bervariasi")
MORPH={}                         # {cut: (rect round the object in A, in B)} for TRANS kind 'morph', e.g. {3:((190,505,760,1070),(225,540,735,1060))}
SFX=[]                           # what helpers cannot know: chime on key points, jokes, crowd, claps, CTA swell
CTA=dict()                       # see cta_card() in scene_kit.py and videos/12_layanan_publik for every key
COVER=dict(title=['Peta Sambas: orang-orangan di peta buat apa?'],chip='',bg='navy',screen=lambda: vscreen(2.0,(192,60,1.0)),pose='gufron_point')

kit(globals(), 'scene_main')
