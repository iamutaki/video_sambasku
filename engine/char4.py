import math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
import config as C
SP=C.WORK; AS=C.ASSETS
import layout as _L
K=_L.PRES_K                 # sprite scale on screen (layout.py: smaller so the face stays in the social safe zone)
CW,CH=1080,1020              # canvas for one pose
AX,AY=540,370               # where the eye-midpoint lands on the canvas: 370 px above it, so tall heads (Baim's
                            # peci, Napi's hair reach ~300 px above the eyes at K 2.4) are never cut flat
# eye centres (L,R) / mouth centre, measured on the sprite sheets; None = eye already closed (wink)
POSES={
 # Ibnul: new sheet since 2026-12-24 (smooth line art, no longer pixel art). open: hand behind the head, laughing with
 # both eyes closed (the old sheet's open palm is gone).
 'ibnul_point':dict(f='bust_point',L=(123,121),R=(182,113),M=(156,163),wink=None,mouth_open=True),
 'ibnul_arms': dict(f='bust_arms', L=(85,115), R=(146,105),M=(122,150),wink=None,mouth_open=False),
 'ibnul_open': dict(f='bust_open', L=None,     R=None,     M=(139,146),wink=[(119,101),(175,113)],mouth_open=True),
 'ibnul_think':dict(f='bust_think',L=(100,125),R=(159,109),M=(142,163),wink=None,mouth_open=False),
 # Gufron: sprites in ASSETS/gufron/ (+ hd/gufron/), from asset_library/sprites(_hd)/gufron/presenter.
 # Old man in black peci + black-green baju koko, holds a mic in point/open. arms/open: both eyes closed (smiling).
 'gufron_point':dict(f='gufron/bust_point',L=(100,104),R=(146,95),M=(132,152),wink=None,mouth_open=True),
 'gufron_arms': dict(f='gufron/bust_arms', L=None,     R=None,    M=(103,141),wink=[(75,101),(120,95)],mouth_open=False),
 'gufron_open': dict(f='gufron/bust_open', L=None,     R=None,    M=(127,137),wink=[(113,90),(152,95)],mouth_open=True),
 'gufron_think':dict(f='gufron/bust_think',L=(57,105), R=(108,101),M=(94,147),wink=None,mouth_open=False),
 # Baim: young man, black peci, olive shirt (asset_library/sprites(_hd)/baim). point = thumbs up; arms: right eye winks.
 'baim_point':dict(f='baim/bust_point',L=(126,125),R=(184,121),M=(155,165),wink=None,mouth_open=False),
 'baim_arms': dict(f='baim/bust_arms', L=(68,127), R=None,     M=(104,165),wink=(130,122),mouth_open=True),
 'baim_open': dict(f='baim/bust_open', L=(115,122),R=(172,124),M=(139,169),wink=None,mouth_open=True),
 'baim_think':dict(f='baim/bust_think',L=(51,128), R=(109,118),M=(90,167), wink=None,mouth_open=False),
 # Napi: young man, short black hair, beige hoodie, stubble (asset_library/sprites(_hd)/napi). Brown irises.
 'napi_point':dict(f='napi/bust_point',L=(113,131),R=(184,126),M=(150,178),wink=None,mouth_open=True),
 'napi_arms': dict(f='napi/bust_arms', L=(77,125), R=(146,123),M=(113,166),wink=None,mouth_open=False),
 'napi_open': dict(f='napi/bust_open', L=(105,124),R=(166,128),M=(128,170),wink=None,mouth_open=True),
 'napi_think':dict(f='napi/bust_think',L=(69,129), R=(136,116),M=(113,169),wink=None,mouth_open=False),
 # Santri: boy in black peci and teal baju Melayu with a brooch chain (asset_library/sprites(_hd)/santri).
 'santri_point':dict(f='santri/bust_point',L=(83,109),R=(139,105),M=(113,146),wink=None,mouth_open=True),
 'santri_arms': dict(f='santri/bust_arms', L=(51,108),R=(107,102),M=(82,143), wink=None,mouth_open=True),
 'santri_open': dict(f='santri/bust_open', L=(70,107),R=(122,113),M=(91,150), wink=None,mouth_open=True),
 'santri_think':dict(f='santri/bust_think',L=(44,112),R=(98,103), M=(80,148), wink=None,mouth_open=False),
 # Arman: pixel-art boy, sunglasses on his head, patterned polo, straw hat (on his back in arms, held in open, worn
 # in think) (asset_library/sprites(_hd)/arman). arms: right eye winks; open: left eye winks.
 'arman_point':dict(f='arman/bust_point',L=(108,108),R=(163,98),M=(142,142),wink=None,mouth_open=True),
 'arman_arms': dict(f='arman/bust_arms', L=(77,102), R=None,    M=(111,137),wink=(124,93),mouth_open=True),
 'arman_open': dict(f='arman/bust_open', L=None,     R=(167,95),M=(138,132),wink=(120,92),mouth_open=True),
 'arman_think':dict(f='arman/bust_think',L=(81,116), R=(137,108),M=(114,153),wink=None,mouth_open=False),
 # Enggar: boy in a black baju Melayu with a silver-belted songket (asset_library/sprites(_hd)/enggar), drawn like
 # Ibnul's sheet. open: left eye winks.
 'enggar_point':dict(f='enggar/bust_point',L=(107,108),R=(162,96),M=(145,142),wink=None,mouth_open=False),
 'enggar_arms': dict(f='enggar/bust_arms', L=(79,102), R=(132,96),M=(111,140),wink=None,mouth_open=False),
 'enggar_open': dict(f='enggar/bust_open', L=None,     R=(164,98),M=(134,135),wink=(117,92),mouth_open=True),
 'enggar_think':dict(f='enggar/bust_think',L=(59,110), R=(112,103),M=(93,150), wink=None,mouth_open=False),
 # Rino: boy with black square glasses, black tee with a chain necklace (asset_library/sprites(_hd)/rino), drawn like
 # Ibnul's sheet. open: left eye winks. Eyes measured inside the lenses (the frame is not part of the eye).
 'rino_point':dict(f='rino/bust_point',L=(110,112),R=(162,98), M=(143,141),wink=None,mouth_open=False),
 'rino_arms': dict(f='rino/bust_arms', L=(83,103), R=(134,96), M=(113,139),wink=None,mouth_open=False),
 'rino_open': dict(f='rino/bust_open', L=None,     R=(172,101),M=(145,137),wink=(127,95),mouth_open=True),
 'rino_think':dict(f='rino/bust_think',L=(59,109), R=(115,101),M=(97,146), wink=None,mouth_open=False),
}
# Face proportions (SKILL.md "Proporsi wajah", since 09), measured on the sprites (sprite px, before K):
# eye = (w,h) of the dark eye incl. lashes, mw = mouth width (old man: the gap under the moustache), e2m = eye line to
# mouth, face = face width at the eye line. Winking/closed-eye poses take the character's open-eye size.
# mh (optional) = height of a mouth the sprite already draws wide open: reactions erase that much of it.
MEAS={'ibnul_point':dict(eye=(36,22),mw=46,e2m=46,face=104,mh=20),'ibnul_arms':dict(eye=(35,17),mw=44,e2m=40,face=106),
      'ibnul_open':dict(eye=(34,20),mw=46,e2m=39,face=104,mh=28),'ibnul_think':dict(eye=(36,23),mw=32,e2m=46,face=108),
      'gufron_point':dict(eye=(24,14),mw=36,e2m=52,face=119),'gufron_arms':dict(eye=(24,12),mw=28,e2m=43,face=119),
      'gufron_open':dict(eye=(24,12),mw=36,e2m=44,face=119),'gufron_think':dict(eye=(25,17),mw=26,e2m=44,face=122),
      # Baim / Napi (2026-12-21): eye = bbox of everything that is not skin (iris, white, lashes); face = Ibnul's
      # face x the ratio of the face features (eye distance, eye to mouth): Baim 1.03, Napi 1.24
      'baim_point':dict(eye=(33,22),mw=40,e2m=40,face=95),'baim_arms':dict(eye=(33,22),mw=45,e2m=40,face=99,mh=23),
      'baim_open':dict(eye=(34,24),mw=39,e2m=45,face=98,mh=22),'baim_think':dict(eye=(32,22),mw=29,e2m=42,face=103),
      'napi_point':dict(eye=(38,24),mw=48,e2m=48,face=114,mh=23),'napi_arms':dict(eye=(36,22),mw=45,e2m=40,face=119),
      'napi_open':dict(eye=(32,24),mw=44,e2m=43,face=118,mh=26),'napi_think':dict(eye=(34,23),mw=34,e2m=47,face=124),
      # Santri / Arman: cut_sheet.py scales sheets to Ibnul's bust height, face features 0.99 / 0.98 of Ibnul's
      'santri_point':dict(eye=(29,21),mw=39,e2m=39,face=91,mh=15),'santri_arms':dict(eye=(28,22),mw=38,e2m=38,face=95,mh=14),
      'santri_open':dict(eye=(28,22),mw=38,e2m=39,face=94,mh=25),'santri_think':dict(eye=(27,22),mw=26,e2m=39,face=99),
      'arman_point':dict(eye=(29,22),mw=47,e2m=38,face=90,mh=22),'arman_arms':dict(eye=(29,22),mw=50,e2m=39,face=94,mh=27),
      'arman_open':dict(eye=(24,18),mw=41,e2m=39,face=93,mh=20),'arman_think':dict(eye=(31,20),mw=30,e2m=40,face=98),
      # Enggar (2026-12-22): same scale as Ibnul's sheet, face features 1.06 x Ibnul's (eye distance 1.01, eye to mouth 1.11)
      'enggar_point':dict(eye=(30,22),mw=38,e2m=40,face=97),'enggar_arms':dict(eye=(29,22),mw=37,e2m=41,face=101),
      'enggar_open':dict(eye=(29,22),mw=33,e2m=40,face=100,mh=18),'enggar_think':dict(eye=(30,21),mw=30,e2m=43,face=105),
      # Rino (2026-12-22): face features 1.03 x Ibnul's (eye distance 0.97, eye to mouth 1.08)
      'rino_point':dict(eye=(24,19),mw=42,e2m=37,face=95,mh=17),'rino_arms':dict(eye=(24,19),mw=38,e2m=40,face=99),
      'rino_open':dict(eye=(24,19),mw=35,e2m=39,face=98,mh=19),'rino_think':dict(eye=(24,19),mw=31,e2m=41,face=103)}
for _n,_m in MEAS.items(): POSES[_n].update(_m)
# the sheet's smile head, drawn frontal with both eyes open: closeup() puts a mood on it (moods.py). Not a pose of the
# presenter, so it stays out of POSES (face QA and the asset checks walk that table)
HEADS={'ibnul_head':dict(f='head_smile',L=(98,126),R=(164,124),M=(132,175),eye=(38,19),mw=50,e2m=50,face=118),
       'gufron_head':dict(f='gufron/head_smile',L=(95,126),R=(154,126),M=(125,192),eye=(27,15),mw=36,e2m=65,face=121),
       'baim_head':dict(f='baim/head_smile',L=(83,136),R=(152,136),M=(117,184),eye=(34,25),mw=44,e2m=48,face=125),
       'napi_head':dict(f='napi/head_smile',L=(76,136),R=(151,135),M=(114,183),eye=(37,26),mw=48,e2m=47,face=142),
       'santri_head':dict(f='santri/head_smile',L=(51,115),R=(110,115),M=(81,154),eye=(28,21),mw=38,e2m=39,face=113),
       'arman_head':dict(f='arman/head_smile',L=(101,133),R=(170,133),M=(136,188),eye=(31,22),mw=62,e2m=55,face=130,mh=20),
       'enggar_head':dict(f='enggar/head_smile',L=(98,136),R=(170,136),M=(134,190),eye=(36,23),mw=48,e2m=54,face=127),
       'rino_head':dict(f='rino/head_smile',L=(100,135),R=(170,135),M=(136,185),eye=(26,20),mw=50,e2m=50,face=127)}
for _n,_m in HEADS.items(): _m.update(wink=None,mouth_open=_n=='arman_head')
def pose_data(name): return POSES.get(name) or HEADS[name]
FACE_REF=92                                  # the reference size: the face of Ibnul's first sheet in 'ibnul_point'
# Characters (SKILL.md "Karakter"). A pose is '<character>_<pose>'. Roles (presenter / lawan bicara) are chosen per
# video in render_video.py (CUES / LCUES); any character can take either role.
#   scale: on-screen size so heads stay comparable (FACE_REF / face width, Gufron allowed 1.1x: feels senior)
#   erase_mouth: reactions paint over the sprite's own mouth (False when a moustache would be erased with it)
#   skin_cheek: take the skin colour from the cheek (forehead covered by hair or a hat, like Arman's)
#   skin_band: median of the light pixels in a band under the eyes (glasses frames sit on both single-point samples)
#   ink: line art whose lashes and brows run into the hair outline (Ibnul since 2026-12-24): erasing an eye stops at the
#        hair and the brow, reactions start from the face without brows and take only the features of the sheet's heads
#   glasses: eyes fill the lenses and touch the frame: a tighter eye mask, and the erased eye is filled from the skin
CHARS={'ibnul':dict(scale=0.88,erase_mouth=True,ink=True),   # sheet of 2026-12-24: bigger face in the same bust height
       'gufron':dict(scale=round(FACE_REF/119*1.1,3),erase_mouth=False),
       # sheets drawn on the same 1536 canvas as Ibnul's; scale set from a side-by-side lineup on the eye line
       'baim':dict(scale=0.95,erase_mouth=True),
       'napi':dict(scale=0.88,erase_mouth=True),
       'santri':dict(scale=0.92,erase_mouth=True),    # a boy: a little smaller than the men (Tuan, after 10)
       'arman':dict(scale=1.0,erase_mouth=True,skin_cheek=True),
       'enggar':dict(scale=0.95,erase_mouth=True),
       'rino':dict(scale=0.95,erase_mouth=True,skin_band=True,glasses=True)}
CHAR_S={c:v['scale'] for c,v in CHARS.items()}
def char_of(name): return name.split('_',1)[0]
def pose_kind(name): return name.split('_',1)[1]
def stamp_n(name):
    """screen px per stamp pixel: eyes (EYE_* 8 wide) ~ the measured eye width; mouth (10 wide, 6 tall) <= mw and
    <= 0.45 x eye-to-mouth; effects follow the face width"""
    P=pose_data(name); ne=max(3,round(P['eye'][0]*K/8))
    nm=max(3,min(int(P['mw']*K/12),round(0.45*P['e2m']*K/6))); nf=max(3,round(5*P['face']/FACE_REF))
    return ne,nm,nf
JOINTS={
 'ibnul_point':[dict(c=(38,320),t=(23,155),R0=26,R1=7,k='a1',fade=True,band=46,gain=0.8)],     # band: own layer over the hair
 'ibnul_arms': [],
 'ibnul_open': [],                            # the hand sits behind the head: it moves with the head, never on its own
 'ibnul_think':[dict(c=(78,322),t=(136,196),R0=26,R1=7,k='a1',fade=True,band=46,gain=0.5)],
 'gufron_point':[dict(c=(48,296),t=(22,165),R0=21,R1=7,k='a1',fade=True)],
 'gufron_arms': [],
 'gufron_open': [dict(c=(205,268),t=(262,190),R0=21,R1=8,k='a1',fade=True)],
 'gufron_think':[dict(c=(62,292),t=(95,170),R0=17,R1=6,k='a1',fade=True)],
 'baim_point':[dict(c=(40,295),t=(32,165),R0=21,R1=7,k='a1',fade=True)],
 'baim_arms': [],
 'baim_open': [dict(c=(205,285),t=(290,200),R0=21,R1=8,k='a1',fade=True),dict(c=(240,245),t=(300,195),R0=24,R1=8,k='a2',fade=True)],
 'baim_think':[dict(c=(78,295),t=(100,192),R0=17,R1=6,k='a1',fade=True)],
 'napi_point':[dict(c=(38,300),t=(26,170),R0=21,R1=7,k='a1',fade=True)],
 'napi_arms': [],
 'napi_open': [dict(c=(205,285),t=(285,225),R0=21,R1=8,k='a1',fade=True),dict(c=(240,260),t=(295,215),R0=24,R1=8,k='a2',fade=True)],
 'napi_think':[dict(c=(100,295),t=(110,195),R0=17,R1=6,k='a1',fade=True)],
 'santri_point':[dict(c=(25,280),t=(20,158),R0=21,R1=7,k='a1',fade=True)],
 'santri_arms': [],
 'santri_open': [dict(c=(150,280),t=(200,205),R0=21,R1=8,k='a1',fade=True),dict(c=(175,245),t=(205,210),R0=24,R1=8,k='a2',fade=True)],
 'santri_think':[dict(c=(45,280),t=(85,172),R0=17,R1=6,k='a1',fade=True)],
 'arman_point':[dict(c=(40,295),t=(20,165),R0=21,R1=7,k='a1',fade=True)],
 'arman_arms': [],
 'arman_open': [dict(c=(210,270),t=(285,195),R0=21,R1=8,k='a1',fade=True),dict(c=(240,230),t=(292,190),R0=24,R1=8,k='a2',fade=True)],
 'arman_think':[dict(c=(55,290),t=(110,180),R0=17,R1=6,k='a1',fade=True)],
 'enggar_point':[dict(c=(35,300),t=(22,170),R0=21,R1=7,k='a1',fade=True)],
 'enggar_arms': [],
 'enggar_open': [dict(c=(205,285),t=(262,200),R0=21,R1=8,k='a1',fade=True),dict(c=(232,250),t=(272,195),R0=24,R1=8,k='a2',fade=True)],
 'enggar_think':[dict(c=(60,300),t=(88,180),R0=17,R1=6,k='a1',fade=True)],
 'rino_point':[dict(c=(35,300),t=(20,170),R0=21,R1=7,k='a1',fade=True)],
 'rino_arms': [],
 'rino_open': [dict(c=(210,285),t=(270,200),R0=21,R1=8,k='a1',fade=True),dict(c=(240,250),t=(282,195),R0=24,R1=8,k='a2',fade=True)],
 'rino_think':[dict(c=(60,300),t=(95,180),R0=17,R1=6,k='a1',fade=True)],
}
PAD=90
# Pixel mode: the refined sprites in ASSETS/px (sprite_refine.py), drawn at an integer N screen px per art pixel with
# nearest-neighbour everywhere (no blurred pixels); blink and mouth are drawn on the art-pixel grid.
import os as _os, json as _json
PIXEL=_os.environ.get('SAMBASKU_PIXEL','0')=='1' and _os.path.exists(AS+'px/grid.json')
if PIXEL:
    GRID=_json.load(open(AS+'px/grid.json')); NPX=max(1,round(K*GRID['cell']))   # screen px per art pixel (5 at K 2.4, cell 2.15)
else: NPX=max(1,round(K*2.15))               # reaction stamps keep the art-pixel size of the character sheet
# HD mode (default): the 4x upscaled sprites in ASSETS/hd, copied from content_video/asset_library/sprites_hd (Upscayl
# digital-art-4x after bleed.py), are DOWN-scaled to screen size, so edges stay sharp; landmarks are still measured on
# the original sprite (same aspect ratio). SAMBASKU_HD=0 turns it off.
HD=(not PIXEL) and _os.environ.get('SAMBASKU_HD','1')!='0' and _os.path.isdir(AS+'hd')
if not PIXEL and not HD and _os.environ.get('SAMBASKU_HD','1')!='0':
    import sys as _sys; print('char4: assets/hd/ tidak ada, presenter memakai sprite biasa (buram). Salin '
                              'content_video/asset_library/sprites_hd/ibnul/{bust,head,chibi}/*.png ke assets/hd/ (dan gufron/bust ke assets/hd/gufron/)',file=_sys.stderr)
RS=Image.NEAREST if PIXEL else Image.BILINEAR
RI=cv2.INTER_NEAREST if PIXEL else cv2.INTER_LINEAR
for p in (*POSES.values(),*HEADS.values()):
    if p['wink'] and not isinstance(p['wink'],list): p['wink']=[p['wink']]
    wl=p['wink'] or []
    pts=[p['L'] or wl[0],p['R'] or wl[-1]]
    p['A']=((pts[0][0]+pts[1][0])/2,(pts[0][1]+pts[1][1])/2)
_img={}
def _skin(s,x,y):
    a=np.asarray(s)[int(y)-2:int(y)+3,int(x)-2:int(x)+3,:3].reshape(-1,3)
    return tuple(int(v) for v in np.median(a,0))
def _clean(s):
    # drop small stray fragments (left-over crop residue); keep the largest connected body
    from scipy import ndimage
    a=np.asarray(s)[...,3]>20; lab,n=ndimage.label(a)
    if n<=1: return s
    sizes=ndimage.sum(a,lab,range(1,n+1)); keep=1+int(np.argmax(sizes))
    m=(lab==keep); m=ndimage.binary_dilation(m,iterations=2)
    arr=np.asarray(s).copy(); arr[...,3]=np.where(m,arr[...,3],0); return Image.fromarray(arr,'RGBA')
def smooth_hd(sprite, character):
    """Round isolated stair steps on Arman's blockier HD sheet before downsampling (Ibnul's too, until his smooth
    sheet of 2026-12-24). Keep landmarks, fine outlines and the original pixel-mode sheets untouched."""
    if character!='arman': return sprite
    rgba=np.asarray(sprite.convert('RGBa'))
    rounded=cv2.medianBlur(rgba,5)
    return Image.fromarray(cv2.addWeighted(rgba,0.35,rounded,0.65,0),'RGBa').convert('RGBA')

def _find_eye(s,pt,eye=(26,18)):
    """lid box: the measured eye size + 2 px a side, centred on the centroid of the dark iris pixels near pt"""
    if pt is None: return None
    a=np.asarray(s).astype(int); x0,y0=int(pt[0]),int(pt[1]); hw=eye[0]/2+2; hh=eye[1]/2+2
    win=a[y0-7:y0+8,x0-11:x0+12]
    dark=(win[...,:3].sum(2)<190)&(win[...,3]>200)
    if dark.sum()<8: return (x0-hw,x0+hw,y0-hh,y0+hh)
    ys,xs=np.where(dark); cx=xs.mean()+x0-11; cy=ys.mean()+y0-7
    return (cx-hw,cx+hw,cy-hh,cy+hh)
def _blob(s,pt,rx,ry,skin,thr=58,union=False):
    """bbox (x0,y0,x1,y1, sprite px) of the non-skin blob nearest pt inside a (2rx x 2ry) window: the eye (iris, white,
    lashes), the wink line or the mouth exactly as drawn, so erasing it leaves no white or dark rim"""
    from scipy import ndimage
    a=np.asarray(s).astype(int); H_,W_=a.shape[:2]; x0=max(0,int(pt[0]-rx)); x1=min(W_,int(pt[0]+rx)+1)
    y0=max(0,int(pt[1]-ry)); y1=min(H_,int(pt[1]+ry)+1)
    w=a[y0:y1,x0:x1]; m=(np.abs(w[...,:3]-np.array(skin)).sum(2)>thr)&(w[...,3]>200)
    lab,n=ndimage.label(m,structure=np.ones((3,3)))
    if not n: return None
    if union:                                        # mouth: the biggest piece + pieces on the same line (a broken
        keep=np.zeros_like(m); hh_,ww_=m.shape        # pixel smile); not the nose above it, not the chin outline that
        objs=[(i,sl) for i,sl in enumerate(ndimage.find_objects(lab))      # runs out of the window
              if sl[0].start>0 and sl[1].start>0 and sl[0].stop<hh_ and sl[1].stop<ww_]
        if not objs: return None
        sz=[(lab[sl]==i+1).sum() for i,sl in objs]; bi,bs=objs[int(np.argmax(sz))]
        for i,sl in objs:
            if (lab[sl]==i+1).sum()>=3 and sl[0].start<bs[0].stop and sl[0].stop>bs[0].start: keep|=(lab==i+1)
        if keep.sum()<4: return None
        ys,xs=np.nonzero(keep); bb=(xs.min()+x0,ys.min()+y0,xs.max()+1+x0,ys.max()+1+y0)
        _blob.mask=keep[ys.min():ys.max()+1,xs.min():xs.max()+1]; return bb
    best=None
    for i,sl in enumerate(ndimage.find_objects(lab)):
        ys,xs=np.nonzero(lab[sl]==i+1)
        if len(ys)<4: continue
        d_=np.min((xs+sl[1].start+x0-pt[0])**2+(ys+sl[0].start+y0-pt[1])**2)
        if best is None or d_<best[0]: best=(d_,i+1)
    if not best: return None
    yy,xx=np.mgrid[y0:y1,x0:x1]                      # eye: clip to an eye-sized ellipse (a brow or hair strand
    mm=(lab==best[1])&(((xx-pt[0])/rx)**2+((yy-pt[1])/ry)**2<=1.0)   # touching it stays)
    if mm.sum()<4: return None
    l2,n2=ndimage.label(mm,structure=np.ones((3,3)))   # the ellipse can cut it into pieces: keep the one at the eye
    if n2>1:
        cy_,cx_=int(round(pt[1]-y0)),int(round(pt[0]-x0)); d2=[]
        for j in range(1,n2+1):
            ys,xs=np.nonzero(l2==j); d2.append(np.min((xs-cx_)**2+(ys-cy_)**2))
        mm=l2==1+int(np.argmin(d2))
    ys,xs=np.nonzero(mm)
    _blob.mask=mm[ys.min():ys.max()+1,xs.min():xs.max()+1]; return (xs.min()+x0,ys.min()+y0,xs.max()+1+x0,ys.max()+1+y0)
def _hd_mask(det,mask):
    """feature mask in screen px: (x0,y0,bool array), from the blob mask in sprite px"""
    if det is None: return None
    m=cv2.resize(mask.astype(np.uint8)*255,(max(1,int(round(mask.shape[1]*K))),max(1,int(round(mask.shape[0]*K)))),interpolation=cv2.INTER_NEAREST)
    return (det[0]*K,det[1]*K,m>127)
def _fit(det,c,w,h,k=1.6):
    """keep a detected box only when it is near the expected size (a merged brow or collar would blow it up)"""
    if det is None: return None
    x0,y0,x1,y1=det
    if x1-x0>w*k or y1-y0>h*k or abs((x0+x1)/2-c[0])>w*0.75 or abs((y0+y1)/2-c[1])>h*0.9: return None
    return det
def base(name,flip):
    k=(name,flip)
    if k in _img: return _img[k]
    P=pose_data(name); f_=AS+P['f']+'.png'
    if _os.path.exists(f_): s=Image.open(f_).convert('RGBA')
    else: s=Image.open(AS+'hd/'+P['f']+'.png').convert('RGBA'); s=s.resize((s.width//4,s.height//4),Image.LANCZOS)   # heads: HD only
    w,h=s.size
    s=_clean(s)
    if CHARS[char_of(name)].get('skin_band'):         # glasses: the median of the light pixels in a band under the lenses
        ax,ay=P['A']; a_=np.asarray(s)[int(ay+0.45*P['e2m']):int(ay+0.8*P['e2m']),int(ax-20):int(ax+20)]
        px=a_[a_[...,3]>200][:,:3]; px=px[px.astype(int).sum(1)>420]
        skin=tuple(int(v) for v in np.median(px,0))
    elif CHARS[char_of(name)].get('skin_cheek'):      # forehead hidden by hair / a hat: sample the cheek under the eyes
        skin=_skin(s,P['A'][0],P['A'][1]+0.45*P['e2m'])
    else: skin=_skin(s,P['A'][0],P['A'][1]-34)
    def fx(pt): return None if pt is None else ((w-pt[0]) if flip else pt[0],pt[1])
    A=fx(P['A']); L=fx(P['L']); R=fx(P['R']); M=fx(P['M'])
    if flip: s=s.transpose(Image.FLIP_LEFT_RIGHT)
    gl=CHARS[char_of(name)].get('glasses'); ex,ey=(0.6,0.5) if gl else (0.75,0.62)   # glasses: keep the frame out
    eyes=[]
    for e in (L,R):
        bb=_find_eye(s,e,P['eye'])
        if bb is None: eyes.append(None); continue
        x0,x1,y0,y1=bb
        sk=_skin(s,(x0+x1)/2,y1+9)           # local cheek colour just under the eye
        if gl or sum(abs(sk[i]-skin[i]) for i in range(3))>60: sk=skin   # glasses: that point is the frame
        cx_,cy_=(x0+x1)/2,(y0+y1)/2
        det=_fit(_blob(s,(cx_,cy_),P['eye'][0]*ex,P['eye'][1]*ey,sk),(cx_,cy_),P['eye'][0],P['eye'][1],2.0)
        er=det or (x0,y0,x1,y1)
        eyes.append(dict(box=(x0*K,y0*K,x1*K,y1*K),skin=sk,erase=tuple(v*K for v in er),mask=_hd_mask(det,_blob.mask) if det else None,
                         fill=sk if gl else None))
    winks=[]                                      # the winking eye: reactions (shock, joy) redraw both eyes
    for wpt in (P['wink'] or []):
        wx,wy=fx(wpt); sk=_skin(s,wx,wy+18)
        if gl or sum(abs(sk[i]-skin[i]) for i in range(3))>60: sk=skin
        hw=P['eye'][0]/2+2; hh=P['eye'][1]/2+2
        det=_fit(_blob(s,(wx,wy),P['eye'][0]*ex,P['eye'][1]*ey,sk),(wx,wy),P['eye'][0],P['eye'][1],2.0)
        if det: wx,wy=(det[0]+det[2])/2,(det[1]+det[3])/2     # centre the redrawn eye on the drawn wink
        er=det or (wx-hw,wy-hh,wx+hw,wy+hh)
        winks.append(dict(box=((wx-hw)*K,(wy-hh)*K,(wx+hw)*K,(wy+hh)*K),skin=sk,erase=tuple(v*K for v in er),mask=_hd_mask(det,_blob.mask) if det else None,
                          fill=sk if gl else None))
    mbox=mmask=None                               # the sprite's own mouth as drawn (sprite px)
    if M is not None:
        mh_=max(P.get('mh',0),0.3*P['e2m'])
        mbox=_fit(_blob(s,M,P['mw']*0.8,mh_*0.9,skin,90,True),M,P["mw"],mh_*1.25,1.8); mmask=_hd_mask(mbox,_blob.mask) if mbox else None
    S=s.resize((int(w*K),int(h*K)),Image.LANCZOS); KS=K; nat=None
    if HD and _os.path.exists(AS+'hd/'+P['f']+'.png'):
        hd=smooth_hd(_clean(Image.open(AS+'hd/'+P['f']+'.png').convert('RGBA')),char_of(name))
        if flip: hd=hd.transpose(Image.FLIP_LEFT_RIGHT)
        S=hd.resize((int(w*K),int(h*K)),Image.LANCZOS)
    sc=lambda pt: None if pt is None else (pt[0]*K,pt[1]*K)
    if PIXEL:                                     # same landmarks, mapped from source px onto the art-pixel grid
        g=GRID['sprites'][P['f']]; cell=g['cell']; nat=Image.open(AS+'px/'+P['f']+'.png').convert('RGBA'); Wn=nat.width
        if flip: nat=nat.transpose(Image.FLIP_LEFT_RIGHT)
        KS=NPX/cell
        def sc(pt):
            if pt is None: return None
            u=((w-pt[0]) if flip else pt[0])-g['x0']; u=u/cell; u=(Wn-u) if flip else u
            return (u*NPX,(pt[1]-g['y0'])/cell*NPX)
        S=nat.resize((nat.width*NPX,nat.height*NPX),Image.NEAREST)
        for e in eyes+winks:
            if e is None: continue
            x0_,y0_,x1_,y1_=[v/K for v in e['box']]; a_=sc((x0_,y0_)); b_=sc((x1_,y1_))
            e['box']=(min(a_[0],b_[0]),a_[1],max(a_[0],b_[0]),b_[1])
            cx_,cy_=(e['box'][0]+e['box'][2])/2,e['box'][3]+9*KS
            e['skin']=S.getpixel((int(cx_),int(min(S.height-1,cy_))))[:3] if S.getpixel((int(cx_),int(min(S.height-1,cy_))))[3] else e['skin']
    js=[]
    for j in JOINTS.get(name,()):
        cx_,cy_=j['c']; tx_,ty_=j['t']
        if flip: cx_=w-cx_; tx_=w-tx_
        if PIXEL:
            c_=sc(((w-cx_) if flip else cx_,cy_)); t_=sc(((w-tx_) if flip else tx_,ty_))
            js.append(dict(c=(c_[0]+PAD,c_[1]+PAD),t=(t_[0]+PAD,t_[1]+PAD),R0=j['R0']*KS,R1=j['R1']*KS,k=j['k'],fade=j.get('fade',False)))
        else: js.append(dict(c=(cx_*K+PAD,cy_*K+PAD),t=(tx_*K+PAD,ty_*K+PAD),R0=j['R0']*K,R1=j['R1']*K,k=j['k'],fade=j.get('fade',False),gain=j.get('gain'),band=j.get('band',0)*K))
    if PIXEL: skin=S.getpixel((int(sc(A)[0]),int(sc(A)[1]-34*KS)))[:3]
    out=dict(mbox=(tuple(v*K for v in mbox) if mbox and not PIXEL else None),mmask=mmask,eye_px=(P['eye'][0]*K,P['eye'][1]*K),e2m=P['e2m']*K,face=P['face']*K,mw=P['mw']*K,hmax=0.35*P['e2m']*K,mh=P.get('mh',0)*K,n=stamp_n(name),img=S,A=sc(A),eyes=eyes,winks=winks,M=sc(M),skin=skin,open=P['mouth_open'],joints=js,flip=flip,name=name,nat=nat,KS=KS,cell=(GRID['sprites'][P['f']]['cell'] if PIXEL else 1))
    if CHARS[char_of(name)].get('ink') and not PIXEL: _ink_masks(out)
    _img[k]=out; return out
def _ink_masks(B):
    """cut the eye masks back to the face: a lash that runs into the hair outline or a brow right above the eye must not
    be erased with it (the face area is already 2 px smaller than the face, the brow gets 4: _inpaint grows the mask)"""
    W_,H_=B['img'].size; ok=(moods._face_area(B)>0.5).astype(np.uint8)
    for side in (0,1):
        x,y,_p,m=moods._brow_cut(B,side); br=np.zeros((H_,W_),np.uint8)
        x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+m.shape[1]),min(H_,y+m.shape[0])
        br[y0:y1,x0:x1]=m[y0-y:y1-y,x0-x:x1-x]; ok[cv2.dilate(br,np.ones((9,9),np.uint8))>0]=0
    for e in B['eyes']+B['winks']:
        if e is None or e.get('mask') is None: continue
        x,y,m=e['mask']; x,y=int(round(x)),int(round(y)); m=m&(ok[y:y+m.shape[0],x:x+m.shape[1]]>0)
        ys,xs=np.nonzero(m)
        if len(ys)<20: continue
        e['mask']=(x+xs.min(),y+ys.min(),m[ys.min():ys.max()+1,xs.min():xs.max()+1])
        e['erase']=(x+xs.min(),y+ys.min(),x+xs.max()+1,y+ys.max()+1)
# mouth shapes drawn pixel by pixel (X outline/inside dark, R tongue/lip), one per viseme level, centred on the mouth
MOUTH_PX={
 'small': ["XXXXX",
           "XRRRX",
           ".XXX."],
 'mid':   [".XXXXX.",
           "XXXXXXX",
           "XRRRRRX",
           ".XXXXX."],
 'wide':  [".XXXXXX.",
           "XXXXXXXX",
           "XXXXXXXX",
           "XRRRRRRX",
           ".XRRRRX.",
           "..XXXX.."],
}
def _stamp(d,pat,cx,top,cols):
    w=len(pat[0]); x0=int(round(cx-w/2))
    for r,row in enumerate(pat):
        for c_,ch in enumerate(row):
            if ch in cols: d.point((x0+c_,top+r),fill=cols[ch])
# ---- reactions to the Sambas exclamations ------------------------------------------------------------------------
# render_video sets REACT=[(t,kind),...] at the bigchip times. sparkle = MAKOLI (starry eyes + twinkles + small hop),
# shock = INAMA SYUDUDU (O_O eyes, O mouth, "!" + sweat drop, jolt + shake), jump = KEPROK ATUH (^^ eyes, laugh,
# confetti, jump in whole art pixels). The face part is drawn on the art-pixel grid (pixel mode), the body moves as
# whole-sprite offsets, and render_video adds a camera punch-in (punch()).
REACT=[]
# laugh = joke punchline (^^ eyes, laugh, two small hops), confused = 'bengong' / puzzled beat ("?" marks pop
# around the head, slow head wobble). Both are for joke beats, not for Sambas exclamations.
REACTION_MARKS=True  # Decorative symbols only. Facial expressions and movement are independent.
REACT_DUR={'sparkle':1.6,'shock':1.4,'jump':1.3,'laugh':1.1,'confused':1.4,'demn':1.6,'sad':1.8}
PUNCH_AMP={'sparkle':0.05,'shock':0.09,'jump':0.07,'laugh':0.04,'confused':0.03,'demn':0.07,'sad':0.0}
# quiet acting (moods.py): worried, proud, sheepish, cheeky, relieved. They may carry a length, (t,kind,seconds), the
# lips keep talking under them and the camera stays put
import sys as _sys0; _sys0.modules.setdefault('char4',_sys0.modules[__name__])      # moods.py imports this very module
import moods
REACT_DUR.update(moods.MOODS); PUNCH_AMP.update({k:0.0 for k in moods.MOODS})
FX_COL={'W':(255,255,255,255),'Y':(255,214,92,255),'P':(255,140,170,255),'C':(120,220,255,255),'B':(150,205,255,255),'V':(232,58,58,255)}
STAR3=[".W.","WWW",".W."]
STAR5=["..W..","..W..","WWWWW","..W..","..W.."]
STAR7=["...W...","...W...","..WWW..","WWWWWWW","..WWW..","...W...","...W..."]
EYE_SHOCK=["..XXXX..",".XWWWWX.","XWWXXWWX","XWWXXWWX",".XWWWWX.","..XXXX.."]
EYE_JOY=["..XXXX..",".XXXXXX.","XX....XX","X......X"]
MOUTH_LAUGH=[".XXXXXXXX.","XWWWWWWWWX","XXXXXXXXXX","XXRRRRRRXX",".XXRRRRXX.","..XXXXXX.."]
MOUTH_O=[".XXX.","XXRXX","XRRRX","XXRXX",".XXX."]
BANG=["XXXX","XYYX","XYYX","XYYX","XYYX","XXXX","XYYX","XXXX"]
DROP=["..X..",".XBX.","XBBBX","XBWBX",".XXX."]
# demn = "DEMNNNN BRO!!!!": kesal atau terheran-heran (angry slanted brows over squinting eyes, shouting mouth,
# anger vein on the head, jolt back + shake). EYE_DEMN is the left eye; the right eye is its mirror.
EYE_DEMN=["XXX.....",".XXXX...","...XXXXX","........",".XXXXXX.","XWWXXWWX",".XXXXXX."]
MOUTH_SHOUT=[".XXXXXXXXXX.","XWWWWWWWWWWX","XXXXXXXXXXXX","XRRRRRRRRRRX","XRRRRRRRRRRX",".XRRRRRRRRX.","..XXXXXXXX.."]
VEIN=[".VV...VV.","VVV...VVV","VV.....VV",".........",".........",".........","VV.....VV","VVV...VVV",".VV...VV."]
QMARK=[".XXXX.","XYYYYX","XYXXYX","XXXYYX","..XYYX","..XYX.","..XXX.","..XYX.","..XXX."]
def react_at(g,lst=None):
    """(kind, seconds since it started) of the reaction running at g, else None. lst = another character's list"""
    cur=None
    for t,k,*dur in (REACT if lst is None else lst):
        if k in moods.MOODS:
            u=moods.at(t,k,dur[0] if dur else 0,g)
            if u is not None: cur=(k,u)
        elif 0<=g-t<=REACT_DUR[k]: cur=(k,g-t)
    return cur
def react_motion(kind,u):
    """whole-presenter offset in screen px (dx, dy; negative dy = up)"""
    if kind in moods.MOODS: return moods.motion(kind,u)
    if kind=='jump':
        # max lift 80 px: the bust's cut edge sits ~88 px below the frame and must stay hidden
        if u<0.12: return 0.0,15*_sm(u/0.12)                                     # anticipation: crouch
        if u<0.6: p=(u-0.12)/0.48; return 0.0,15*(1-_sm(p/0.12))-80*4*p*(1-p)    # in the air
        if u<0.78: return 0.0,12*math.sin(math.pi*(u-0.6)/0.18)                 # landing dip
        if u<1.05: r_=(u-0.78)/0.27; return 0.0,-25*4*r_*(1-r_)                  # small bounce
        return 0.0,0.0
    if kind=='shock':
        dy=-26*math.sin(math.pi*u/0.2) if u<0.2 else 0.0
        return 9*math.sin(2*math.pi*16*u)*math.exp(-6*u),dy
    if kind=='sparkle' and u<0.4: return 0.0,-32*math.sin(math.pi*u/0.4)
    if kind=='laugh':
        if u<0.7: v=(u%0.35)/0.35; return 0.0,-18*4*v*(1-v)                    # two small hops
        return 0.0,0.0
    if kind=='confused': return 7*math.sin(2*math.pi*1.6*u)*math.exp(-1.2*u),0.0   # slow wobble
    if kind=='sad': return 0.0,10*_sm(u/0.5)*(1-_sm((u-1.3)/0.5))                # shoulders sink, then back
    if kind=='demn':                                                             # jolt back, then angry shake
        dy=-20*math.sin(math.pi*u/0.22) if u<0.22 else 0.0
        return 11*math.sin(2*math.pi*13*u)*math.exp(-3.5*u),dy
    return 0.0,0.0
def punch_amount(g,quiet=()):
    """Skip the whole camera accent if it would interrupt a reading or calm window."""
    rx=react_at(g)
    if not rx: return 0.0
    k,u=rx
    start=g-u
    if any(start<b-1e-6 and start+0.95>a+1e-6 for a,b in quiet): return 0.0
    e=1-(1-u/0.1)**3 if u<0.1 else (1.0 if u<0.35 else 1-float(_sm((u-0.35)/0.6)))
    return PUNCH_AMP[k]*e
def punch(im,g,center=(540,1060)):
    """camera punch-in on a reaction: the scene zooms in fast (0.1 s), holds, eases back (0.6 s). Call it before the
    presenter is drawn: resampling would blur the pixel art"""
    s=1+punch_amount(g)
    if s<1.001: return im
    w,h=im.size; z=im.resize((round(w*s),round(h*s)),Image.LANCZOS)
    x0,y0=round(center[0]*(s-1)),round(center[1]*(s-1)); return z.crop((x0,y0,x0+w,y0+h))
def _stamp_a(a,pat,cx,cy,cols):
    """stamp a pattern centred on (cx,cy) into an RGBA uint8 array (art-pixel grid)"""
    h=len(pat); w=len(pat[0]); x0=int(round(cx-w/2)); y0=int(round(cy-h/2))
    for r_,row in enumerate(pat):
        for c_,ch in enumerate(row):
            y,x=y0+r_,x0+c_
            if ch in cols and 0<=y<a.shape[0] and 0<=x<a.shape[1]: a[y,x]=cols[ch]
def _face_react(d,B,kind,u,blink,cols,part=None,n=None):
    """reaction face on the art grid (after blink + lip-flap, so it wins over both). part 'eyes' / 'mouth' draws one
    half on its own grid n (per-character stamp sizes, stamp_n); None = both on NPX (pixel mode)"""
    n=n or NPX; held=u<REACT_DUR[kind]-0.15
    def boxes(lst):
        for e in lst:
            if e is not None: yield e,[int(round(v/n)) for v in e['box']]
    if kind=='sparkle':
        if blink<0.3 and part!='mouth':
            for e,(x0,y0,x1,y1) in boxes(B['eyes']):
                _stamp(d,STAR5 if int(u*8)%2==0 else STAR3,x0+(x1-x0)*0.38,int(y0+(y1-y0)*0.38)-2,{'W':FX_COL['W']})
        return
    if not held or kind=='confused' or kind in moods.MOODS: return
    for e,(x0,y0,x1,y1) in (boxes(B['eyes']+B['winks']) if part!='mouth' else ()):
        if part is None: d.rectangle((x0-1,y0,x1+1,y1+1),fill=e['skin']+(255,))   # split mode: erased smoothly by the caller
        if kind=='demn':                       # left/right by side of the face (works for flipped poses too)
            left=(x0+x1)/2<B['A'][0]/n
            pat=EYE_DEMN if left else [r[::-1] for r in EYE_DEMN]
            _stamp(d,pat,(x0+x1)/2,int(round((y0+y1)/2-len(pat)/2))-1,{'X':cols['X'],'W':FX_COL['W']}); continue
        pat=EYE_SHOCK if kind=='shock' else EYE_JOY
        _stamp(d,pat,(x0+x1)/2,int(round((y0+y1)/2-len(pat)/2)),{'X':cols['X'],'W':FX_COL['W']})
    if part=='eyes': return
    mx,my=B['M'][0]/n,B['M'][1]/n; e_=NPX/n
    d.rectangle((int(mx-5*e_),int(my-2*e_),int(mx+5*e_),int(my+3*e_)),fill=B['skin']+(255,))
    _stamp(d,{'shock':MOUTH_O,'demn':MOUTH_SHOUT}.get(kind,MOUTH_LAUGH),mx,int(round(my))-2,dict(cols,W=FX_COL['W']))
def _fx(a,ax,ay,kind,u):
    """reaction effects around the head, on the padded art grid (ax,ay = eye midpoint in art px)"""
    dark=tuple(GRID['outline'])+(255,) if PIXEL else (24,19,18,255); cols=dict(FX_COL,X=dark)
    if kind=='sparkle':
        for k,(ox,oy) in enumerate(((-36,-26),(34,-32),(-42,8),(40,4))):
            v=u-k*0.12
            if 0<=v<0.9: _stamp_a(a,STAR7 if int(v*8)%2==0 else STAR5,ax+ox,ay+oy-int(v*10),{'W':cols['Y'] if k%2 else cols['W']})
    elif kind=='shock' and 0.05<u<REACT_DUR[kind]-0.15:
        _stamp_a(a,BANG,ax+28,ay-30-(3 if u<0.15 else 0),cols)            # inside the PIP circle crop too
        _stamp_a(a,DROP,ax-27,ay-10+int(u/0.15),cols)
    elif kind=='demn' and 0.05<u<REACT_DUR[kind]-0.15:
        pulse=1 if int(u*6)%2 else 0                                      # anger vein throbs
        _stamp_a(a,VEIN,ax+31+pulse,ay-31-pulse,{'V':cols['V']})
        if u<0.6: _stamp_a(a,DROP,ax-30,ay-12+int(u*8),cols)
    elif kind=='confused' and u<REACT_DUR[kind]-0.1:
        for k,(ox,oy) in enumerate(((30,-34),(-34,-28),(40,-6))):
            v=u-k*0.18
            if v>=0: _stamp_a(a,QMARK,ax+ox,ay+oy-int(min(v,0.6)*10),cols)
    elif kind=='jump' and u<1.0:
        r_=20+40*min(1.0,u/0.6); seq='YWPC'
        for k in range(8):
            ang=math.radians(k*45+22.5); c=cols[seq[k%4]]
            _stamp_a(a,STAR5 if (k+int(u*8))%2 else STAR3,ax+math.cos(ang)*r_,ay-8-math.sin(ang)*r_*0.8,{'W':c})
def _face_native(B,blink,mouth,react=None):
    """blink + mouth on the art-pixel grid (native resolution, no anti-aliasing)"""
    im=B['nat'].copy(); d=ImageDraw.Draw(im); n=NPX; dark=tuple(GRID['outline'])+(255,); cols={'X':dark,'R':(196,98,92,255)}
    if blink>0.05:
        for e in B['eyes']:
            if e is None: continue
            x0,y0,x1,y1=[int(round(v/n)) for v in e['box']]
            if blink>=0.6:                                   # closed: skin over the eye, lash line one pixel under centre
                d.rectangle((x0-1,y0,x1+1,y1+1),fill=e['skin']+(255,)); ly=(y0+y1)//2+1; d.line((x0+1,ly,x1-1,ly),fill=dark)
            else:                                            # half: upper lid comes down
                yl=y0+max(1,int((y1-y0)*blink/0.6*0.6)); d.rectangle((x0-1,y0,x1+1,yl-1),fill=e['skin']+(255,)); d.line((x0,yl,x1,yl),fill=dark)
    mx,my=B['M'][0]/n,B['M'][1]/n
    if B['open']:                                            # sprite already shows an open mouth: only the louder shapes
        if mouth>0.28: _stamp(d,MOUTH_PX['wide' if mouth>0.6 else 'mid'],mx,int(round(my))-1,cols)
    elif mouth>0.12:
        _stamp(d,MOUTH_PX['small' if mouth<0.35 else ('mid' if mouth<0.7 else 'wide')],mx,int(round(my))-1,cols)
    if react: _face_react(d,B,react[0],react[1],blink,cols)
    return im
SS=4                                          # supersampling of the smooth (HD) face shapes
class _Vec:
    """anti-aliased drawing on a patch of the face: draw at SS x, then downsample onto the sprite. HD sprites are
    smooth digital art; pixel stamps on them look like a different, cruder drawing (Tuan, after 10)"""
    def __init__(s,im,box,pad=6):
        x0,y0,x1,y1=box; s.im=im; s.ox=int(x0-pad); s.oy=int(y0-pad)
        s.w=int(x1-x0+2*pad)+1; s.h=int(y1-y0+2*pad)+1
        s.L=Image.new('RGBA',(s.w*SS,s.h*SS),(0,0,0,0)); s.d=ImageDraw.Draw(s.L)
    def T(s,*xy):
        f=[c for v in xy for c in (v if isinstance(v,(tuple,list)) else (v,))]
        return [((v-(s.ox if i%2==0 else s.oy))*SS) for i,v in enumerate(f)]
    def ellipse(s,box,**k):
        if 'width' in k: k['width']=max(1,int(k['width']*SS))
        s.d.ellipse(s.T(*box),**k)
    def arc(s,box,a0,a1,fill,width): s.d.arc(s.T(*box),a0,a1,fill=fill,width=max(1,int(width*SS)))
    def chord(s,box,a0,a1,**k): s.d.chord(s.T(*box),a0,a1,**k)
    def line(s,pts,fill,width): s.d.line(s.T(*pts),fill=fill,width=max(1,int(width*SS)),joint='curve')
    def polygon(s,pts,**k): s.d.polygon(s.T(*pts),**k)
    def done(s):
        p=s.L.resize((s.w,s.h),Image.LANCZOS); s.im.alpha_composite(p,(s.ox,s.oy))
def _inpaint(im,fm,grow=None,ymax=None,fill=None):
    """remove a drawn feature by inpainting exactly its pixels (+ a small margin for the anti-aliased rim) from the
    skin around it: follows the face shading and never spills over the face outline (Tuan, after 10). fill = a known
    skin colour (glasses: the ring round the eye is mostly frame, so its median would paint the lens dark)"""
    x0,y0,m=fm; g=grow if grow is not None else max(2,int(round(K*1.3))); x0=int(round(x0)); y0=int(round(y0))
    H_,W_=m.shape; P_=g+6; X0=max(0,x0-P_); Y0=max(0,y0-P_); X1=min(im.width,x0+W_+P_); Y1=min(im.height,y0+H_+P_)
    mk=np.zeros((Y1-Y0,X1-X0),np.uint8); mk[y0-Y0:y0-Y0+H_,x0-X0:x0-X0+W_]=m.astype(np.uint8)*255
    mk=cv2.dilate(mk,np.ones((2*g+1,2*g+1),np.uint8))
    if ymax is not None: mk[max(0,int(ymax)-Y0):]=0
    a=np.asarray(im.crop((X0,Y0,X1,Y1))).copy(); rgb=a[...,:3].astype(np.int32)
    ring=(cv2.dilate(mk,np.ones((9,9),np.uint8))>0)&(mk==0)&(a[...,3]>200)
    if fill is not None:
        c=np.array(fill[:3]); src=rgb.copy(); src[(np.abs(rgb-c).sum(2)>=70)&(mk==0)]=c
    elif ring.sum()>=8:                              # inpaint only from skin: wrinkles, brows and lashes around the
        c=np.median(rgb[ring],0)                     # eye would smear into it (Gufron), so they are hidden from it
        ok=ring&(np.abs(rgb-c).sum(2)<70)
        if ok.sum()>=8: c=np.median(rgb[ok],0)
        src=rgb.copy(); src[(np.abs(rgb-c).sum(2)>=70)&(mk==0)]=c
    else: src=rgb
    res=cv2.inpaint(np.ascontiguousarray(src.astype(np.uint8)),mk,5,cv2.INPAINT_TELEA)
    a[...,:3]=np.where(mk[...,None]>0,res,a[...,:3])
    im.paste(Image.fromarray(a,'RGBA'),(X0,Y0))
def _erase_e(im,e,grow=None):
    if e.get('mask') is not None: _inpaint(im,e['mask'],grow,fill=e.get('fill'))
    else: _erase(im,e['erase'],e['skin'])
def _erase(im,box,skin,grow=0.18):
    """fallback when no feature was detected: a soft-edged skin ellipse a little larger than the box"""
    x0,y0,x1,y1=box; gx=(x1-x0)*grow+2; gy=(y1-y0)*grow+2
    v=_Vec(im,(x0-gx,y0-gy,x1+gx,y1+gy),4); v.ellipse((x0-gx,y0-gy,x1+gx,y1+gy),fill=tuple(skin)+(255,)); v.done()
DARK_HD=(40,22,20,255); LIP_HD=(196,98,92,255)
def _closed_eye(im,e,B,kind='blink'):
    """eye shut: lash curve across the measured eye width. blink = gentle down curve, joy = ^ (laugh / jump)"""
    ex0,ey0,ex1,ey1=e['box']; cx=(ex0+ex1)/2; cy=(ey0+ey1)/2; ew,eh=B['eye_px']
    lw=max(2.2,eh*0.16); v=_Vec(im,(cx-ew,cy-eh,cx+ew,cy+eh))
    if kind=='joy': v.arc((cx-ew*0.5,cy-eh*0.25,cx+ew*0.5,cy+eh*0.85),200,340,DARK_HD,lw)
    else: v.arc((cx-ew*0.5,cy-eh*0.55,cx+ew*0.5,cy+eh*0.25),25,155,DARK_HD,lw)
    v.done()
def _face(S,B,blink,mouth):
    """blink + mouth on a copy of the HD sprite. Erase boxes come from the drawn features (_blob), so nothing of the
    old eye or mouth shows through; shapes are smooth (_Vec). Sprites that already draw an open mouth talk by moving
    THAT mouth (squash / open from the upper lip), so the drawing style never changes mid-word."""
    mouth,(wf,hf)=_mshape(mouth); talk=mouth; mouth=mouth*hf      # closed-lip sounds (m, b, p) shut the mouth
    if PIXEL: f=_face_native(B,blink,mouth); return f.resize((f.width*NPX,f.height*NPX),Image.NEAREST)
    im=S.copy(); dark=DARK_HD
    if blink>0.05:
        for e in B['eyes']:
            if e is None: continue
            if blink>=0.6: _erase_e(im,e); _closed_eye(im,e,B); continue
            x0,y0,x1,y1=e['erase']; yl=y0+(y1-y0)*min(1,blink/0.6)*0.6      # upper lid comes down
            if e.get('mask') is not None:                # erase the eye, then give back its part under the lid
                x0_,y0_,m_=e['mask']; X0,Y0=int(round(x0_)),int(round(y0_)); Y1=Y0+m_.shape[0]; X1=X0+m_.shape[1]
                keep=im.crop((X0,int(yl),X1,Y1)); _inpaint(im,e['mask'],fill=e.get('fill')); im.paste(keep,(X0,int(yl)))
            else:
                v=_Vec(im,(x0-3,y0-3,x1+3,y1+3),4); v.d.rectangle(v.T(x0-3,y0-3,x1+3,yl),fill=tuple(e['skin'])+(255,)); v.done()
            v=_Vec(im,(x0-3,y0-3,x1+3,y1+3),4); v.line((x0+1,yl,x1-1,yl),dark,max(2,B['eye_px'][1]*0.12)); v.done()
    fw=lambda m_: 0.5 if m_<0.35 else (0.7 if m_<0.7 else 1.0)      # small / mid / wide share of the mouth width
    own=CHARS[char_of(B['name'])]['erase_mouth'] and B.get('mbox')
    if B['open'] and own:
        if talk>0.12:                                    # the drawn mouth, upper lip fixed, jaw height follows the voice
            x0,y0,x1,y1=B['mbox']; px=3; box=(int(x0-px),int(y0-px),int(x1+px)+1,int(y1+px)+1)
            patch=S.crop(box); k=min(1.0,0.15+0.95*mouth); kw=min(1.12,max(0.6,wf))
            if k<0.98 or abs(kw-1)>0.03:
                _inpaint(im,B['mmask']) if B.get('mmask') is not None else _erase(im,(x0,y0,x1,y1),B['skin'],0.12)
                ph=max(3,int(patch.height*k)); pw=max(3,int(patch.width*kw)); sq=patch.resize((pw,ph),Image.LANCZOS)
                box=(box[0]+(patch.width-pw)//2,box[1])
                m_=Image.new('L',sq.size,0); ImageDraw.Draw(m_).ellipse((0,0,sq.width-1,sq.height-1),fill=255)
                m_=m_.filter(ImageFilter.GaussianBlur(1.2)); sq.putalpha(Image.fromarray(np.minimum(np.asarray(sq.getchannel('A')),np.asarray(m_))))
                im.alpha_composite(sq,(box[0],box[1]))
        return im
    mx,my=B['M']
    if own:                                              # closed drawn mouth: centre the talking mouth on it
        x0,y0,x1,y1=B['mbox']; mx,my=(x0+x1)/2,(y0+y1)/2
    if B['open']:
        if mouth>0.28:
            ww=B['mw']*fw(mouth)/2*wf; hh=B['hmax']*(0.45+0.55*mouth)/1.35
            v=_Vec(im,(mx-ww,my-hh,mx+ww,my+hh)); v.ellipse((mx-ww,my-hh*0.55,mx+ww,my+hh*0.8),fill=dark)
            v.ellipse((mx-ww*0.62,my+hh*0.05,mx+ww*0.62,my+hh*0.72),fill=LIP_HD); v.done()
    elif mouth>0.12:
        if own and CHARS[char_of(B['name'])].get('ink') and B.get('mmask') is not None: _inpaint(im,B['mmask'])   # long smile line
        ww=B['mw']*fw(mouth)/2*wf; hh=B['hmax']*(0.3+0.7*mouth)
        v=_Vec(im,(mx-ww,my-hh,mx+ww,my+hh)); v.ellipse((mx-ww,my-hh*0.35,mx+ww,my+hh*0.65),fill=dark)
        v.ellipse((mx-ww*0.62,my+hh*0.02,mx+ww*0.62,my+hh*0.6),fill=LIP_HD); v.done()
    return im
# ---- hand-drawn expressions (Tuan, after 10): the sheet's own heads replace the face for a reaction ----------------
# Each sheet has 4 heads: smile, laugh, calm (eyes closed; Baim: laughing with eyes closed), shock. cut_heads.py cuts
# calm and shock, Upscayl makes the HD ones. The eyes-to-mouth part of the face is moved onto the bust with a 3-point
# affine (eyes + mouth), soft-edged and colour-matched, so a reaction is the illustrator's drawing, not an overlay.
# EXPR_HEAD = eye and mouth centres on head_smile (sprite px, HD / 4); the other heads are aligned to it by phase
# correlation (same layout on the sheet).
EXPR_HEAD={'ibnul':dict(L=(98,126),R=(164,124),M=(132,175)),'gufron':dict(L=(95,126),R=(154,126),M=(125,192)),
           'baim':dict(L=(83,130),R=(152,135),M=(116,185)),'napi':dict(L=(75,135),R=(150,133),M=(114,183)),
           'santri':dict(L=(51,115),R=(110,114),M=(81,155)),'arman':dict(L=(101,133),R=(169,133),M=(136,188)),
           'enggar':dict(L=(99,135),R=(171,135),M=(134,190)),
           'rino':dict(L=(100,134),R=(170,134),M=(133,186))}
EXPR_OF={'shock':'shock','laugh':'laugh','jump':'laugh','sad':'calm'}
EXPR_SKIP={'rino_point','rino_arms','rino_open','rino_think'}   # poses where the swap looks wrong (face_qa): they keep
                                             # the drawn faces. Rino: the sheet heads' glasses smear over the bust's
_EXH={}
def _head_hd(c,kind):
    f=AS+('hd/head_%s.png'%kind if c=='ibnul' else 'hd/%s/head_%s.png'%(c,kind))
    return smooth_hd(Image.open(f).convert('RGBA'),c) if _os.path.exists(f) else None
def _expr_head(c,kind):
    """(HD head RGBA, landmarks L/R/M in its HD px) or None"""
    k=(c,kind)
    if k in _EXH: return _EXH[k]
    out=None; h=_head_hd(c,kind); s0=_head_hd(c,'smile')
    if h is not None and s0 is not None and c in EXPR_HEAD:
        def m_(im):
            a=np.asarray(im.resize((im.width//4,im.height//4),Image.LANCZOS)).astype(np.float32)
            return a[...,3]/255.0*(255-a[...,:3].mean(2))/255.0          # dark, opaque parts (hair, hat, outline)
        A=m_(s0); Bm=m_(h); H_=max(A.shape[0],Bm.shape[0]); W_=max(A.shape[1],Bm.shape[1])
        pa_=np.zeros((H_,W_),np.float32); pb=np.zeros((H_,W_),np.float32)
        pa_[:A.shape[0],:A.shape[1]]=A; pb[:Bm.shape[0],:Bm.shape[1]]=Bm
        top=int(H_*0.55); win=cv2.createHanningWindow((W_,top),cv2.CV_32F)
        (dx,dy),_r=cv2.phaseCorrelate(pa_[:top],pb[:top],win)           # where the smile head's features sit in h
        lm={n:((x+dx)*4,(y+dy)*4) for n,(x,y) in EXPR_HEAD[c].items()}
        from scipy import ndimage
        a=np.asarray(h).astype(np.int32); ex_,ey_=(lm['L'][0]+lm['R'][0])/2,(lm['L'][1]+lm['R'][1])/2
        sk=np.median(a[int(ey_+0.45*(lm['M'][1]-ey_))-6:int(ey_+0.45*(lm['M'][1]-ey_))+6,int(lm['L'][0])-6:int(lm['L'][0])+6,:3].reshape(-1,3),0)
        skin_m=(np.abs(a[...,:3]-sk).sum(2)<70)&(a[...,3]>200)          # the face = skin region around the eyes,
        lab,_n=ndimage.label(skin_m)                                     # holes (eyes, mouth, brows) filled in,
        cid=lab[int(ey_+0.45*(lm['M'][1]-ey_)),int(lm['L'][0])]          # shrunk so no outline / hair comes along
        face=np.ones(a.shape[:2],bool)
        if cid:                                                          # convex hull: eyes that touch the hair
            pts=cv2.findNonZero((lab==cid).astype(np.uint8))              # or wrinkles are not holes, still inside
            face=np.zeros(a.shape[:2],np.uint8); cv2.fillConvexPoly(face,cv2.convexHull(pts),1)
            face=ndimage.binary_erosion(face.astype(bool)&(a[...,3]>200),iterations=10)
        out=(h,lm,face,np.float32(sk))
    _EXH[k]=out; return out
_BFACE={}
def _bust_face(im,B,pt):
    """the bust's own face area (skin around the cheek, convex hull, inside the outline): hair and hat stay out"""
    k=(B['name'],B['flip'],im.size)
    if k not in _BFACE:
        from scipy import ndimage
        a=np.asarray(im).astype(np.int32); sk=(np.abs(a[...,:3]-np.int32(B['skin'])).sum(2)<75)&(a[...,3]>200)
        lab,_n=ndimage.label(sk); cid=lab[int(pt[1]),int(pt[0])]
        f=np.ones(sk.shape,np.float32)
        if cid:
            f=np.zeros(sk.shape,np.uint8); cv2.fillConvexPoly(f,cv2.convexHull(cv2.findNonZero((lab==cid).astype(np.uint8))),1)
            f=cv2.erode(f,np.ones((5,5),np.uint8)).astype(np.float32)*(a[...,3]>200)
        _BFACE[k]=f
    return _BFACE[k]
def _expr_swap(im,B,kind,u):
    """replace the face (brows, eyes, nose, mouth) with the sheet's expression head; False when not possible"""
    c=char_of(B['name']); ek=EXPR_OF.get(kind)
    if not HD or ek is None or B['name'] in EXPR_SKIP: return False
    # Reject before erasing the original face, including on the last reaction frames.
    if u>=REACT_DUR[kind]-0.12: return False
    if c=='baim' and kind=='sad': return False  # his calm head is a second laugh
    eh=_expr_head(c,ek)
    if eh is None: return False
    h,lm,face,hsk=eh; hw=h.width
    if B['flip']:
        h=h.transpose(Image.FLIP_LEFT_RIGHT); face=face[:,::-1]; lm={'L':(hw-lm['R'][0],lm['R'][1]),'R':(hw-lm['L'][0],lm['L'][1]),'M':(hw-lm['M'][0],lm['M'][1])}
    cs=[((e['box'][0]+e['box'][2])/2,(e['box'][1]+e['box'][3])/2) for e in B['eyes']+B['winks'] if e]
    if len(cs)<2: return False
    cs.sort(); dL,dR=cs[0],cs[-1]; dM=B['M']
    if B.get('mbox'): x0,y0,x1,y1=B['mbox']; dM=((x0+x1)/2,(y0+y1)/2)
    ed_d=math.dist(dL,dR); ed_s=math.dist(lm['L'],lm['R']); k=ed_d/ed_s
    hs=h.resize((max(1,int(h.width*k)),max(1,int(h.height*k))),Image.LANCZOS)
    src=np.float32([[p[0]*k,p[1]*k] for p in (lm['L'],lm['R'],lm['M'])]); dst=np.float32([dL,dR,dM])
    Mx=cv2.getAffineTransform(src,dst)
    W_,H_=im.size; a=np.asarray(hs).astype(np.float32)
    al=a[...,3:4]/255.0; pre=np.concatenate([a[...,:3]*al,al*255],2)     # premultiplied: no dark fringes
    wp=cv2.warpAffine(pre,Mx,(W_,H_),flags=cv2.INTER_LINEAR,borderValue=0)
    fm=cv2.resize(face.astype(np.float32),(hs.width,hs.height),interpolation=cv2.INTER_AREA)
    fm=cv2.warpAffine(fm,Mx,(W_,H_),flags=cv2.INTER_LINEAR,borderValue=0)
    wa=wp[...,3]/255.0; wrgb=wp[...,:3]/np.maximum(wa[...,None],1e-3)
    # mask: an ellipse from above the brows to under the mouth, inside the face outline
    ex=(dL[0]+dR[0])/2; ey=(dL[1]+dR[1])/2; e2m=max(10.0,dM[1]-ey)
    top=ey-1.0*e2m; bot=dM[1]+(0.25 if B['name'].endswith('think') else 0.55)*e2m; rx=0.86*ed_d   # think: hand at the chin
    m=np.zeros((H_,W_),np.float32)
    cv2.ellipse(m,(int(ex),int((top+bot)/2)),(int(rx),int((bot-top)/2)),0,0,360,1.0,-1)
    bf=_bust_face(im,B,(dL[0],(dL[1]+dM[1])/2))                       # cheek under the left eye = skin
    m=cv2.GaussianBlur(m*fm*bf,(0,0),max(2.0,0.06*ed_d))*np.clip(wa,0,1)
    if m.max()<0.05: return False
    if CHARS[c].get('ink'):                                            # line art: only the drawn features move over (both
        e_h=((lm['L'][0]+lm['R'][0])/2,(lm['L'][1]+lm['R'][1])/2); q=lm['M'][1]-e_h[1]; ed=lm['R'][0]-lm['L'][0]   # brows,
        a_=np.asarray(h).astype(np.int32); yy,xx=np.mgrid[0:a_.shape[0],0:a_.shape[1]]      # eyes, mouth), on the bust's
        ell=lambda cx,cy,rx,ry: ((xx-cx)/rx)**2+((yy-cy)/ry)**2<=1                         # own skin, nose and beard
        d_=np.abs(a_[...,:3]-hsk).sum(2)
        _n,lab_,st_,_c=cv2.connectedComponentsWithStats((ell(lm['M'][0],lm['M'][1]+0.02*q,0.62*ed,0.44*q)&face&(d_>85)).astype(np.uint8),connectivity=8)
        ink=lab_==1+int(np.argmax(st_[1:,4])) if _n>1 else np.zeros(face.shape,bool)       # the mouth; not nostrils, stubble
        for k_ in ('L','R'): ink|=ell(lm[k_][0],lm[k_][1]-0.24*q,0.42*ed,0.66*q)&face&(d_>60)
        ink=cv2.dilate(cv2.morphologyEx(ink.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)),np.ones((9,9),np.uint8)).astype(np.float32)
        ink=cv2.resize(ink,(hs.width,hs.height),interpolation=cv2.INTER_AREA)
        m=cv2.GaussianBlur(cv2.warpAffine(ink,Mx,(W_,H_),flags=cv2.INTER_LINEAR,borderValue=0)*bf,(0,0),1.2)*np.clip(wa,0,1)
    # erase the bust's own eyes and mouth first (same inpaint as the drawn reactions): nothing shows through the edge
    for e in B['eyes']+B['winks']:
        if e: _erase_e(im,e,max(3,int(round(K*2))))
        if e and CHARS[c].get('ink'):                                  # and the crease of the lid
            x0,y0,x1,y1=e['box']; cx_,cy_=(x0+x1)/2,(y0+y1)/2; ew,eh=B['eye_px']
            moods._sweep(im,B,e['skin'],(cx_-ew*0.8,cy_-eh*1.0,cx_+ew*0.8,cy_+eh*0.9))
    if B.get('mmask') is not None: _inpaint(im,B['mmask'])
    elif B.get('mbox'): _erase(im,B['mbox'],B['skin'],0.15)
    base=np.asarray(im).astype(np.float32)
    m*=(base[...,3]/255.0)
    ring=(m>0.05)&(wa>0.9)&(np.abs(base[...,:3]-np.float32(B['skin'])).sum(2)<70)&(np.abs(wrgb-hsk).sum(2)<70)
    if ring.sum()>30:                                                  # colour match on pixels that are skin in both
        sk_b=np.median(base[...,:3][ring],0); sk_h=np.median(wrgb[ring],0)
        wrgb=wrgb*np.clip(sk_b/np.maximum(sk_h,1),0.7,1.4)              # gain per channel: keeps the line work dark
    m=m[...,None]                                                      # a fade would show the erased face half-way
    base[...,:3]=base[...,:3]*(1-m)+np.clip(wrgb,0,255)*m
    im.paste(Image.fromarray(base.astype(np.uint8),'RGBA'))
    return True
# Baim's eyebrow bounds in the original bust sheets (x, y, width, height).
_BAIM_BROWS={
    'baim_point': ((108,103,40,7),(171,98,28,11)),
    'baim_arms':  ((49,105,35,8),(112,95,32,13)),
    'baim_open':  ((99,99,40,12),(162,103,27,9)),
    'baim_think': ((32,109,35,7),(88,95,33,16)),
}

def _baim_sad(im,B):
    """Raised inner brows, lowered eyelids and a closed, downturned mouth."""
    for e in B['eyes']+B['winks']:
        if e:
            _erase_e(im,e)
            _closed_eye(im,e,B)
    for side,(x,y,w,h) in zip((1,-1),_BAIM_BROWS[B['name']]):
        x,y,w,h=[round(n*K) for n in (x,y,w,h)]
        if B['flip']: x=im.width-x-w; side=-side
        mask=np.asarray(im.crop((x-2,y-2,x+w+2,y+h+2)))[...,0]<155
        _inpaint(im,(x-2,y-2,mask))
        v=_Vec(im,(x,y-w*0.2,x+w,y+h+w*0.2))
        outer=x if side==1 else x+w
        points=[(outer+side*w*u,y+h/2+w*dv) for u,dv in
                ((0,.16),(.3,.01),(.82,-.17),(.94,-.15),(.95,-.07),(.84,-.03),(.36,.08))]
        v.polygon(points,fill=(57,42,36,255))
        v.done()
    if B.get('mmask') is not None: _inpaint(im,B['mmask'])
    elif B.get('mbox'): _erase(im,B['mbox'],B['skin'])
    mx,my=B['M']
    if B.get('mbox'):
        x0,y0,x1,y1=B['mbox']
        mx,my=(x0+x1)/2,(y0+y1)/2
    r=B['mw']*0.33
    v=_Vec(im,(mx-r,my-r,mx+r,my+r))
    v.arc((mx-r,my-r*0.25,mx+r,my+r*0.85),205,335,DARK_HD,B['eye_px'][1]*0.13)
    v.done()

def _react_hd(im,B,kind,u,blink):
    """reaction face for HD sprites, smooth shapes sized from the measured eye and mouth: shock = round eyes + O
    mouth, laugh / jump = ^ eyes + open laugh, demn = slanted brows over narrowed eyes + shouting mouth. Every eye
    (open and winking) is erased and redrawn, so a wink pose laughs with both eyes like the others"""
    ew,eh=B['eye_px']; white=(255,255,255,255)
    if kind=='sad' and char_of(B['name'])=='baim':
        return _baim_sad(im,B)
    if kind=='sad':                              # fallback without a calm head: eyes closed, mouth kept
        for e in B['eyes']:
            if e: _erase_e(im,e); _closed_eye(im,e,B)
        return
    for e in B['eyes']+B['winks']:
        if e is None: continue
        _erase_e(im,e)
        x0,y0,x1,y1=e['box']; cx=(x0+x1)/2; cy=(y0+y1)/2
        if kind in ('laugh','jump'): _closed_eye(im,e,B,'joy'); continue
        v=_Vec(im,(cx-ew,cy-eh*1.4,cx+ew,cy+eh*1.2)); lw=max(2,eh*0.13)
        if kind=='shock':
            rx,ry=ew*0.5,eh*0.68
            v.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=white,outline=DARK_HD,width=lw)
            pr=min(rx,ry)*0.36; v.ellipse((cx-pr,cy-pr,cx+pr,cy+pr),fill=DARK_HD)
        elif kind=='demn':
            left=cx<B['A'][0]; sg=1 if left else -1
            v.polygon([(cx-ew*0.55*sg,cy-eh*0.95),(cx+ew*0.55*sg,cy-eh*0.35),(cx+ew*0.5*sg,cy-eh*0.12),(cx-ew*0.55*sg,cy-eh*0.68)],fill=DARK_HD)
            v.chord((cx-ew*0.48,cy-eh*0.55,cx+ew*0.48,cy+eh*0.45),0,180,fill=white,outline=DARK_HD,width=int(lw*SS))
            pr=eh*0.2; v.ellipse((cx-pr,cy-pr*0.2,cx+pr,cy+pr*1.6),fill=DARK_HD)
        v.done()
    own=CHARS[char_of(B['name'])]['erase_mouth']
    if own:
        if B.get('mmask') is not None: _inpaint(im,B['mmask'])
        elif B.get('mbox'): _erase(im,B['mbox'],B['skin'],0.15)
        else:
            mx_,my_=B['M']; hw=B['mw']*0.55; hh=max(B['hmax']*0.45,B['mh']*0.62); _erase(im,(mx_-hw,my_-hh,mx_+hw,my_+hh),B['skin'],0)
    mx,my=B['M']
    if own and B.get('mbox'): x0,y0,x1,y1=B['mbox']; mx,my=(x0+x1)/2,(y0+y1)/2-(y1-y0)*0.1
    mw=B['mw']; hcap=0.42*B['e2m']
    v=_Vec(im,(mx-mw,my-hcap,mx+mw,my+hcap*1.6))
    if kind=='shock':
        rx=mw*0.2; ry=min(hcap*0.6,mw*0.26)
        v.ellipse((mx-rx,my-ry,mx+rx,my+ry),fill=DARK_HD); v.ellipse((mx-rx*0.6,my,mx+rx*0.6,my+ry*0.85),fill=LIP_HD)
    elif kind in ('laugh','jump','demn'):
        ww=mw*(0.5 if kind=='demn' else 0.45); hh=min(hcap*(1.15 if kind=='demn' else 1.0),ww*1.1)
        top=my-hh*0.3
        v.chord((mx-ww,top-hh,mx+ww,top+hh),0,180,fill=DARK_HD)                       # D: flat top, round bottom
        v.chord((mx-ww*0.62,top+hh*0.35,mx+ww*0.62,top+hh*0.95),180,360,fill=LIP_HD)  # tongue
        v.chord((mx-ww*0.86,top-hh*0.25,mx+ww*0.86,top+hh*0.3),0,180,fill=white)      # upper teeth
    v.done()
def _sm(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def _warp(arr,j,theta,rigid=False):
    """bend an arm: rotate pixels about the elbow/wrist by theta*weight (weight 1 on the limb, 0 on the body)"""
    if abs(theta)<0.05: return arr
    H_,W_=arr.shape[:2]; cx,cy=j['c']; tx,ty=j['t']; L=math.hypot(tx-cx,ty-cy); tvx,tvy=(tx-cx)/L,(ty-cy)/L
    rad=L+j['R0']+j['R1']*3.0; x0=int(max(0,cx-rad)); x1=int(min(W_,cx+rad)); y0=int(max(0,cy-rad)); y1=int(min(H_,cy+rad))
    ys,xs=np.mgrid[y0:y1,x0:x1].astype(np.float32); rx=xs-cx; ry=ys-cy
    s_=(rx*tvx+ry*tvy)/L; d_=np.abs(rx*tvy-ry*tvx)
    w=_sm((s_-0.06)/0.40)
    if j['fade']: w=w*(1-_sm((s_-1.0)/0.12))
    w=w*np.exp(-(np.maximum(0,d_-j['R0'])/j['R1'])**2)
    if rigid: w=(w>0.5).astype(np.float32)            # pixel mode: the limb turns as one rigid piece (no smeared pixels)
    ang=(theta*math.pi/180)*w; ca=np.cos(-ang); sa=np.sin(-ang)
    mx=(cx+ca*rx-sa*ry).astype(np.float32); my=(cy+sa*rx+ca*ry).astype(np.float32)
    roi=cv2.remap(arr,mx,my,RI,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    out=arr.copy(); out[y0:y1,x0:x1]=roi; return out
def _arm_cut(B,j):
    """(mask, what is behind it) of an arm that moves as its own layer over long hair: every skin piece that lies within
    `band` of the line elbow -> finger tip, plus its dark outline. Behind it: the nearest pixel beside the arm"""
    from scipy import ndimage
    im=np.zeros((B['img'].height+2*PAD,B['img'].width+2*PAD,4),np.uint8); im[PAD:-PAD,PAD:-PAD]=np.asarray(B['img'])
    v=im[...,:3].astype(np.int32); lum=v.sum(2)/3; H_,W_=lum.shape
    cx,cy=j['c']; tx,ty=j['t']; L=math.hypot(tx-cx,ty-cy); ys,xs=np.mgrid[0:H_,0:W_].astype(np.float32)
    s_=((xs-cx)*(tx-cx)+(ys-cy)*(ty-cy))/L/L; d_=np.abs((xs-cx)*(ty-cy)-(ys-cy)*(tx-cx))/L
    zone=(s_>-0.6)&(s_<1.25)&(d_<j['band'])
    skin=(im[...,3]>200)&(v[...,0]>165)&(v[...,0]-v[...,2]>35)&(v[...,1]>95)
    lab,n=ndimage.label(skin); idx=np.arange(1,n+1)
    share=ndimage.mean(zone,lab,idx); size=ndimage.sum(skin,lab,idx)
    m=np.isin(lab,idx[(share>0.9)&(size>6*K*K)])
    m=ndimage.binary_fill_holes(ndimage.binary_closing(m,iterations=int(2.5*K)))
    for _ in range(int(3.8*K)): m|=ndimage.binary_dilation(m)&(lum<100)&(im[...,3]>40)&zone      # the outline
    m=ndimage.binary_dilation(m,iterations=2)|(ndimage.binary_dilation(m,iterations=5)&(im[...,3]<250))    # its soft edge
    rest=(im[...,3]>40)&~m; r=int(1.6*K); disk=np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r
    body=ndimage.binary_opening(rest,disk); near=ndimage.binary_dilation(m,iterations=int(3*K))
    lab,n=ndimage.label(rest&~body); idx=np.arange(1,n+1)                    # crumbs between the arm and the hair go along
    if n: m|=np.isin(lab,idx[(ndimage.minimum(near,lab,idx)>0)&(ndimage.sum(rest,lab,idx)>0)])&rest&~body
    d1,(iy,ix)=ndimage.distance_transform_edt(~ndimage.binary_erosion(body,iterations=2),return_indices=True)
    d2=ndimage.distance_transform_edt((im[...,3]>40)|m)                      # beside a gap the body goes on only a little
    back=im[iy,ix].astype(np.float32); back[...,3]=cv2.GaussianBlur(np.where(d1<0.4*d2,255,0).astype(np.float32),(0,0),1.2)
    back[...,:3]*=back[...,3:]/255
    return cv2.GaussianBlur(m.astype(np.float32),(0,0),0.7)[...,None],back
def _swing(arr,B,j,theta):
    """like _warp for a joint with `band`: the arm is a layer that turns over the body, so a finger beside long hair keeps
    its shape and the hair is not dragged along"""
    theta*=j['gain'] or 1.0
    if abs(theta)<0.05: return arr
    if 'cut' not in j: j['cut']=_arm_cut(B,j)
    m,back=j['cut']; a=arr.astype(np.float32); arm=a*m; body=a*(1-m)+back*m
    H_,W_=arr.shape[:2]; cx,cy=j['c']; tx,ty=j['t']; LL=(tx-cx)**2+(ty-cy)**2
    ys,xs=np.mgrid[0:H_,0:W_].astype(np.float32); rx=xs-cx; ry=ys-cy
    ang=(theta*math.pi/180)*_sm(((rx*(tx-cx)+ry*(ty-cy))/LL-0.06)/0.40); ca=np.cos(-ang); sa=np.sin(-ang)
    arm=cv2.remap(arm,(cx+ca*rx-sa*ry).astype(np.float32),(cy+sa*rx+ca*ry).astype(np.float32),RI,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    return np.clip(arm+body*(1-np.clip(arm[...,3:]/255,0,1))+0.5,0,255).astype(np.uint8)
def _shrug(arr,lift,k=None,pad=None):
    k=K if k is None else k; pad=PAD if pad is None else pad
    if abs(lift)<0.2: return arr
    H_,W_=arr.shape[:2]; ys=np.arange(H_,dtype=np.float32)[:,None]*np.ones((1,W_),np.float32); xs=np.ones((H_,1),np.float32)*np.arange(W_,dtype=np.float32)[None,:]
    top=pad+180*k; bot=pad+285*k
    w=_sm((ys-top)/(30*k))*(1-_sm((ys-(bot-40*k))/(60*k)))
    my=(ys+lift*w).astype(np.float32)
    return cv2.remap(arr,xs,my,RI,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
def _nod(arr,B,dip,tilt,k=None,pad=None,top=0.0,turn=0.0,look=0.0):
    """move the head only: rotate it by `tilt` degrees about the neck and dip it `dip` px; the body stays put.
    Weight 1 above the chin, fading to 0 over 24 sprite px at the neck. `top` = extra degrees for the part above the
    eyes only (hair, peci): follow-through, it trails the head's own motion (Tuan, after 11).
    turn / look = the features slide sideways / down in the face by that many px, hair and outline barely move: the head
    turns toward someone without a new drawing (since 2026-12-24)"""
    if abs(dip)<0.3 and abs(tilt)<0.1 and abs(top)<0.1 and abs(turn)<0.3 and abs(look)<0.3: return arr
    k=K if k is None else k; pad=PAD if pad is None else pad
    H_,W_=arr.shape[:2]; px=B['A'][0]+pad; neck=B['M'][1]+26*k+pad
    ys,xs=np.mgrid[0:H_,0:W_].astype(np.float32)
    w=1-_sm((ys-(neck-12*k))/(24*k))
    eye=B['A'][1]+pad; w2=_sm((eye-ys)/(70*k))
    ang=np.deg2rad(tilt)*w+np.deg2rad(top)*w2; ca=np.cos(ang); sa=np.sin(ang); rx=xs-px; ry=ys-neck
    mx=(px+ca*rx-sa*ry).astype(np.float32); my=(neck+sa*rx+ca*ry-dip*w).astype(np.float32)
    if turn or look:                             # in the unmoved face: strongest at the nose, nothing at the outline
        cx,cy=(B['A'][0]+B['M'][0])/2+pad,B['A'][1]+0.3*(B['M'][1]-B['A'][1])+pad
        f=np.clip(1-((mx-cx)/(0.60*B['face']))**2-((my-cy)/(1.75*B['e2m']))**2,0,1); f=f*f*(3-2*f)
        mx-=turn*f; my-=look*f
    return cv2.remap(arr,mx,my,RI,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
def _px_tidy(a):
    """after bending on the art grid: drop orphan pixels (fewer than 2 opaque 8-neighbours) and close the outline where
    the bend opened it (only next to edge pixels that are not outline already, so it never doubles)"""
    from scipy import ndimage
    m=a[...,3]>0; lab,nl=ndimage.label(m,structure=np.ones((3,3)))
    if nl>1:                                     # keep the body; fragments torn off by the bend go
        sz=ndimage.sum(m,lab,range(1,nl+1)); m=lab==(1+int(np.argmax(sz)))
    P=np.pad(m,1); nb=sum(P[1+dy:P.shape[0]-1+dy,1+dx:P.shape[1]-1+dx] for dy in (-1,0,1) for dx in (-1,0,1) if dy or dx)
    m2=m&(nb>=2); a[...,3]=np.where(m2,a[...,3],0)
    P2=np.pad(m2,1); t4=~(P2[:-2,1:-1]&P2[2:,1:-1]&P2[1:-1,:-2]&P2[1:-1,2:])
    ol=np.array(GRID['outline'],np.uint8); edge=m2&t4&(np.abs(a[...,:3].astype(int)-ol).sum(-1)>30)
    E=np.pad(edge,1); near=E[:-2,1:-1]|E[2:,1:-1]|E[1:-1,:-2]|E[1:-1,2:]
    ring=near&~m2; a[ring,:3]=ol; a[ring,3]=255
    return a
def pose_canvas_px(name,flip,blink,mouth,gest=None,react=None):
    mouth=_mshape(mouth)[0]*_mshape(mouth)[1][1]
    """pixel mode: face, arm bends, shrug and nod all happen on the art-pixel grid, then ONE nearest upscale. Motion moves
    in whole art pixels (classic pixel animation), nothing is resampled between pixels, so no torn or ghost pixels"""
    B=base(name,flip); n=NPX; pn=PAD//n; gest=gest or {}; kn=1/B['cell']
    im=_face_native(B,blink,mouth,react)
    pad=Image.new('RGBA',(im.width+2*pn,im.height+2*pn),(0,0,0,0)); pad.alpha_composite(im,(pn,pn))
    a=np.asarray(pad).copy(); sgn=-1 if B['flip'] else 1
    for j in B['joints']:
        jn=dict(c=((j['c'][0]-PAD)/n+pn,(j['c'][1]-PAD)/n+pn),t=((j['t'][0]-PAD)/n+pn,(j['t'][1]-PAD)/n+pn),R0=j['R0']/n,R1=j['R1']/n,k=j['k'],fade=j['fade'])
        a=_warp(a,jn,sgn*gest.get(j['k'],0.0),rigid=True)
    if name.endswith('arms'): a=_shrug(a,gest.get('lift',0.0)*kn,kn,pn)
    Bn=dict(A=(B['A'][0]/n,B['A'][1]/n),M=(B['M'][0]/n,B['M'][1]/n))
    a=_nod(a,Bn,gest.get('nod',0.0)*kn,sgn*gest.get('tilt',0.0),kn,pn)
    if any(abs(v)>0.05 for v in gest.values()): a=_px_tidy(a)
    if react: _fx(a,B['A'][0]/n+pn,B['A'][1]/n+pn,react[0],react[1])     # after tidy: it would drop the loose bits
    out=Image.fromarray(a).resize((a.shape[1]*n,a.shape[0]*n),Image.NEAREST)
    c=Image.new('RGBA',(CW,CH),(0,0,0,0)); c.alpha_composite(out,(int(AX-B['A'][0]-pn*n),int(AY-B['A'][1]-pn*n))); return c
def pose_canvas(name,flip,blink,mouth,gest=None,react=None):
    if PIXEL: return pose_canvas_px(name,flip,blink,mouth,gest,react)
    B=base(name,flip); gest=gest or {}; mood=react and react[0] in moods.MOODS
    im=moods.draw(B,*react,blink,mouth) if mood else (moods.lift_brows(B,gest['brow'],blink,mouth) if gest.get('brow',0)>0.03 else _face(B['img'],B,blink,mouth))
    if mood:
        for k_,v_ in moods.head(*react).items(): gest[k_]=gest.get(k_,0.0)+v_
    elif react and react[0] not in ('sparkle','confused'):
        if react[1]<REACT_DUR[react[0]]:
            im=im.copy()
            if CHARS[char_of(name)].get('ink') and react[1]<REACT_DUR[react[0]]-0.15: im=moods.plate(B).copy()   # brows come with the reaction
            if not _expr_swap(im,B,react[0],react[1]) and react[1]<REACT_DUR[react[0]]-0.15: _react_hd(im,B,react[0],react[1],blink)
    elif react:                                 # sparkle stars: art-pixel overlay, upscaled nearest (crisp blocks)
        im=im.copy(); dark=(24,19,18,255); kd,ud=react
        if kd not in ('sparkle','confused') and ud<REACT_DUR[kd]-0.15:      # erase the drawn eyes: soft skin ellipses
            dd=ImageDraw.Draw(im)
            for e in B['eyes']+B['winks']:
                if e: x0,y0,x1,y1=e['box']; dd.ellipse((x0-2,y0-1,x1+2,y1+3),fill=e['skin']+(255,))
            if CHARS[char_of(B['name'])]['erase_mouth']:                 # the sprite's own mouth (Gufron: keep the moustache)
                mx_,my_=B['M']; hw=B['mw']*0.55; hh=max(B['hmax']*0.45,B['mh']*0.62)
                dd.ellipse((mx_-hw,my_-hh,mx_+hw,my_+hh),fill=B['skin']+(255,))
        for part,n in (('mouth',B['n'][1]),('eyes',B['n'][0])):
            ov=Image.new('RGBA',(im.width//n+1,im.height//n+1),(0,0,0,0)); d=ImageDraw.Draw(ov)
            _face_react(d,B,react[0],react[1],blink,{'X':dark,'R':(196,98,92,255)},part,n)
            im.alpha_composite(ov.resize((ov.width*n,ov.height*n),Image.NEAREST).crop((0,0,im.width,im.height)))
    pad=Image.new('RGBA',(im.width+2*PAD,im.height+2*PAD),(0,0,0,0)); pad.alpha_composite(im,(PAD,PAD))
    a=np.asarray(pad).copy(); al=a[...,3:4].astype(np.uint16)
    a[...,:3]=(a[...,:3].astype(np.uint16)*al//255).astype(np.uint8)          # premultiply
    sgn=-1 if B['flip'] else 1
    for j in B['joints']:
        a=_swing(a,B,j,sgn*gest.get(j['k'],0.0)) if j['band'] else _warp(a,j,sgn*gest.get(j['k'],0.0))
    if name.endswith('arms'): a=_shrug(a,gest.get('lift',0.0)*K)
    a=_nod(a,B,gest.get('nod',0.0)*K,sgn*gest.get('tilt',0.0),top=sgn*gest.get('top',0.0),turn=sgn*gest.get('turn',0.0),look=gest.get('look',0.0))
    fxl=None
    if react and REACTION_MARKS:
        n=B['n'][2]; ov=np.zeros((a.shape[0]//n+1,a.shape[1]//n+1,4),np.uint8)
        (moods.fx if mood else _fx)(ov,(B['A'][0]+PAD)/n,(B['A'][1]+PAD)/n,react[0],react[1],*((B['flip'],) if mood else ()))
        fxl=Image.fromarray(ov).resize((ov.shape[1]*n,ov.shape[0]*n),Image.NEAREST).crop((0,0,a.shape[1],a.shape[0]))
    al=a[...,3:4].astype(np.float32); rgb=a[...,:3].astype(np.float32)*255/np.maximum(al,1)
    a[...,:3]=np.clip(rgb,0,255).astype(np.uint8)
    out=Image.fromarray(a,'RGBA')
    if fxl is not None: out.alpha_composite(fxl)
    c=Image.new('RGBA',(CW,CH),(0,0,0,0)); c.alpha_composite(out,(int(AX-B['A'][0]-PAD),int(AY-B['A'][1]-PAD))); return c
# ---- timeline -------------------------------------------------------
_ENVC={}
def _envs(env):
    """(fast envelope at 100 Hz, onsets [(t, strength)]) for this narration, cached per process.
    fast = attack/release follower (no frame-to-frame flicker); onsets = stressed syllables (fast rises over slow)."""
    k=id(env)
    if k not in _ENVC:
        try: dur=C.duration(C.find_audio())
        except Exception: dur=120.0
        n=int(dur*100)+2; raw=[env(i/100) for i in range(n)]
        fast=np.zeros(n,np.float32); slow=np.zeros(n,np.float32); f=sl=0.0
        for i,v in enumerate(raw):
            f+=(0.55 if v>f else 0.12)*(v-f); sl+=(0.05 if v>sl else 0.02)*(v-sl); fast[i]=f; slow[i]=sl
        d=fast-slow; on=[]; last=-99
        for i in range(1,n):
            if d[i]>0.09>=d[i-1] and i-last>32:
                on.append((i/100,float(min(1.0,d[i:i+15].max()*2.6)))); last=i
        _ENVC[k]=(fast,on)
    return _ENVC[k]
def envf(env,g):
    fast,_=_envs(env); return float(fast[min(max(int(g*100),0),len(fast)-1)])
MOUTH_LEVELS=((0.10,0.0),(0.26,0.32),(0.48,0.6),(9,0.9))      # envelope threshold -> mouth opening (4 visemes)
# ---- mouth shape per sound (Tuan, after 10): the loudness gives the opening, the letter being spoken gives the shape --
# work/asr.json (whisper word times) is split evenly over the word's letters; the letter at g picks (width, height)
# factors. Vowels win over consonants next to them (a syllable is mostly its vowel), m/b/p close the lips.
VISEME={'a':(1.0,1.0),'e':(1.12,0.62),'i':(1.18,0.5),'o':(0.72,0.95),'u':(0.58,0.62),
        'm':(0.95,0.0),'b':(0.95,0.0),'p':(0.95,0.0),'f':(0.9,0.22),'v':(0.9,0.22),'w':(0.62,0.5)}
VIS_REST=(0.88,0.6)                                            # other consonants: half open
WORDS=None
def _words():
    global WORDS
    if WORDS is None:
        f=SP+'asr.json'
        try: WORDS=[(w['t0'],w['t1'],''.join(ch for ch in w['w'].lower() if ch.isalpha()),w['w']) for w in _json.load(open(f))]
        except (OSError,ValueError,KeyError): WORDS=[]
    return WORDS
def viseme_at(g):
    """(width, height) factor of the mouth at time g; (1,1) when no word is spoken or there is no asr.json"""
    for t0,t1,w,_raw in _words():
        if t0<=g<t1 and w:
            i=min(len(w)-1,int((g-t0)/max(t1-t0,1e-3)*len(w))); ch=w[i]
            if ch not in 'aeiou':                              # a consonant next to a vowel takes half the vowel
                for j in (i+1,i-1):
                    if 0<=j<len(w) and w[j] in 'aeiou' and ch not in 'mbp':
                        a=VISEME.get(ch,VIS_REST); b=VISEME[w[j]]; return ((a[0]+b[0])/2,(a[1]+b[1])/2)
            return VISEME.get(ch,VIS_REST)
        if t0>g: break
    return (1.0,1.0)
def question_at(g):
    """0..1: leaning in on a question: the word that ends with '?' and the 0.5 s before it, eased in and out"""
    v=0.0
    for t0,t1,_w,raw in _words():
        if t0>g+0.6: break
        if raw.rstrip().endswith('?') and t0-0.5<=g<=t1+0.35:
            v=max(v,_sm((g-(t0-0.5))/0.3)*(1-_sm((g-t1)/0.35)))
    return float(v)
def mouth_at(env,g):
    """visemes on twos: 4 mouth openings x the letter's shape, updated every 2 frames (15 per second) like hand-made
    animation. Returns (opening, (width, height) factor)."""
    g2=math.floor(g*15)/15; v=envf(env,g2); m=0.9
    for th,m_ in MOUTH_LEVELS:
        if v<th: m=m_; break
    return (m,viseme_at(g2)) if m>0 else 0.0
def _mshape(mouth):
    """split a mouth value: a number (old callers, face QA) or (opening, (w, h) factor)"""
    if isinstance(mouth,tuple): return mouth[0],mouth[1]
    return mouth,(1.0,1.0)
def accent(env,g,f=2.0,z=6.5):
    """sum of decaying springs started at each stressed syllable: drives nods and hand beats"""
    _,on=_envs(env); a=0.0
    for t,st in on:
        if t>g: break
        if g-t<0.9: a+=st*math.exp(-z*(g-t))*math.sin(min(math.pi,2*math.pi*f*(g-t)))
    return a
def blink_at(g,seed=3,cues=()):
    """quick close (0.05 s), short hold, slower open (0.09 s); ~1 in 5 is a double blink; plus a blink that hides
    every pose swap"""
    def shape(u):                                   # u = time since blink start
        if u<0.05: return u/0.05
        if u<0.08: return 1.0
        if u<0.17: return 1-(u-0.08)/0.09
        return 0.0
    t=0.9; r=random.Random(seed); v=0.0
    while t<g+1:
        v=max(v,shape(g-t) if g>=t else 0.0)
        if r.random()<0.2: v=max(v,shape(g-t-0.24) if g>=t+0.24 else 0.0)
        t+=r.uniform(2.6,4.4)
    for c in cues:
        if abs(g-c[0])<0.12 and c[0]>0: v=max(v,1-max(0.0,abs(g-c[0])-0.04)/0.08)
    return min(1.0,v)
def smooth_env(env,g,n=3):
    return mouth_at(env,g)
def _spring(A,u,f,z): return A*math.exp(-z*u)*math.cos(2*math.pi*f*u)
def gesture(name,u,g,env):
    """hand/arm animation: swings into place on each pose change, beats on stressed syllables, small idle drift.
    Also returns the head nod (px, positive = down) and tilt (degrees) for _nod."""
    ac=accent(env,g); ev=envf(env,g)
    name=pose_kind(name)                             # every character shares the gesture families
    T=2*math.pi; idle=lambda f,ph=0.0: math.sin(T*f*g+ph)
    tl=lambda g_: 1.6*accent(env,g_)*math.sin(T*0.31*g_)+0.9*math.sin(T*0.17*g_+1.0)
    q=question_at(g)*min(1.0,ev*6+0.3)                      # leaning in on a question (only while this one speaks)
    out={'nod':3.2*ac+0.8*ev+3.5*q,'tilt':tl(g)+4.0*q,
         'top':max(-2.5,min(2.5,(tl(g-0.12)-tl(g))*1.4))}    # hair/peci trail the head by ~0.12 s
    if name=='point':
        a1=6+_spring(-9,u,2.0,7)+7*ac+1.2*idle(0.45)+1.5*ev*idle(1.1)
        out['a1']=max(-5,min(14,a1))
    elif name=='open':
        a1=2+_spring(-14,u,1.8,6)+9*ac+2.5*ev*idle(0.9,0.6)
        a2=4+_spring(-12,u,2.6,7)+11*ac*idle(0.7,0.3)+3*ev*idle(1.3)
        out['a1']=max(-12,min(14,a1)); out['a2']=max(-10,min(18,a2))
    elif name=='think':
        a1=_spring(8,u,2.2,7)+3.5*ac+1.2*idle(0.4)
        out['a1']=max(-5,min(9,a1)); out['nod']*=0.5             # hand at the chin: keep the head calmer
    else:
        lift=_spring(8,u,1.6,6)+5*ac+2*ev+1.5*idle(0.28)
        out['lift']=max(-3,min(12,lift))
    return out
# ---- listening (since 2026-12-24, knob ACTING): with two characters on screen, the silent one is not a still picture ---
_TALK={}
def _talk(env):
    """(0..1 'this voice is in a phrase' at 100 Hz, nod times of whoever listens to it), cached per process. Nods land
    where a listener nods: on a strong syllable at least 1.7 s after the last nod, and as a phrase ends"""
    k=id(env)
    if k not in _TALK:
        from scipy import ndimage
        fast,on=_envs(env); act=ndimage.binary_closing(np.pad(fast>0.09,80),np.ones(70))[80:-80]
        act=ndimage.binary_opening(act,np.ones(20)); soft=ndimage.gaussian_filter1d(act.astype(np.float32),9)
        ends=np.nonzero(act[:-1]&~act[1:])[0]/100.0; nods=[]
        for t,st in sorted([(t+0.12,st) for t,st in on if st>0.35]+[(t-0.05,1.0) for t in ends]):
            if nods and t-nods[-1][0]<1.7: continue
            if act[max(0,min(len(act)-1,int((t-0.6)*100)))]: nods.append((t,0.7+0.3*st))
        _TALK[k]=(soft,nods)
    return _TALK[k]
def talking(env,g):
    """0..1: is this voice speaking around g (short breaths inside a phrase count as speaking)"""
    a=_talk(env)[0]; return float(a[min(max(int(g*100),0),len(a)-1)])
def listen(g,env,partner,side,mix=1.0):
    """extra gesture of a character whose partner (their envelope) stands on `side` (-1 = image left): it faces them,
    leans in and nods while they talk, and lifts the brows at their question. Screen px and degrees"""
    me=talking(env,g); you=talking(partner,g)*(1-me); nod=0.0
    for t,amp in _talk(partner)[1]:
        u=g-t
        if u<0: break
        if u<1.1: nod+=amp*(math.sin(math.pi*min(1,u/0.34))+0.45*math.sin(math.pi*min(1,max(0,u-0.40)/0.30)))   # nod-nod
    q=question_at(g)*you
    return dict(turn=side*(4+6*you)*mix,nod=(4.2*nod*(1-me)-1.5*q)*mix,lean=side*(0.5*me+1.7*you)*mix,brow=q*mix)
LAST_FACE=(AX,AY,FACE_REF*K)
def pip_box(D_frac=0.70,up=0.12):
    """square crop for the PIP circle from the last rendered face: the face fills ~70 percent of the diameter, centre
    a little above the eyes so the peci stays inside"""
    ax,ay,fw=LAST_FACE; D=fw/D_frac; cy=ay-up*D
    return (int(ax-D/2),int(cy-D/2),int(ax+D/2),int(cy+D/2))
def gaze_at(g, windows):
    """One screen-space look per beat. Ease into the target, then release more slowly."""
    for start,end,x,y in windows:
        if start<g<end:
            mix=float(_sm(min((g-start)/.16,(end-g)/.24)))
            return mix, max(-1,min(x,1))*10, max(-1,min(y,1))*7
    return 0.,0.,0.


def render_presenter(g,cues,env,cx,anchor_y,rise_t=0.0,rise_dur=0.8,react=None,seed=3,partner=None,gaze=()):
    """cues: [(t,pose,flip),...] sorted; returns (RGBA layer, x, y) placed so the eye-anchor sits at (cx,anchor_y).
    react = this character's reaction list (default: REACT, the presenter's); seed = its own blink rhythm;
    partner = (envelope, side, mix) of the character it is talking with: see listen()"""
    i=0
    for j,(t,_,_) in enumerate(cues):
        if g>=t: i=j
    t0,pose,flip=cues[i]; m=mouth_at(env,g); bl=blink_at(g,seed=seed,cues=cues)
    rx=react_at(g,react)
    ges=gesture(pose,g-t0,g,env); lean=0.0
    if partner:
        ls=listen(g,env,*partner); lean=ls.pop('lean'); ges['turn']=(-1 if flip else 1)*ls.pop('turn')
        if rx and rx[0] not in moods.MOODS: ls['nod']=ls['brow']=0.0          # a loud reaction plays alone
        ges['nod']+=ls['nod']; ges['brow']=ls['brow']
    if gaze:
        w,tx,ty=gaze_at(g,gaze)
        if w:
            ges['turn']=(1-w)*ges.get('turn',0)+w*(-tx if flip else tx)
            ges['look']=(1-w)*ges.get('look',0)+w*ty
    cur=pose_canvas(pose,flip,bl,m,ges,rx)
    dt=g-t0; pop=0.0; ant=0.0
    # no crossfade (it ghosts pixel art): the body dips for 0.09 s before a swap, the swap is a clean cut hidden
    # by a blink, then it springs up past its rest height and settles
    if i+1<len(cues) and 0<cues[i+1][0]-g<0.09: ant=_sm((0.09-(cues[i+1][0]-g))/0.09)
    if dt<0.45 and i>0: pop=math.sin(min(dt/0.45,1)*math.pi)*(1-min(dt/0.45,1))*0.9
    br=1+0.010*math.sin(g*2*math.pi/(3.4 if envf(env,g)>0.08 else 4.6)); sway=1.1*math.sin(g*0.9)+0.5*math.sin(g*2.1)
    bob=-envf(env,g)*7-abs(math.sin(g*2.2))*2.0+ant*10*K/2.4
    cs=CHAR_S[char_of(pose)]
    sx=br*(1+0.045*pop+0.02*ant)*cs; sy=br*(1-0.05*pop-0.035*ant)*cs
    if rx and not PIXEL:                         # squash and stretch (Tuan, after 11): shock stretches tall then
        kd,ur=rx; ss=0.0                         # wobbles, demn squashes down, jump stretches in the air
        if kd=='shock': ss=0.07*math.exp(-6*ur)*math.cos(2*math.pi*2.6*ur)
        elif kd=='demn': ss=-0.06*math.exp(-5*ur)*math.cos(2*math.pi*2.2*ur)
        elif kd=='jump' and 0.12<ur<0.6: ss=0.05*math.sin(math.pi*(ur-0.12)/0.48)
        sx*=1-ss*0.6; sy*=1+ss
    if rx:                                       # reaction: jump / jolt / shake (whole art pixels in pixel mode)
        mx_,my_=react_motion(*rx)
        if PIXEL: mx_,my_=round(mx_/NPX)*NPX,round(my_/NPX)*NPX
        cx+=mx_; bob+=my_
    if PIXEL:                                    # whole-sprite moves only: breathing, pop and anticipation as offsets
        ax,ay=AX,AY; bob+=-(br-1)*300-pop*14+ant*6
        e=min(1,max(0,(g-rise_t)/rise_dur)); e=1-(1-e)**3
        return cur,int(cx-ax+sway*1.5),int(anchor_y-ay+bob+(1-e)*420)
    lw,lh=cur.size
    if abs(sx-1)>0.002 or abs(sy-1)>0.002:
        cur=cur.resize((int(lw*sx),int(lh*sy)),RS)
    cur=cur.rotate(sway*0.8-lean,Image.NEAREST if PIXEL else Image.BICUBIC,expand=False,center=(cur.width/2,cur.height*0.95))
    ax,ay=AX*sx,AY*sy
    global LAST_FACE                             # face box in the returned layer (for the PIP crop)
    LAST_FACE=(ax,ay,POSES[pose]['face']*K*cs)
    e=min(1,max(0,(g-rise_t)/rise_dur)); e=1-(1-e)**3
    off=(1-e)*420
    return cur,int(cx-ax),int(anchor_y-ay+bob+off)
def face_qa(out):
    """contact sheet: every pose (normal, mirrored) x (rest, mouth small/mid/wide, blink half/full, shock, laugh, sparkle,
    demn), face crop x3 + number checks (lid and reaction eyes 0.9..1.3 x measured eye, mouth <= mw). Returns failures."""
    states=[('diam',0,0.0,None),('kecil',0,0.3,None),('sedang',0,0.6,None),('lebar',0,0.9,None),('kedip 1/2',0.5,0,None),
            ('kedip',1.0,0,None),('shock',0,0,('shock',0.5)),('laugh',0,0,('laugh',0.4)),('sparkle',0,0,('sparkle',0.3)),('demn',0,0,('demn',0.5)),('sad',0,0,('sad',0.6))]
    states+=[(k,0,0,(k,0.8)) for k in moods.MOODS]
    rows=[]; bad=[]
    for nm in POSES:
        if not _os.path.isfile(AS+POSES[nm]['f']+'.png'): continue      # a character that is not installed (web skill ZIP)
        for fl in (0,1):
            B=base(nm,fl); cs=CHAR_S[char_of(nm)]; row=[]
            for lab,bl,m,rx in states:
                c=pose_canvas(nm,fl,bl,m,None,rx); c=c.resize((int(c.width*cs),int(c.height*cs)),Image.BILINEAR)
                D=int(FACE_REF*K/0.62); cx,cy=AX*cs,AY*cs-0.12*D
                t=c.crop((int(cx-D/2),int(cy-D/2),int(cx+D/2),int(cy+D/2))).resize((240,240),Image.LANCZOS)
                b_=Image.new('RGBA',t.size,(16,30,80,255)); b_.alpha_composite(t)
                ImageDraw.Draw(b_).text((6,4),nm+(' m ' if fl else ' ')+lab,fill=(255,214,92))
                row.append(b_.convert('RGB'))
            rows.append(row)
            ew=POSES[nm]['eye'][0]; ne,nmn,_=B['n']
            for e in B['eyes']+B['winks']:
                if e:
                    r_=(e['box'][2]-e['box'][0])/K/ew
                    if not 0.9<=r_<=1.3: bad.append(nm+' lid %.2fx eye'%r_)
            r_=8*ne/K/ew
            if not 0.9<=r_<=1.3: bad.append(nm+' reaction eye %.2fx eye'%r_)
            for pn,pat in (('laugh',MOUTH_LAUGH),('O',MOUTH_O),('shout',MOUTH_SHOUT)):
                w_=len(pat[0])*nmn/K
                if w_>POSES[nm]['mw']*1.02: bad.append(nm+' mouth %s %.0f > mw %d'%(pn,w_,POSES[nm]['mw']))
    sheet=Image.new('RGB',(240*len(states),240*len(rows)),(0,0,0))
    for r,row in enumerate(rows):
        for c,t in enumerate(row): sheet.paste(t,(c*240,r*240))
    sheet.save(out); return sorted(set(bad))
if __name__=='__main__':
    import sys as _s
    if len(_s.argv)>1 and _s.argv[1]=='faceqa':
        _os.makedirs(SP+'frames',exist_ok=True); bad=face_qa(SP+'frames/face_qa.png')
        print(SP+'frames/face_qa.png'); print('face QA: '+('PASS' if not bad else 'FAIL\n  '+'\n  '.join(bad))); _s.exit(1 if bad else 0)
    # contact sheet: 4 poses x (closed,open,blink) + flip
    tiles=[]
    for nm in ('ibnul_point','ibnul_arms','ibnul_open','ibnul_think'):
        row=[]
        for fl,bl,m in ((0,0,0.0),(0,0,0.9),(0,1,0.3),(1,0,0.5)):
            c=pose_canvas(nm,fl,bl,m); bgc=Image.new('RGBA',c.size,(16,30,80,255)); bgc.alpha_composite(c); row.append(bgc.crop((90,0,890,720)).resize((400,360)))
        tiles.append(row)
    sheet=Image.new('RGB',(1600,1440))
    for r,row in enumerate(tiles):
        for c,t in enumerate(row): sheet.paste(t.convert('RGB'),(c*400,r*360))
    sheet.save(SP+('char_test_px.png' if PIXEL else 'char_test.png')); print(SP+('char_test_px.png' if PIXEL else 'char_test.png'))
