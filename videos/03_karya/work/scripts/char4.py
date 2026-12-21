import math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
import config as C
SP=C.WORK; AS=C.ASSETS
import layout as _L
K=_L.PRES_K                 # sprite scale on screen (layout.py: smaller so the face stays in the social safe zone)
CW,CH=1080,920               # canvas for one pose
AX,AY=540,270               # where the eye-midpoint lands on the canvas
# eye centres (L,R) / mouth centre, measured on the sprite sheets; None = eye already closed (wink)
POSES={
 'point':dict(f='bust_point',L=(108,106),R=(163,98), M=(143,138),wink=None,mouth_open=False),
 'arms': dict(f='bust_arms', L=(72,102), R=None,     M=(104,133),wink=(128,92),mouth_open=False),
 'open': dict(f='bust_open', L=None,     R=(163,96), M=(133,130),wink=(118,90),mouth_open=True),
 'think':dict(f='bust_think',L=(57,110), R=(107,108),M=(85,147), wink=None,mouth_open=False),
}
JOINTS={
 'point':[dict(c=(52,292),t=(17,150),R0=21,R1=7,k='a1',fade=True)],
 'arms': [],
 'open': [dict(c=(210,262),t=(296,186),R0=21,R1=8,k='a1',fade=True),dict(c=(243,226),t=(306,182),R0=24,R1=8,k='a2',fade=True)],
 'think':[dict(c=(72,292),t=(116,178),R0=17,R1=6,k='a1',fade=True)],
}
PAD=90
for p in POSES.values():
    pts=[p['L'] or p['wink'],p['R'] or p['wink']]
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
def _find_eye(s,pt):
    # refine the hand-measured eye centre to the centroid of the dark iris pixels in a tight window
    if pt is None: return None
    a=np.asarray(s).astype(int); x0,y0=int(pt[0]),int(pt[1])
    win=a[y0-7:y0+8,x0-11:x0+12]
    dark=(win[...,:3].sum(2)<190)&(win[...,3]>200)
    if dark.sum()<8: return (x0-13,x0+13,y0-9,y0+9)
    ys,xs=np.where(dark); cx=xs.mean()+x0-11; cy=ys.mean()+y0-7
    return (cx-13,cx+13,cy-9,cy+9)
def base(name,flip):
    k=(name,flip)
    if k in _img: return _img[k]
    P=POSES[name]; s=Image.open(AS+P['f']+'.png').convert('RGBA'); w,h=s.size
    s=_clean(s)
    skin=_skin(s,P['A'][0],P['A'][1]-34)
    def fx(pt): return None if pt is None else ((w-pt[0]) if flip else pt[0],pt[1])
    A=fx(P['A']); L=fx(P['L']); R=fx(P['R']); M=fx(P['M'])
    if flip: s=s.transpose(Image.FLIP_LEFT_RIGHT)
    eyes=[]
    for e in (L,R):
        bb=_find_eye(s,e)
        if bb is None: eyes.append(None); continue
        x0,x1,y0,y1=bb
        sk=_skin(s,(x0+x1)/2,y1+9)           # local cheek colour just under the eye
        if sum(abs(sk[i]-skin[i]) for i in range(3))>60: sk=skin
        eyes.append(dict(box=(x0*K,y0*K,x1*K,y1*K),skin=sk))
    S=s.resize((int(w*K),int(h*K)),Image.LANCZOS)
    sc=lambda pt: None if pt is None else (pt[0]*K,pt[1]*K)
    js=[]
    for j in JOINTS[name]:
        cx_,cy_=j['c']; tx_,ty_=j['t']
        if flip: cx_=w-cx_; tx_=w-tx_
        js.append(dict(c=(cx_*K+PAD,cy_*K+PAD),t=(tx_*K+PAD,ty_*K+PAD),R0=j['R0']*K,R1=j['R1']*K,k=j['k'],fade=j.get('fade',False)))
    out=dict(img=S,A=sc(A),eyes=eyes,M=sc(M),skin=skin,open=P['mouth_open'],joints=js,flip=flip,name=name)
    _img[k]=out; return out
def _face(S,B,blink,mouth):
    """draw blink + mouth overlays on a copy of the sprite (pixel-art flat shapes)"""
    im=S.copy(); d=ImageDraw.Draw(im); sk=B['skin']+(255,); dark=(40,22,20,255)
    if blink>0.05:
        for e in B['eyes']:
            if e is None: continue
            x0,y0,x1,y1=e['box']; cy=(y0+y1)/2
            h=(y1-y0)/2*(0.55+0.45*blink)
            d.ellipse((x0,cy-h+1.5*K,x1,cy+h+1.5*K),fill=e['skin']+(255,))
            ly=cy+h*0.35+1.5*K
            d.line((x0+2*K,ly,x1-2*K,ly+0.8*K),fill=dark,width=max(2,int(2.0*K)))
    mx,my=B['M']
    if B['open']:
        if mouth>0.28:
            hh=int((6+9*mouth)*K); ww=int((14+2*mouth)*K)
            d.ellipse((mx-ww-2*K,my-hh*0.55,mx+ww+2*K,my+hh*0.8),fill=dark)
            d.ellipse((mx-ww*0.62,my+hh*0.05,mx+ww*0.62,my+hh*0.72),fill=(196,98,92,255))
    elif mouth>0.12:
        hh=int((3+11*mouth)*K); ww=int((10+2.5*mouth)*K)
        d.ellipse((mx-ww,my-hh*0.35,mx+ww,my+hh*0.65),fill=dark)
        d.ellipse((mx-ww*0.62,my+hh*0.02,mx+ww*0.62,my+hh*0.6),fill=(196,98,92,255))
    return im
def _sm(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def _warp(arr,j,theta):
    """bend an arm: rotate pixels about the elbow/wrist by theta*weight (weight 1 on the limb, 0 on the body)"""
    if abs(theta)<0.05: return arr
    H_,W_=arr.shape[:2]; cx,cy=j['c']; tx,ty=j['t']; L=math.hypot(tx-cx,ty-cy); tvx,tvy=(tx-cx)/L,(ty-cy)/L
    rad=L+j['R0']+j['R1']*3.0; x0=int(max(0,cx-rad)); x1=int(min(W_,cx+rad)); y0=int(max(0,cy-rad)); y1=int(min(H_,cy+rad))
    ys,xs=np.mgrid[y0:y1,x0:x1].astype(np.float32); rx=xs-cx; ry=ys-cy
    s_=(rx*tvx+ry*tvy)/L; d_=np.abs(rx*tvy-ry*tvx)
    w=_sm((s_-0.06)/0.40)
    if j['fade']: w=w*(1-_sm((s_-1.0)/0.12))
    w=w*np.exp(-(np.maximum(0,d_-j['R0'])/j['R1'])**2)
    ang=(theta*math.pi/180)*w; ca=np.cos(-ang); sa=np.sin(-ang)
    mx=(cx+ca*rx-sa*ry).astype(np.float32); my=(cy+sa*rx+ca*ry).astype(np.float32)
    roi=cv2.remap(arr,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    out=arr.copy(); out[y0:y1,x0:x1]=roi; return out
def _shrug(arr,lift):
    if abs(lift)<0.2: return arr
    H_,W_=arr.shape[:2]; ys=np.arange(H_,dtype=np.float32)[:,None]*np.ones((1,W_),np.float32); xs=np.ones((H_,1),np.float32)*np.arange(W_,dtype=np.float32)[None,:]
    top=PAD+180*K; bot=PAD+285*K
    w=_sm((ys-top)/(30*K))*(1-_sm((ys-(bot-40*K))/(60*K)))
    my=(ys+lift*w).astype(np.float32)
    return cv2.remap(arr,xs,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
def _nod(arr,B,dip,tilt):
    """move the head only: rotate it by `tilt` degrees about the neck and dip it `dip` px; the body stays put.
    Weight 1 above the chin, fading to 0 over 24 sprite px at the neck."""
    if abs(dip)<0.3 and abs(tilt)<0.1: return arr
    H_,W_=arr.shape[:2]; px=B['A'][0]+PAD; neck=B['M'][1]+26*K+PAD
    ys,xs=np.mgrid[0:H_,0:W_].astype(np.float32)
    w=1-_sm((ys-(neck-12*K))/(24*K))
    ang=np.deg2rad(tilt)*w; ca=np.cos(ang); sa=np.sin(ang); rx=xs-px; ry=ys-neck
    mx=(px+ca*rx-sa*ry).astype(np.float32); my=(neck+sa*rx+ca*ry-dip*w).astype(np.float32)
    return cv2.remap(arr,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
def pose_canvas(name,flip,blink,mouth,gest=None):
    B=base(name,flip); im=_face(B['img'],B,blink,mouth); gest=gest or {}
    pad=Image.new('RGBA',(im.width+2*PAD,im.height+2*PAD),(0,0,0,0)); pad.alpha_composite(im,(PAD,PAD))
    a=np.asarray(pad).copy(); al=a[...,3:4].astype(np.uint16)
    a[...,:3]=(a[...,:3].astype(np.uint16)*al//255).astype(np.uint8)          # premultiply
    sgn=-1 if B['flip'] else 1
    for j in B['joints']:
        a=_warp(a,j,sgn*gest.get(j['k'],0.0))
    if name=='arms': a=_shrug(a,gest.get('lift',0.0)*K)
    a=_nod(a,B,gest.get('nod',0.0)*K,sgn*gest.get('tilt',0.0))
    al=a[...,3:4].astype(np.float32); rgb=a[...,:3].astype(np.float32)*255/np.maximum(al,1)
    a[...,:3]=np.clip(rgb,0,255).astype(np.uint8)
    out=Image.fromarray(a,'RGBA')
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
def mouth_at(env,g):
    """visemes on twos: 4 mouth shapes, updated every 2 frames (15 per second) like hand-made pixel animation"""
    v=envf(env,math.floor(g*15)/15)
    for th,m in MOUTH_LEVELS:
        if v<th: return m
    return 0.9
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
    T=2*math.pi; idle=lambda f,ph=0.0: math.sin(T*f*g+ph)
    out={'nod':3.2*ac+0.8*ev,'tilt':1.6*ac*idle(0.31)+0.9*idle(0.17,1.0)}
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
def render_presenter(g,cues,env,cx,anchor_y,rise_t=0.0,rise_dur=0.8):
    """cues: [(t,pose,flip),...] sorted; returns (RGBA layer, x, y) placed so the eye-anchor sits at (cx,anchor_y)."""
    i=0
    for j,(t,_,_) in enumerate(cues):
        if g>=t: i=j
    t0,pose,flip=cues[i]; m=mouth_at(env,g); bl=blink_at(g,cues=cues)
    cur=pose_canvas(pose,flip,bl,m,gesture(pose,g-t0,g,env))
    dt=g-t0; pop=0.0; ant=0.0
    # no crossfade (it ghosts pixel art): the body dips for 0.09 s before a swap, the swap is a clean cut hidden
    # by a blink, then it springs up past its rest height and settles
    if i+1<len(cues) and 0<cues[i+1][0]-g<0.09: ant=_sm((0.09-(cues[i+1][0]-g))/0.09)
    if dt<0.45 and i>0: pop=math.sin(min(dt/0.45,1)*math.pi)*(1-min(dt/0.45,1))*0.9
    br=1+0.010*math.sin(g*2*math.pi/(3.4 if envf(env,g)>0.08 else 4.6)); sway=1.1*math.sin(g*0.9)+0.5*math.sin(g*2.1)
    bob=-envf(env,g)*7-abs(math.sin(g*2.2))*2.0+ant*10*K/2.4
    sx=br*(1+0.045*pop+0.02*ant); sy=br*(1-0.05*pop-0.035*ant)
    lw,lh=cur.size
    if abs(sx-1)>0.002 or abs(sy-1)>0.002:
        cur=cur.resize((int(lw*sx),int(lh*sy)),Image.BILINEAR)
    cur=cur.rotate(sway*0.8,Image.BICUBIC,expand=False,center=(cur.width/2,cur.height*0.95))
    ax,ay=AX*sx,AY*sy
    e=min(1,max(0,(g-rise_t)/rise_dur)); e=1-(1-e)**3
    off=(1-e)*420
    return cur,int(cx-ax),int(anchor_y-ay+bob+off)
if __name__=='__main__':
    # contact sheet: 4 poses x (closed,open,blink) + flip
    tiles=[]
    for nm in ('point','arms','open','think'):
        row=[]
        for fl,bl,m in ((0,0,0.0),(0,0,0.9),(0,1,0.3),(1,0,0.5)):
            c=pose_canvas(nm,fl,bl,m); bgc=Image.new('RGBA',c.size,(16,30,80,255)); bgc.alpha_composite(c); row.append(bgc.crop((90,0,890,720)).resize((400,360)))
        tiles.append(row)
    sheet=Image.new('RGB',(1600,1440))
    for r,row in enumerate(tiles):
        for c,t in enumerate(row): sheet.paste(t.convert('RGB'),(c*400,r*360))
    sheet.save(SP+'char_test.png')
