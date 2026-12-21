import sys, os, math, subprocess, json, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from kit_motion import *
import kit_base as V2
import mapl, char4
import layout as LY
import privacy as PRIV
import props as PR
WHITE=(255,255,255); YEL=(255,206,40); SOFT=(196,208,240); NAVY=(10,18,52)
BD4='build/'
CUE_LOG={}                       # (t0, kind) -> gain_db: sound cues registered by the helpers as elements appear
def cue(t0,kind,gain=0):
    k=(round(float(t0),3),kind); CUE_LOG[k]=max(gain,CUE_LOG.get(k,-99))
# ------------------------------------------------------------------ logo (white version for dark backgrounds)
def recolor_white(img):
    a=np.asarray(img).astype(np.float32); r=a[...,0]
    w=np.clip((150-r)/100,0,1)[...,None]
    a[...,:3]=a[...,:3]*(1-w)+255*w
    return Image.fromarray(a.astype(np.uint8),'RGBA')
LOGO_W=recolor_white(LOGO); MARK_W=recolor_white(MARK)
def mk_lockup_w(h):
    mk=MARK_W.resize((int(MARK_W.width*h/MARK_W.height),h),Image.LANCZOS)
    tw_=recolor_white(TXTL); th=int(h*0.46); tx=tw_.resize((int(tw_.width*th/tw_.height),th),Image.LANCZOS)
    l=Image.new('RGBA',(mk.width+16+tx.width,h),(0,0,0,0)); l.paste(mk,(0,0),mk); l.paste(tx,(mk.width+16,(h-th)//2),tx); return l
LOCK_W=mk_lockup_w(46)
_LW={}
def logo_w(im,cx,top,hgt,g,t0,shine=None):
    p=eoe((g-t0)/1.0)
    if p<=0: return
    if hgt not in _LW: _LW[hgt]=LOGO_W.resize((int(LOGO_W.width*hgt/LOGO_W.height),hgt),Image.LANCZOS)
    l=_LW[hgt]; s=0.86+0.14*eb((g-t0)/0.9); w=max(1,int(l.width*s)); h=max(1,int(l.height*s))
    r=l.resize((w,h),Image.BILINEAR) if abs(s-1)>0.01 else l
    w,h=r.size; x=int(cx-w/2); y=int(top+(hgt-h)/2); pa(im,r,x,y,cl(p*2))
    if shine and shine[0]<=g<=shine[0]+shine[1]:
        q=(g-shine[0])/shine[1]; a=np.asarray(r)[...,3].astype(np.float32)/255
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u=(xx+yy*0.5)/(w+h*0.5); c=q*1.5-0.25
        band=np.clip(1-np.abs(u-c)/0.09,0,1)**1.5
        sh=Image.new('RGBA',(w,h),(255,236,170,0)); sh.putalpha(Image.fromarray((band*a*0.9*255).astype(np.uint8))); im.paste(sh,(x,y),sh)
# ------------------------------------------------------------------ backgrounds
def _grad(stops):
    t=np.linspace(0,1,H,dtype=np.float32)[:,None,None]; out=np.zeros((H,1,3),np.float32)
    for (p0,c0),(p1,c1) in zip(stops[:-1],stops[1:]):
        m=((t>=p0)&(t<=p1)); u=np.clip((t-p0)/(p1-p0),0,1)
        out=np.where(m,np.array(c0,np.float32)*(1-u)+np.array(c1,np.float32)*u,out)
    return out*np.ones((1,W,1),np.float32)
NAVY_BG=_grad([(0,(8,15,44)),(0.5,(15,27,72)),(1,(9,16,46))])
SUN_BG=_grad([(0,(20,30,88)),(0.42,(92,52,122)),(0.74,(214,110,92)),(1,(252,176,76))])
_dots=np.zeros((H,W),np.float32)
for x in range(27,W,54):
    for y in range(27,H,54): _dots[y-1:y+2,x-1:x+2]=1
NAVY_BG=NAVY_BG+_dots[...,None]*9
def bg4(g,mode):
    base=NAVY_BG if mode=='navy' else SUN_BG
    a=base.copy()
    if mode=='sun':
        for (x0,sp,sz,ph,col) in PARTS:
            y=H+60-((g*sp+ph*(H+120))%(H+120)); x=x0*W+30*math.sin(g*0.4+ph*6)
            pr=psprite(sz,(255,226,160)); xx,yy=int(x-sz/2),int(y-sz/2)
            x0_,y0_=max(0,xx),max(0,yy); x1_,y1_=min(W,xx+pr.width),min(H,yy+pr.height)
            if x1_>x0_ and y1_>y0_:
                sub_=np.asarray(pr)[y0_-yy:y1_-yy,x0_-xx:x1_-xx].astype(np.float32); al=sub_[...,3:4]/255*0.7
                a[y0_:y1_,x0_:x1_]=a[y0_:y1_,x0_:x1_]*(1-al)+sub_[...,:3]*al
    return Image.fromarray(a.clip(0,255).astype(np.uint8))
# ---- depth (Tuan, after 11): soft shadows under cards, chips, bubbles and the phone; rim light and a drop shadow
# on the characters; foreground bokeh at the edges that moves faster than the camera drift (parallax).
SHADOW=(4,10,34)
def pa_sh(im,l,x,y,al=1.0,dy=10,blur=12,op=0.38):
    """pa() with a soft drop shadow from the layer's alpha (blurred at 1/2 size: cheap for big layers)"""
    if al<=0.01: return
    a=np.asarray(l.getchannel('A')); pad=blur*2
    sm=cv2.resize(np.pad(a,pad),None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA)
    sm=cv2.GaussianBlur(sm,(0,0),blur/2); sh=cv2.resize(sm,(a.shape[1]+2*pad,a.shape[0]+2*pad),interpolation=cv2.INTER_LINEAR)
    L=Image.new('RGBA',(sh.shape[1],sh.shape[0]),SHADOW+(0,)); L.putalpha(Image.fromarray((sh*op*al).astype(np.uint8)))
    im.paste(L,(int(x)-pad,int(y)-pad+dy),L)
    pa(im,l,x,y,al)
def depth_char(layer,sun):
    """rim light from the top left on the character's edge (inside its outline) and a soft shadow behind it"""
    a=np.asarray(layer).astype(np.float32); al=a[...,3]/255.0
    sh=np.zeros_like(al); sh[9:,7:]=al[:-9,:-7]                 # the light comes from the top left: the edge
    rim=np.clip(al-sh,0,1)                                      # facing it is where the shifted copy is empty
    rim=cv2.GaussianBlur(rim,(0,0),2.2)*al
    col=np.float32((255,232,180) if sun else (170,205,255))
    a[...,:3]=a[...,:3]*(1-rim[...,None]*0.5)+col*rim[...,None]*0.5
    sd=np.zeros_like(al); sd[14:,18:]=al[:-14,:-18]
    sd=cv2.GaussianBlur(cv2.resize(sd,None,fx=0.25,fy=0.25,interpolation=cv2.INTER_AREA),(0,0),4)
    sd=cv2.resize(sd,(al.shape[1],al.shape[0]),interpolation=cv2.INTER_LINEAR)*0.42*(1-al)
    out=np.zeros_like(a); out[...,:3]=np.float32(SHADOW)
    tot=al+sd*(1-al)                                            # shadow under the character (premultiplied 'over')
    out[...,:3]=(a[...,:3]*al[...,None]+np.float32(SHADOW)*(sd*(1-al))[...,None])/np.maximum(tot,1e-4)[...,None]
    out[...,3]=tot*255
    return Image.fromarray(out.clip(0,255).astype(np.uint8),'RGBA')
_BOK=[(0.03,0.22,62,0.0),(0.95,0.35,48,0.37),(0.06,0.62,40,0.71),(0.97,0.8,70,0.15),(0.02,0.9,34,0.52),(0.94,0.12,30,0.86)]
_BOKS={}
def fg_bokeh(im,g):
    """few big soft light dots at the left/right edges (outside the text and caption columns), floating up slowly;
    they spread with the camera drift x 3 (closer to the lens than the scene): parallax"""
    if any(a-0.3<=g<=b+0.3 for a,b in CALM): return              # the serious moment stays clean
    dz=(drift_scale(g)*(1+word_punch(g))-1)*3.0
    for x0,y0,r,ph in _BOK:
        if r not in _BOKS: _BOKS[r]=blob(r*2,(200,220,255),0.16)
        b=_BOKS[r]; x=x0*W+(x0*W-W/2)*dz; y=((y0*H-g*14-ph*400)%(H+200))-100+(y0*H-H/2)*dz*0.5
        if 64<x<W-64: continue                                  # keep off the content columns
        pa(im,b,int(x-b.width/2),int(y-b.height/2),0.8+0.2*math.sin(g*0.7+ph*6))
def prop(im,kind,cx,cy,w,g,t0,t1=None,bob=True,lights=None,sfx='pop',**kw):
    """an illustrated prop (props.py) pops in at t0 (overshoot), idles with a small bob, drops away at t1.
    lights: None, or a period in s: the light bar alternates red/blue (ambulance, firetruck, siren)"""
    if g<t0 or (t1 is not None and g>t1+0.3): return
    if sfx: cue(t0,sfx)
    p=eb((g-t0)/0.5); q=1.0 if t1 is None or g<t1 else 1-eoe((g-t1)/0.3)
    if lights: kw['lights']=1+int((g-t0)/lights)%2
    l=PR.get(kind,w,**kw); s_=cl(p,0.05,1.12)*q
    r=l.resize((max(1,int(l.width*s_)),max(1,int(l.height*s_))),Image.BILINEAR) if abs(s_-1)>0.01 else l
    by=3*math.sin((g-t0)*2.4) if bob else 0.0
    LY.note('prop',kind,(cx-l.width/2,cy-l.height/2,cx+l.width/2,cy+l.height/2),g)
    pa_sh(im,r,int(cx-r.width/2),int(cy-r.height/2+by+(1-q)*120),cl(p*3)*q,dy=10,blur=10,op=0.35)
_KEC=None
def kec(kid):
    """kecamatan of Kabupaten Sambas from work/geo/kecamatan_sambas.json|geojson (SambasKu data repo, CC BY-SA 4.0):
    dict(name, lat, lng, rings=[[(lng,lat),...],...])"""
    global _KEC
    if _KEC is None:
        js=json.load(open(SP+'geo/kecamatan_sambas.json'))['kecamatan']; gf=SP+'geo/kecamatan_sambas.geojson'
        gj=json.load(open(gf)) if os.path.exists(gf) else {'features':[]}     # without it: pins only, no area
        _KEC={k['id']:dict(name=k['name'],lat=k['lat'],lng=k['lng'],rings=[]) for k in js}
        for f in gj['features']:
            gm=f['geometry']; polys=gm['coordinates'] if gm['type']=='MultiPolygon' else [gm['coordinates']]
            if f['properties']['id'] in _KEC: _KEC[f['properties']['id']]['rings']=[[tuple(p) for p in poly[0]] for poly in polys]
    return _KEC[kid]
def kec_pin(im,g,kid,t0,col=(232,58,58),label=True,w=70,hl=True):
    """pin on a kecamatan centroid over the map camera (proj), its area lit softly. label: True = name under the pin,
    'l' / 'r' = beside it (pins close together: Pemangkat, Semparuk, Tebas), False = none"""
    if g<t0: return
    k=kec(kid); p=eb((g-t0)/0.45)
    if hl:
        L=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(L)
        for ring in k['rings']:
            d.polygon([proj(g,lo,la) for lo,la in ring],fill=col+(int(70*cl(p)),),outline=col+(int(220*cl(p)),))
        im.paste(L,(0,0),L)
    x,y=proj(g,k['lng'],k['lat'])
    l=PR.get('pin',w,col=col); s_=cl(p,0.05,1.15)
    r=l.resize((max(1,int(l.width*s_)),max(1,int(l.height*s_))),Image.BILINEAR)
    pa_sh(im,r,int(x-r.width/2),int(y-r.height+(1-cl(p))*-40),cl(p*3),dy=6,blur=6,op=0.4)
    if label and p>0.5:
        lx,anc=(x,'c') if label is True else ((x-w*0.6,'r') if label=='l' else (x+w*0.6,'l'))
        T(im,k['name'],lx,y+8 if label is True else y-w*0.95,30,WHITE,'Bold',cl((p-0.5)*3),0,anc)
        tw_=tw(k['name'],30); x0_=lx-tw_/2 if anc=='c' else (lx-tw_ if anc=='r' else lx); ly_=y+8 if label is True else y-w*0.95
        LY.note('label',k['name'],(x0_,ly_,x0_+tw_,ly_+40),g)
    cue(t0,'pop')
# ---- calm emergency card (Tuan, after 11): the one serious moment of an episode. High contrast, readable in one
# second, no bounce, no joke SFX, no bokeh; the scene behind dims. CALM=[(t0,t1)] also switches fg_bokeh off.
CALM=[]
_EC={}
def emergency_card(im,g,t0,t1,number='119',title='Darurat medis',lines=('Telepon dulu, gratis','dari HP mana saja'),
                   y0=560):
    """white card x 200..880 (inside the button column), y from y0, ends above the caption band"""
    if not (t0<=g<=t1+0.35): return
    a_=min(eoe((g-t0)/0.35),1.0 if g<=t1 else 1-eoe((g-t1)/0.35))
    sc=Image.new('RGBA',(W,H),(4,8,24,int(150*a_))); im.paste(sc,(0,0),sc)         # dim the scene behind
    k=(number,title,lines)
    if k not in _EC:
        w,h=680,480; S=2; L=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); d=ImageDraw.Draw(L)
        d.rounded_rectangle((0,0,w*S-1,h*S-1),radius=36*S,fill=(255,255,255,255))
        d.rounded_rectangle((0,0,w*S-1,92*S),radius=36*S,fill=(206,40,40,255)); d.rectangle((0,56*S,w*S-1,92*S),fill=(206,40,40,255))
        L=L.resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(L)
        cr=PR.get('cross',64); L.alpha_composite(cr,(26,14))
        d.text((108,46),title,font=_fit(title,40,w-140),fill=WHITE,anchor='lm')
        ph=PR.get('phone',150,col=(206,40,40)); L.alpha_composite(ph,(44,140))
        d.text((228,215),number,font=font(170,'Bold'),fill=(206,40,40),anchor='lm')
        for i,ln in enumerate(lines): d.text((w//2,350+i*52),ln,font=_fit(ln,40,w-60,'Medium'),fill=(20,24,40),anchor='mm')
        _EC[k]=L
    L=_EC[k]; x=200; y=int(y0+(1-a_)*28)
    LY.note('card','emergency '+number,(x,y0,x+L.width,y0+L.height),g)
    pa_sh(im,L,x,y,a_,dy=14,blur=18,op=0.45)
_SG={}
def siren_glow(im,g,t0,t1,period=0.25,amp=0.55):
    """emergency light: red and blue glows alternate at the left and right screen edges (stays off the content
    columns: the glow centre is outside the frame)"""
    if not (t0<=g<=t1): return
    fade=min(1.0,(g-t0)/0.2,(t1-g)/0.25); on=int((g-t0)/period)%2
    for side,col in ((0,(235,50,50)),(1,(60,120,255))):
        k=(side,col)
        if k not in _SG: _SG[k]=blob(1100,col,1.0)
        b=_SG[k]; lit=(on==side)
        a_=amp*fade*(1.0 if lit else 0.18)
        pa(im,b,(-b.width//2-120) if side==0 else (W-b.width//2+120),H//2-b.height//2-260,a_)
# ------------------------------------------------------------------ camera over the map (lon,lat,scale,screen-y of centre)
# Region framed around the focal point LY.FOCUS (y 845); Sambas at scale ~560 fills the content zone (about y 530 to 1160).
PROV=(111.44,-0.49); SAM=(109.35,1.52)
def camera(g):
    ks=CAMK
    if g<=ks[0][0]: return ks[0][1:]
    for a,b in zip(ks[:-1],ks[1:]):
        if a[0]<=g<=b[0]:
            u=eio3((g-a[0])/(b[0]-a[0])) if b[0]-a[0]>0 else 1
            sc=math.exp(math.log(a[3])*(1-u)+math.log(b[3])*u)
            return (a[1]+(b[1]-a[1])*u,a[2]+(b[2]-a[2])*u,sc,a[4]+(b[4]-a[4])*u)
    return ks[-1][1:]
def proj(g,lon,lat):
    cx,cy,sc,oy=camera(g); return (W/2+(lon-cx)*sc, oy-(lat-cy)*sc)
_sc=np.zeros((H,1,1),np.float32); _y=np.arange(H,dtype=np.float32)
_sc[:,0,0]=np.clip(1-_y/float(LY.CONTENT_TOP+160),0,1)**1.6*0.82   # keeps the headline block readable over the gold map
SCRIM=_sc
def comp_map(im,g,ma=1.0,glow=1.0,hl=None):
    if ma<=0.01: return im
    cx,cy,sc,oy=camera(g)
    m=mapl.render(cx,cy,sc,oy=oy,glow=glow,sambas_pulse=0.5+0.5*math.sin(g*2.2),hl=hl)
    a=np.asarray(m).astype(np.float32); al=a[...,3:4]/255*ma
    out=np.asarray(im).astype(np.float32)*(1-al)+a[...,:3]*ma
    if ma>0.6:
        out=out*(1-SCRIM)+np.array(NAVY,np.float32)*SCRIM
    return Image.fromarray(out.clip(0,255).astype(np.uint8))
# ------------------------------------------------------------------ UI pieces
_YC={}
def ychip_layer(txt,sz,fill=YEL,tc=INK,pad=0.55):
    k=(txt,sz,fill,tc)
    if k not in _YC:
        f=font(sz,'Bold'); w=int(f.getlength(txt))+int(sz*pad*2)+8; h=int(sz*1.55); S=3
        l=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); d=ImageDraw.Draw(l)
        d.rounded_rectangle((0,0,w*S-1,h*S-1),radius=int(h*S*0.28),fill=fill+(255,))
        l=l.resize((w,h),Image.LANCZOS); ImageDraw.Draw(l).text((w//2,h//2+1),txt,font=f,fill=tc,anchor='mm'); _YC[k]=l
    return _YC[k]
def ychip(im,txt,cx,y,g,t0,sz=64,fill=YEL,tc=INK,sfxg=0):
    if g>=t0: cue(t0,'pop',sfxg)
    p=eb((g-t0)/0.5)
    if g<t0: return
    l=ychip_layer(txt,sz,fill,tc); LY.note('chip',txt,(cx-l.width/2,y,cx+l.width/2,y+l.height),g); s=max(0.05,0.55+0.45*p); w=max(1,int(l.width*s)); h=max(1,int(l.height*s))
    r=l.resize((w,h),Image.BILINEAR) if abs(s-1)>0.01 else l
    pa_sh(im,r,int(cx-w/2),int(y+(l.height-h)/2),cl(p*2.5),dy=8,blur=10,op=0.32)
def chip_seq(im,items,cx,y,g,sz=64,cols=None):
    cur=None
    for i,(t0,txt) in enumerate(items):
        if g>=t0: cur=(i,t0,txt)
    if cur: i,t0,txt=cur; ychip(im,txt,cx,y,g,t0,sz,*(cols[i%len(cols)] if cols else (YEL,INK)),sfxg=0 if i==0 else -3)
_GL={}
def glass(w,h,rad=34,fill=(14,26,72,226),line=(96,130,225,230)):
    k=(w,h,rad,fill,line)
    if k not in _GL:
        S=3; l=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); d=ImageDraw.Draw(l)
        d.rounded_rectangle((0,0,w*S-1,h*S-1),radius=rad*S,fill=fill,outline=line,width=2*S); _GL[k]=l.resize((w,h),Image.LANCZOS)
    return _GL[k]
def header(im,n,title,g,t0):
    p=eoe((g-t0)/0.6)
    if p<=0: return
    f=font(28,'Bold'); h=LY.HEADER_H; w=int(f.getlength(title))+h+40
    Lr=glass(w,h,h//2,(8,16,48,232),(255,206,40,255)).copy(); d=ImageDraw.Draw(Lr)
    d.ellipse((8,8,h-8,h-8),fill=YEL); d.text((h//2,h//2+1),f'{n:02d}',font=font(24,'Bold'),fill=INK,anchor='mm')
    d.text((h+12,h//2+1),title,font=f,fill=WHITE,anchor='lm')
    LY.note('header',title,(LY.SAFE_LEFT,LY.TOP_ROW,LY.SAFE_LEFT+w,LY.TOP_ROW+h),g)
    pa(im,Lr,int(LY.SAFE_LEFT-(1-p)*(w+80)),LY.TOP_ROW,cl(p*2))
def lockw(im,g,t0):
    p=eoe((g-t0)/0.6)
    if p>0: pa(im,LOCK_W,LY.SAFE_RIGHT-LOCK_W.width,LY.TOP_ROW+(LY.HEADER_H-LOCK_W.height)//2+int((1-p)*-40),cl(p*2))
def htxt(im,txt,cx,y,sz,g,t0,col=WHITE,wt='Bold',anc='c',dur=0.75):
    if g>=t0:
        f=font(sz,wt); w=f.getlength(txt); bb=f.getbbox(txt); x0=cx-w/2 if anc=='c' else (cx if anc=='l' else cx-w)
        LY.note('text',txt,(x0,y+bb[1],x0+w,y+bb[3]),g)
    rise(im,txt,cx,y,sz,col,wt,g,t0,dur,anc)
def _pin_sprite():
    S=4; w,h=80,112; l=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); d=ImageDraw.Draw(l)
    d.ellipse((6*S,4*S,74*S,72*S),fill=(255,255,255,255)); d.polygon([(14*S,56*S),(66*S,56*S),(40*S,108*S)],fill=(255,255,255,255))
    d.ellipse((12*S,10*S,68*S,66*S),fill=(226,70,60,255)); d.polygon([(18*S,56*S),(62*S,56*S),(40*S,96*S)],fill=(226,70,60,255))
    d.ellipse((28*S,26*S,52*S,50*S),fill=(255,255,255,255)); return l.resize((w,h),Image.LANCZOS)
PIN=_pin_sprite()
def pin(im,x,y,g,t0,scale=1.0,pulse=True):
    p=eb((g-t0)/0.6)
    if g<t0: return
    if pulse:
        d=ImageDraw.Draw(im,'RGBA')
        for k in range(2):
            u=((g-t0)*0.7+k*0.5)%1; r=int(18+60*u); d.ellipse((x-r,y-r*0.45,x+r,y+r*0.45),outline=(255,255,255,int(210*(1-u))),width=4)
    pr=PIN.resize((int(PIN.width*scale),int(PIN.height*scale)),Image.LANCZOS)
    off=int((1-cl(p))*-260*scale)
    pa(im,pr,int(x-pr.width/2),int(y-pr.height+off),cl(p*3))
def label(im,txt,x,y,g,t0,anc='l',sz=32,fill=(255,255,255),tc=INK):
    if g>=t0: cue(t0,'blip')
    p=eoe((g-t0)/0.45)
    if p<=0: return
    f=font(sz,'Bold'); w=int(f.getlength(txt))+int(sz*1.6); h=int(sz*1.75)
    L=Image.new('RGBA',(w,h),(0,0,0,0)); S=3; big=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); ImageDraw.Draw(big).rounded_rectangle((0,0,w*S-1,h*S-1),radius=h*S//2,fill=fill+(255,)); L=big.resize((w,h),Image.LANCZOS)
    ImageDraw.Draw(L).text((w//2,h//2+1),txt,font=f,fill=tc,anchor='mm')
    xx=x if anc=='l' else (x-w if anc=='r' else x-w//2)
    LY.note('label',txt,(xx,y-h//2,xx+w,y+h//2),g)
    pa(im,L,int(xx+(1-p)*(24 if anc=='l' else -24)),int(y-h//2),cl(p*2.2))
def tickpill(im,txt,x,y,g,t0,w=None,sz=32,icon=None):
    p=eb((g-t0)/0.5)
    if g<t0: return
    f=font(sz,'Bold'); ww=w or int(f.getlength(txt))+int(sz*3.2); h=int(sz*2.2)
    L=glass(ww,h,h//2).copy(); d=ImageDraw.Draw(L); r=int(h*0.32)
    d.ellipse((h//2-r,h//2-r,h//2+r,h//2+r),fill=YEL)
    d.line((h//2-r*0.5,h//2,h//2-r*0.1,h//2+r*0.45),fill=INK,width=max(3,sz//8)); d.line((h//2-r*0.1,h//2+r*0.45,h//2+r*0.55,h//2-r*0.4),fill=INK,width=max(3,sz//8))
    d.text((h+4,h//2+1),txt,font=f,fill=WHITE,anchor='lm')
    LY.note('pill',txt,(x,y,x+ww,y+h),g)
    pa(im,L,int(x+(1-cl(p))*-120),int(y),cl(p*2))
    return ww
def dotted(im,a,b,g,t0,dur=0.8,col=(255,214,70),cnt=4,w=6,flow=0.5):
    p=eoe((g-t0)/dur)
    if p<=0: return
    d=ImageDraw.Draw(im,'RGBA'); L=math.hypot(b[0]-a[0],b[1]-a[1]); n=int(L/26)
    for i in range(n):
        u=i/max(1,n)
        if u<=p:
            x=a[0]+(b[0]-a[0])*u; y=a[1]+(b[1]-a[1])*u; d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=col+(190,))
    if p>0.99:
        for k in range(cnt):
            u=((g*flow)+k/cnt)%1; x=a[0]+(b[0]-a[0])*u; y=a[1]+(b[1]-a[1])*u
            d.ellipse((x-12,y-12,x+12,y+12),fill=col+(70,)); d.ellipse((x-7,y-7,x+7,y+7),fill=col+(255,))
def node(im,cx,cy,r,g,t0,kind,txt=None,ring=YEL):
    p=eb((g-t0)/0.6)
    if g<t0: return
    rr=int(r*cl(p,0.02,1.15)); d=ImageDraw.Draw(im,'RGBA')
    d.ellipse((cx-rr-8,cy-rr-8,cx+rr+8,cy+rr+8),fill=(255,206,40,40))
    d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=(14,26,72,255),outline=ring+(255,),width=6)
    if p>0.7:
        u=r*0.5
        if kind=='info':
            d.ellipse((cx-8,cy-u-6,cx+8,cy-u+10),fill=WHITE); d.rounded_rectangle((cx-7,cy-u*0.35,cx+7,cy+u),radius=6,fill=WHITE)
        elif kind=='star':
            pts=[]
            for i in range(10):
                a=-math.pi/2+i*math.pi/5; rr2=u*1.1 if i%2==0 else u*0.45; pts.append((cx+rr2*math.cos(a),cy+rr2*math.sin(a)+2))
            d.polygon(pts,fill=YEL)
        elif kind=='pin':
            pr=PIN.resize((int(PIN.width*r/62),int(PIN.height*r/62)),Image.LANCZOS); pa(im,pr,int(cx-pr.width/2),int(cy-pr.height*0.62))
    if txt and p>0.6: label(im,txt,cx,cy+r+34,g,t0+0.3,'c',30)
def avatar(im,cx,cy,r,g,t0,key,txt=None):
    p=eb((g-t0)/0.6)
    if g<t0: return
    rr=int(r*cl(p,0.02,1.12)); hd=spr(key,max(4,2*rr-14))
    m=Image.new('L',(2*rr,2*rr),0); ImageDraw.Draw(m).ellipse((0,0,2*rr-1,2*rr-1),fill=255)
    circ=Image.new('RGB',(2*rr,2*rr),(205,222,255)); circ.paste(hd,((2*rr-hd.width)//2,2*rr-hd.height-2),hd); im.paste(circ,(cx-rr,cy-rr),m)
    ImageDraw.Draw(im).ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline=YEL,width=7)
    if txt and p>0.6: label(im,txt,cx,cy+r+36,g,t0+0.3,'c',30)
def bubble(im,x,y,g,t0,w=150,h=78,tail=1):
    p=eb((g-t0)/0.5)
    if g<t0: return
    s=cl(p,0.05,1.1); S=3; L=Image.new('RGBA',(w*S,(h+24)*S),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((0,0,w*S-1,h*S-1),radius=h*S//2,fill=(255,255,255,255))
    d.polygon([((w*0.3 if tail>0 else w*0.7)*S,(h-4)*S),((w*0.3 if tail>0 else w*0.7)*S+34*S*tail,(h-4)*S),((w*0.3 if tail>0 else w*0.7)*S,(h+22)*S)],fill=(255,255,255,255))
    L=L.resize((w,h+24),Image.LANCZOS); d=ImageDraw.Draw(L)
    for i in range(3):
        a=0.5+0.5*math.sin(g*7-i*0.9); r=7+3*a; cx=w//2+(i-1)*26; d.ellipse((cx-r,h//2-r,cx+r,h//2+r),fill=(70,90,160,255))
    r_=L.resize((max(1,int(L.width*s)),max(1,int(L.height*s))),Image.BILINEAR)
    pa_sh(im,r_,int(x-r_.width/2),int(y-r_.height/2),cl(p*3),dy=6,blur=8,op=0.3)
# transition: diagonal light streak
SL=260
UU4=XX+SL*YY/H
def streak(A,B,p):
    p=eio3(p); e=p*(W+SL+400)-200
    a=np.asarray(A).astype(np.float32); b=np.asarray(B).astype(np.float32)
    m=np.clip((e-UU4)/3+0.5,0,1)[...,None]
    out=a*(1-m)+b*m
    dist=(UU4-e)
    core=np.exp(-(dist/38.0)**2)[...,None]; halo=np.exp(-(dist/160.0)**2)[...,None]
    out=out+core*np.array((255,244,200),np.float32)*0.95+halo*np.array((255,200,90),np.float32)*0.32
    return Image.fromarray(out.clip(0,255).astype(np.uint8))
# ------------------------------------------------------------------ 10_bukan_fomo: two voices, four lawan bicara (SKILL.md "Narasi dua suara")
# Presenter (narrator voice) = Gufron (gufron_* poses, he shouts "DEMNNNN BRO!!!!"). The lawan bicara changes per
# moment: Arman (the FOMO accusation), Santri (surprised), Napi (no AI back then), Baim (the "senior" punchline).
# The narration came as ONE composed file: speakers.py aligned the lines and wrote work/voice_main.wav and
# work/voice_lawan.wav (the other voice silenced), so each mouth moves only on its own voice.
CTA_T=128.25                     # iris reveal of the closing card
SUN={11,12}                      # sunset scenes; everything else is navy
PIP=set()                        # no single-screenshot scenes: the evidence is shown on cards, the presenter stays
HOLD=[(88.85,89.2)]              # still beat before "INAMA SYUDUDU!" (qa.py skips it)
MUSIC_DIP=[(88.4,89.6),(123.85,124.3)]   # music ducks under the punchlines (assemble.py reads work/timing.json)
def scene_at(g): return max(j for j in range(NS) if g>=BND[j]-1e-6) if g<BND[-1] else NS-1
def _env_of(path,cache):
    if not os.path.exists(cache):
        raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
        a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
        n=len(a)//160; r=np.sqrt((a[:n*160].reshape(n,160)**2).mean(1)); r=np.convolve(r,np.ones(5)/5,'same')
        act=r[r>0.004]; r=np.clip(r/(np.percentile(act,95) if len(act) else 1.0),0,1); np.save(cache,r)
    return np.load(cache)
_EM=_env_of(SP+'voice_main.wav',SP+'env_main.npy'); _EL=_env_of(SP+'voice_lawan.wav',SP+'env_lawan.npy')
def ENV_M(g): return float(_EM[min(max(int(g*100),0),len(_EM)-1)])
def ENV_L(g): return float(_EL[min(max(int(g*100),0),len(_EL)-1)])
# dialog windows: the lawan bicara of that moment slides in from the left, the presenter steps right
DUO=[(0.0,7.3),(30.8,34.0),(62.6,66.0),(102.15,106.35)]
DUO_DX=170; LAW_X=300            # presenter eye moves +DUO_DX; the lawan's eye sits at x LAW_X
def duo_mix(g,ramp=0.4):
    m=0.0
    for a,b in DUO:
        if a-0.05<=g<=b+ramp: m=max(m,min(eio3((g-a+0.05)/ramp),1-eio3((g-b)/ramp) if g>b else 1.0))
    return m
def presenter(im,g,cues):
    if g>=CTA_T: return
    fade=1.0 if g<CTA_T-0.35 else max(0.0,(CTA_T-g)/0.35)
    sun=scene_at(g) in SUN; m=pip_mix(g); d=duo_mix(g)
    ex,ey=LY.PRES_EYE; ex=int(ex+DUO_DX*d); gs=int(1180*LY.PRES_K/2.4)
    if d>0.001 and m<0.999:                      # lawan bicara, flipped to face the presenter
        lx=int(-320+(LAW_X+320)*d)
        ll,x_,y_=char4.render_presenter(g,LCUES,ENV_L,lx,ey+16,rise_t=-9,react=LREACT,seed=8)
        glow=blob(int(gs*0.8),(120,200,255) if not sun else (255,220,140),0.45)
        pa(im,glow,lx-glow.width//2,int(ey+100*LY.PRES_K/2.4)-glow.height//2,fade*d)
        pa(im,depth_char(fade_bottom(ll,y_),sun),x_,y_,fade*cl(d*1.6))
    layer,x,y=char4.render_presenter(g,cues,ENV_M,ex,ey,rise_t=-9)
    if m<0.999:
        dy=int(eio3(m)*520); a_=fade*(1-m)
        glow=blob(gs,(255,214,120) if sun else (110,150,255),0.60 if sun else 0.55)
        pa(im,glow,ex-glow.width//2,int(ey+100*LY.PRES_K/2.4)-glow.height//2+dy,a_)
        pa(im,depth_char(fade_bottom(layer,y),sun),x,y+dy,a_)
    if m>0.001: pip(im,layer,m,fade*cl(m*2.5),sun)
POPOUT=[]
def pip_mix(g,ramp=0.35):
    """0 = full presenter, 1 = circle; eases across scene boundaries where the PIP state changes"""
    st=lambda i: 1.0 if i in PIP else 0.0
    m=None
    for j in range(1,NS):
        if st(j-1)!=st(j) and abs(g-BND[j])<ramp:
            u=eio3((g-(BND[j]-ramp))/(2*ramp)); m=st(j-1)*(1-u)+st(j)*u; break
    if m is None: m=st(scene_at(g))
    for a,b in POPOUT:
        if a-ramp<g<b+ramp: m=min(m,1-min(eio3((g-(a-ramp))/(2*ramp)),eio3(((b+ramp)-g)/(2*ramp))))
    return m
_PM={}
def pip(im,layer,m,al,sun):
    r=LY.PIP_R; cx,cy=LY.PIP_C; d=2*r
    face=layer.crop(char4.pip_box()).resize((d,d),Image.LANCZOS)
    if d not in _PM:
        S=3; mk=Image.new('L',(d*S,d*S),0); ImageDraw.Draw(mk).ellipse((0,0,d*S-1,d*S-1),fill=255); _PM[d]=mk.resize((d,d),Image.LANCZOS)
    disc_=Image.new('RGBA',(d,d),((255,214,140) if sun else (44,66,150))+(255,)); disc_.alpha_composite(face); disc_.putalpha(_PM[d])
    L_=Image.new('RGBA',(d+40,d+40),(0,0,0,0)); dd=ImageDraw.Draw(L_)
    dd.ellipse((4,8,d+36,d+40),fill=(0,0,0,70)); L_=L_.filter(ImageFilter.GaussianBlur(6))
    L_.alpha_composite(disc_,(20,20)); ImageDraw.Draw(L_).ellipse((18,18,d+21,d+21),outline=YEL+(255,),width=6)
    s_=max(0.05,eb(m)); w=max(1,int(L_.width*s_))
    if abs(s_-1)>0.01: L_=L_.resize((w,w),Image.BILINEAR)
    LY.note('pip','presenter',(cx-r,cy-r,cx+r,cy+r),0.0)
    pa(im,L_,int(cx-L_.width/2),int(cy-L_.height/2),al)
def fade_bottom(layer,oy,band=170):
    """soft-fade the cut edge of the bust: at the social scale it ends mid-frame (inside the covered bottom area)"""
    a=np.asarray(layer).copy(); rows=np.where(a[...,3].max(1)>8)[0]
    if len(rows)==0: return layer
    y1=rows[-1]
    if oy+y1>=H-2: return layer
    y0=max(0,y1-band); r=np.ones(a.shape[0],np.float32)
    r[y0:y1+1]=np.linspace(1,0,y1+1-y0)**1.4; r[y1+1:]=0
    a[...,3]=(a[...,3]*r[:,None]).astype(np.uint8); return Image.fromarray(a,'RGBA')
def mk_cues(raw):
    P=json.load(open(PF)); starts=[b for a,b in P]
    def S(t): return min(starts,key=lambda s:abs(s-t))-0.14 if min(abs(s-t) for s in starts)<0.4 else t-0.14
    return [(0.0 if t==0 else S(t),p,f) for t,p,f in raw]
# presenter (Gufron): listens with crossed arms while Arman accuses, DEMNNNN on a pointing pose (not think);
# flip 1 (facing the lawan) inside the DUO windows.
CUES=mk_cues([(0.0,'gufron_arms',1),(6.13,'gufron_point',1),(8.13,'gufron_open',0),(11.05,'gufron_point',0),(12.12,'gufron_think',0),
    (14.22,'gufron_point',0),(16.28,'gufron_open',0),(19.43,'gufron_point',0),(21.42,'gufron_open',1),(24.28,'gufron_point',0),
    (28.84,'gufron_open',0),(31.26,'gufron_arms',1),(34.54,'gufron_point',1),(37.2,'gufron_open',0),(41.57,'gufron_point',0),
    (45.64,'gufron_open',1),(49.14,'gufron_point',0),(53.26,'gufron_open',0),(57.22,'gufron_point',1),(60.07,'gufron_open',0),
    (63.18,'gufron_arms',1),(66.19,'gufron_point',1),(69.22,'gufron_open',0),(72.79,'gufron_point',0),(78.28,'gufron_think',0),
    (81.32,'gufron_open',0),(85.02,'gufron_point',1),(86.66,'gufron_think',0),(89.57,'gufron_point',0),(92.21,'gufron_open',0),
    (94.44,'gufron_point',1),(98.9,'gufron_open',0),(102.41,'gufron_arms',1),(107.33,'gufron_point',0),(110.1,'gufron_open',0),
    (114.47,'gufron_point',1),(117.59,'gufron_open',0),(122.45,'gufron_point',0),(126.14,'gufron_arms',0)])
# lawan bicara: one character per DUO window (they switch while off screen)
LCUES=mk_cues([(0.0,'arman_arms',1),(2.84,'arman_point',1),(6.13,'arman_think',1),(29.5,'santri_open',1),(61.0,'napi_point',1),
    (100.5,'baim_point',1),(104.0,'baim_arms',1)])
REACT=[(6.13,'demn'),(34.54,'sparkle'),(89.57,'shock'),(105.4,'laugh'),(124.0,'laugh'),(126.2,'jump')]
LREACT=[(6.25,'shock'),(31.3,'shock'),(64.74,'sparkle'),(105.2,'laugh')]
char4.REACT=REACT
PUNCH=[(2.84,0.04),(17.30,0.045),(47.56,0.04),(57.86,0.035),(70.86,0.04),(81.58,0.04),(100.47,0.035),(117.86,0.04)]   # >= 6 s apart

# ------------------------------------------------------------------ screen helpers (from 07)
VIDS={}
_VF={}; _VN={}
def vframe(t,d='vid'):
    if d not in _VN: _VN[d]=len([f for f in os.listdir(SP+d) if f.endswith('.jpg')]) if os.path.isdir(SP+d) else 1
    i=int(cl(t,0,(_VN[d]-1)/30)*30)+1
    if (d,i) not in _VF:
        if len(_VF)>48: _VF.clear()
        _VF[(d,i)]=PRIV.apply(Image.open(SP+d+'/f%05d.jpg'%i).convert('RGB'),VIDS[d],(i-1)/30)
    return _VF[(d,i)]

def screen4(img,view,hls=(),taps=(),g=0.0):
    """screen crop for the cropped phone: view=(cx, top, zoom) = source x centre, source y shown at the top of the
    screen, zoom (1 = full width). May run past the bottom of the screenshot (filled dark). hls/taps use source px."""
    cx,top,z=view; iw,ih=img.size; w=iw/z; h=w*SH/SW
    x0=cl(cx-w/2,0,iw-w); y0=max(0.0,top)
    sc=Image.new('RGB',(SW,SH),(10,10,12)); k=SW/w
    vis=img.crop((int(x0),int(y0),int(x0+w),int(min(ih,y0+h))))
    if vis.height>0: sc.paste(vis.resize((SW,max(1,int(vis.height*k))),Image.BICUBIC),(0,0))
    def rr(r,pul=0): return ((r[0]-x0)*k-pul,(r[1]-y0)*k-pul,(r[2]-x0)*k+pul,(r[3]-y0)*k+pul)
    for (ta,tb,rects) in hls:
        a=min(eoe((g-ta)/0.35),eoe((tb-g)/0.3))
        if a<=0.01: continue
        ov=Image.new('RGBA',(SW,SH),(6,18,40,int(120*a))); d=ImageDraw.Draw(ov); pul=3*math.sin(g*6)
        for r in rects: d.rounded_rectangle(rr(r,pul),radius=16,fill=(0,0,0,0))
        for r in rects: d.rounded_rectangle(rr(r,pul),radius=16,outline=GOLD+(int(255*a),),width=4)
        sc.paste(ov,(0,0),ov)
    for (t0,(sx,sy)) in taps:
        if g>=t0: cue(t0,'tap')
        dt=g-t0
        if FINGER and -0.55<=dt<0.8: finger(sc,(sx-x0)*k,(sy-y0)*k,dt)
        if 0<=dt<0.9:
            px=(sx-x0)*k; py=(sy-y0)*k; ov=Image.new('RGBA',(SW,SH),(0,0,0,0)); d=ImageDraw.Draw(ov)
            r=18+95*eoe(dt/0.8); a=int(255*(1-cl(dt/0.8))); d.ellipse((px-r,py-r,px+r,py+r),outline=GOLD+(a,),width=6)
            a2=int(240*(1-cl(dt/0.55))); d.ellipse((px-16,py-16,px+16,py+16),fill=(255,255,255,a2),outline=GOLD+(a2,),width=4)
            sc.paste(ov,(0,0),ov)
    return sc
FINGER=True                      # taps: a finger glides in 0.55 s before the tap, presses, then leaves (eyes follow it)
_FG={}
def _finger_sprite(h=170):
    """stylised pointing finger (white glove-free hand, dark outline, soft shadow), tip at (0.5*w, 0)"""
    if h in _FG: return _FG[h]
    S=3; w=int(h*0.62); L=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); d=ImageDraw.Draw(L)
    ol=(30,24,40,255); sk=(255,222,196,255); sh=(236,190,160,255)
    fw=int(w*0.34); fx=(w*S-fw*S)//2
    d.rounded_rectangle((fx,0,fx+fw*S,int(h*0.62)*S),radius=fw*S//2,fill=sk,outline=ol,width=3*S)          # index finger
    d.rounded_rectangle((fx+fw*S//5,int(h*0.05)*S,fx+fw*S*4//5,int(h*0.2)*S),radius=fw*S//4,fill=(255,240,228,255))  # nail
    d.rounded_rectangle((int(w*0.08)*S,int(h*0.42)*S,int(w*0.92)*S,h*S-1),radius=int(w*0.3)*S,fill=sk,outline=ol,width=3*S)  # palm
    d.rounded_rectangle((fx+3*S,int(h*0.42)*S,fx+fw*S-3*S,int(h*0.56)*S),radius=fw*S//3,fill=sk)                     # joint
    for k in range(3): d.arc((int(w*(0.14+k*0.2))*S,int(h*0.5)*S,int(w*(0.32+k*0.2))*S,int(h*0.62)*S),200,340,fill=sh,width=3*S)
    _FG[h]=L.resize((w,h),Image.LANCZOS); return _FG[h]
def finger(sc,px,py,dt):
    """draw the finger on the phone screen image; dt = seconds relative to the tap"""
    if dt<0: u=eoe((dt+0.55)/0.45); off=(1-u); press=0.0; a=cl(u*1.5)
    elif dt<0.3: off=0.0; press=math.sin(math.pi*cl(dt/0.18))*(dt<0.18); a=1.0
    else: v=eio3((dt-0.3)/0.5); off=v; press=0.0; a=1-v
    if a<=0.01: return
    f=_finger_sprite(); s=1-0.08*press
    if abs(s-1)>0.01: f=f.resize((max(1,int(f.width*s)),max(1,int(f.height*s))),Image.BILINEAR)
    x=int(px+off*110-f.width/2+6); y=int(py+off*240+4)
    shd=Image.new('RGBA',f.size,(0,0,0,0)); shd.putalpha(f.getchannel('A').point(lambda v:int(v*0.35)))
    shd=shd.filter(ImageFilter.GaussianBlur(6))
    pa(sc,shd,x+10,y+12,a); pa(sc,f,x,y,a)
def vk(g,ks):
    """camera inside the screen: keyframes [(t,(cx,top,zoom)),...] eased (cubic in-out) between keys; two keys at the
    same time = hard cut. Use it so a long screenshot scene keeps moving: push in on what the narration names."""
    if g<=ks[0][0]: return ks[0][1]
    for (a,va),(b,vb) in zip(ks[:-1],ks[1:]):
        if a<=g<b:
            u=eio3((g-a)/(b-a)) if b-a>1e-3 else 1.0
            return tuple(x+(y-x)*u for x,y in zip(va,vb))
    return ks[-1][1]
def tap_bump(g,taps):
    """0..1 pulse right after each tap time (phone pops ~3 percent): a beat the eye registers"""
    b=0.0
    for t0 in taps:
        dt=g-t0
        if 0<=dt<0.45: b=max(b,eoe(dt/0.08) if dt<0.08 else 1-eio3((dt-0.08)/0.37))
    return b
def vscreen(t,view,hls=(),taps=(),g=0.0,d='vid'): return screen4(vframe(t,d),view,hls,taps,g)
# ---- recording played inside the phone (Tuan, after 11): a piece of the screen recording at its own speed, with the
# finger on the taps that vidmap.py found. src0 = recording time shown at scene time g0; speed 1 = real time (the
# recording runs at 30 fps in work/<d>/), 1.5-2 for long scrolls, 0 = hold that frame.
_VMAP={}
def vmap_taps(d='vid'):
    """[(recording time, (x, y))] from work/<d>_map.json (vidmap.py)"""
    if d not in _VMAP:
        f=SP+d+'_map.json'
        _VMAP[d]=[(e['t0'],(e['x'],e['y'])) for e in json.load(open(f))['events'] if e['kind']=='tap'] if os.path.exists(f) else []
    return _VMAP[d]
def vclip(g,g0,src0,view,speed=1.0,hls=(),taps=None,d='vid'):
    """screen showing the recording from src0 (at scene time g0). taps=None: the vidmap taps inside the piece, moved
    to scene time; or a list [(recording time, (x, y))]."""
    st=src0+max(0.0,g-g0)*speed
    tl=vmap_taps(d) if taps is None else taps
    sc=[(g0+(t-src0)/speed,xy) for t,xy in tl if speed>0 and src0<=t<=st+1.0]
    return screen4(vframe(st,d),view,hls,sc,g)
def sshot(key,view,hls=(),taps=(),g=0.0): return screen4(V2.src(key),view,hls,taps,g)
def phone_crop(im,scr,cx,top=None,s=None,ry=0.0,rx=0.0,rz=0.0,al=1.0,fade=None):
    """large phone mockup, top edge at `top`, its lower part faded out over canvas rows `fade` (layout.PHONE_*)"""
    top=LY.PHONE_TOP if top is None else top; s=LY.PHONE_S if s is None else s; f0,f1=fade or LY.PHONE_FADE
    if al<=0.01 or top>=f1: return
    L_=phone_layer(scr); w0,h0=L_.size; dst=[]
    g_=max(1.0,s)*1.15; w,h=int(w0*g_),int(h0*g_)
    for x,y in ((-w0/2,-h0/2),(w0/2,-h0/2),(w0/2,h0/2),(-w0/2,h0/2)):
        x1=x*math.cos(ry); z1=-x*math.sin(ry)
        y2=y*math.cos(rx)-z1*math.sin(rx); z2=y*math.sin(rx)+z1*math.cos(rx)
        k_=FOV/(FOV+z2); X=x1*k_; Y=y2*k_
        dst.append((w/2+(X*math.cos(rz)-Y*math.sin(rz))*s, h/2+(X*math.sin(rz)+Y*math.cos(rz))*s))
    out=L_.transform((w,h),Image.PERSPECTIVE,coeffs(dst,[(0,0),(w0,0),(w0,h0),(0,h0)]),Image.BICUBIC)
    cy=top+PH*s/2; oy=int(cy-h/2)
    rows=np.arange(h,dtype=np.float32)+oy; m=np.clip((f1-rows)/max(1.0,f1-f0),0,1)**1.3*al
    a=np.asarray(out).copy(); a[...,3]=(a[...,3]*m[:,None]).astype(np.uint8)
    pa_sh(im,Image.fromarray(a,'RGBA'),int(cx-w/2),oy,dy=18,blur=26,op=0.45)
# ------------------------------------------------------------------ icons
def glyph(d,kind,cx,cy,u,col,bg=(14,26,72)):
    w_=max(3,int(u*0.26))
    if kind=='plus':
        d.rounded_rectangle((cx-u*0.75,cy-w_/2,cx+u*0.75,cy+w_/2),radius=w_//2,fill=col)
        d.rounded_rectangle((cx-w_/2,cy-u*0.75,cx+w_/2,cy+u*0.75),radius=w_//2,fill=col)
    elif kind=='check':
        d.line((cx-u*0.7,cy+u*0.02,cx-u*0.2,cy+u*0.5),fill=col,width=w_); d.line((cx-u*0.2,cy+u*0.5,cx+u*0.75,cy-u*0.5),fill=col,width=w_)
        for (x,y) in ((cx-u*0.7,cy+u*0.02),(cx-u*0.2,cy+u*0.5),(cx+u*0.75,cy-u*0.5)): d.ellipse((x-w_/2,y-w_/2,x+w_/2,y+w_/2),fill=col)
    elif kind=='vote':
        _arrow(d,cx-u*0.45,cy,u*0.62,True,col); _arrow(d,cx+u*0.45,cy,u*0.62,False,col)
    elif kind=='book':
        d.polygon([(cx-u*0.9,cy-u*0.55),(cx-u*0.05,cy-u*0.4),(cx-u*0.05,cy+u*0.7),(cx-u*0.9,cy+u*0.55)],fill=col)
        d.polygon([(cx+u*0.9,cy-u*0.55),(cx+u*0.05,cy-u*0.4),(cx+u*0.05,cy+u*0.7),(cx+u*0.9,cy+u*0.55)],fill=col)
    elif kind=='q':
        d.text((cx,cy+u*0.05),'?',font=font(int(u*1.9),'Bold'),fill=col,anchor='mm')
    elif kind=='heart':
        r=u*0.5; d.ellipse((cx-2*r,cy-r*1.3,cx,cy+r*0.7),fill=col); d.ellipse((cx,cy-r*1.3,cx+2*r,cy+r*0.7),fill=col)
        d.polygon([(cx-2*r+1,cy-r*0.15),(cx+2*r-1,cy-r*0.15),(cx,cy+u*1.0)],fill=col)
    elif kind=='chat':
        d.rounded_rectangle((cx-u*0.95,cy-u*0.75,cx+u*0.95,cy+u*0.45),radius=int(u*0.35),fill=col)
        d.polygon([(cx-u*0.45,cy+u*0.4),(cx-u*0.05,cy+u*0.4),(cx-u*0.6,cy+u*0.95)],fill=col)
        for k in (-1,0,1): d.ellipse((cx+k*u*0.45-u*0.12,cy-u*0.27,cx+k*u*0.45+u*0.12,cy-u*0.03),fill=bg)
    elif kind=='pen':
        d.polygon([(cx+u*0.45,cy-u*0.85),(cx+u*0.85,cy-u*0.45),(cx-u*0.35,cy+u*0.75),(cx-u*0.75,cy+u*0.35)],fill=col)
        d.polygon([(cx-u*0.75,cy+u*0.35),(cx-u*0.35,cy+u*0.75),(cx-u*0.9,cy+u*0.9)],fill=col)
    elif kind=='padi':
        d.line((cx-u*0.2,cy+u*0.95,cx+u*0.1,cy-u*0.2),fill=col,width=w_); d.line((cx+u*0.1,cy-u*0.2,cx+u*0.55,cy-u*0.85),fill=col,width=w_)
        for k in range(4):
            gx=cx+u*(0.05+k*0.14); gy=cy-u*(0.05+k*0.22)
            d.ellipse((gx-u*0.42,gy-u*0.13,gx-u*0.08,gy+u*0.13),fill=col); d.ellipse((gx+u*0.12,gy-u*0.13,gx+u*0.46,gy+u*0.13),fill=col)
    elif kind=='wajan':
        d.chord((cx-u*0.9,cy-u*0.7,cx+u*0.9,cy+u*0.7),0,180,fill=col); d.line((cx+u*0.85,cy,cx+u*1.25,cy-u*0.25),fill=col,width=w_)
        for k in (-0.4,0,0.4): d.ellipse((cx+k*u-u*0.11,cy-u*0.45,cx+k*u+u*0.11,cy-u*0.2),fill=col)
    elif kind=='lesung':
        d.polygon([(cx-u*0.8,cy+u*0.1),(cx+u*0.8,cy+u*0.1),(cx+u*0.55,cy+u*0.9),(cx-u*0.55,cy+u*0.9)],fill=col)
        d.rounded_rectangle((cx-u*0.14,cy-u*1.0,cx+u*0.14,cy+u*0.2),radius=int(u*0.14),fill=col)
    elif kind=='mic':
        d.rounded_rectangle((cx-u*0.32,cy-u*0.9,cx+u*0.32,cy+u*0.2),radius=int(u*0.32),fill=col)
        d.arc((cx-u*0.6,cy-u*0.5,cx+u*0.6,cy+u*0.5),0,180,fill=col,width=w_)
        d.line((cx,cy+u*0.5,cx,cy+u*0.85),fill=col,width=w_)
def qbubble(im,x,y,g,t0,r=58):
    """yellow '?' bubble with overshoot pop and slow bob"""
    if g>=t0: cue(t0,'blip',-3)
    p=eb((g-t0)/0.5)
    if g<t0: return
    rr=int(r*cl(p,0.02,1.15)); yy=y+math.sin(g*2.2+x)*8; d=ImageDraw.Draw(im,'RGBA')
    d.ellipse((x-rr-10,yy-rr-10,x+rr+10,yy+rr+10),fill=(255,206,40,50)); d.ellipse((x-rr,yy-rr,x+rr,yy+rr),fill=YEL+(255,))
    if p>0.5: d.text((x,yy+2),'?',font=font(int(rr*1.25),'Bold'),fill=INK,anchor='mm')
def burst(im,cx,cy,g,t0,n=18,rad=300):
    if g>=t0: cue(t0,'sparkle',-1)
    dt=g-t0
    if dt<0 or dt>=1.4: return
    d=ImageDraw.Draw(im)
    for i in range(n):
        a=i*2*math.pi/n+0.3; dist=(rad+60*(i%3))*eoe(dt/1.1); r=int((11+8*(i%3))*(1-dt/1.4))
        if r>1: sparkle(d,int(cx+dist*math.cos(a)),int(cy+dist*math.sin(a)),r,YEL if i%2==0 else WHITE)
def card(im,i,kind,title,sub1,sub2,x,y,g,t0,w=300,h=250):
    """column card: icon disc on top, title, two short lines; pops up from below"""
    if g>=t0: cue(t0,'pop')
    pp=eb((g-t0)/0.55)
    if g<t0: return
    Lc=glass(w,h,36).copy(); d=ImageDraw.Draw(Lc)
    d.ellipse((w//2-50,26,w//2+50,126),fill=YEL); glyph(d,kind,w//2,76,34,INK,YEL)
    d.text((w//2,150),title,font=_fit(title,40,w-30),fill=WHITE,anchor='mm')
    d.text((w//2,192),sub1,font=font(25,'Medium'),fill=SOFT,anchor='mm'); d.text((w//2,222),sub2,font=font(25,'Medium'),fill=SOFT,anchor='mm')
    d.text((w-22,24),f'{i+1:02d}',font=font(22,'Medium'),fill=YEL,anchor='ra')
    LY.note('card',title,(x,y,x+w,y+h),g)
    pa_sh(im,Lc,x,int(y+(1-cl(pp))*240),cl(pp*2))
def _fit(txt,sz,maxw,wt='Bold'):
    while font(sz,wt).getlength(txt)>maxw and sz>18: sz-=2
    return font(sz,wt)
def _arrow(d,cx,cy,u,up,col):
    """vote arrow like the app's buttons: head toward the tip, shaft behind it"""
    s=-1 if up else 1; tip=cy+s*u; base=cy+s*u*0.05
    d.polygon([(cx,tip),(cx-u*0.8,base),(cx+u*0.8,base)],fill=col)
    y0,y1=sorted((base,cy-s*u)); d.rectangle((cx-u*0.28,y0,cx+u*0.28,y1),fill=col)
# ------------------------------------------------------------------ scene helpers
HY,CY=LY.HEAD_Y,LY.CHIP_Y
GREEN=(46,170,96); RED2=(220,70,62)
def wide(im,g,ts,scr,sgn=1,taps=()):
    """single-screenshot scene phone: slides up at the scene start, wide scale (presenter is the PIP circle).
    taps = tap times: the phone pops ~3 percent on each (tap_bump)"""
    p=eoe((g-ts-0.2)/1.1); ir,irx,iy=idle(g); s=LY.PHONE_S_WIDE*(1+0.03*tap_bump(g,taps))
    phone_crop(im,scr,540,LY.PHONE_TOP+iy+(1-p)*600,s,sgn*(1-p)*0.9+ir*0.4,irx,0,cl(p*3),fade=LY.PHONE_FADE_WIDE)
def yk(sy,view):
    """canvas y of source row sy on the wide phone showing view=(cx, top, zoom)"""
    kz=SW/(589/view[2]); return int(LY.PHONE_TOP+(BZ+(sy-view[1])*kz)*LY.PHONE_S_WIDE)
def bigchip(im,txt,y,g,t0,sz=80,fill=YEL,tc=INK):
    """Sambas exclamation: big chip + sparkle burst (its chime is in SFX)"""
    ychip(im,txt,540,y,g,t0,sz,fill,tc)
    burst(im,540,y+int(sz*0.8),g,t0+0.05,18,320)
_DB={}
def demn(im,g,t0,cx=540,cy=1040,txt='DEMNNNN BRO!!!!',dur=1.6):
    """comic shout burst for the main character's 'DEMNNNN BRO!!!!' (kesal / terheran-heran): spiky yellow star,
    tilted text, pops with overshoot and shakes, then shrinks away. Pair it with REACT/LREACT (t0,'demn') on the
    character who says it; registers an 'impact' cue. cx: about 470 in a DUO scene (the lawan stands at x 300)"""
    if not (t0<=g<=t0+dur): return
    cue(t0,'impact',-2)
    u=g-t0; p=eb(u/0.35); q=1-eoe((u-(dur-0.3))/0.3) if u>dur-0.3 else 1.0
    if txt not in _DB:
        f=font(58,'Bold'); tw=int(f.getlength(txt)); w,h=int(tw*1.42),250; S=2
        L=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); d=ImageDraw.Draw(L)
        pts=[]
        for k in range(28):
            a_=k*2*math.pi/28; r=1.0 if k%2==0 else 0.78
            pts.append((w*S/2+math.cos(a_)*w*S/2*r,h*S/2+math.sin(a_)*h*S/2*r))
        d.polygon(pts,fill=(24,19,18,255)); d.polygon([(w*S/2+(x-w*S/2)*0.93,h*S/2+(y-h*S/2)*0.9) for x,y in pts],fill=YEL+(255,))
        L=L.resize((w,h),Image.LANCZOS); d=ImageDraw.Draw(L)
        d.text((w//2+4,h//2+5),txt,font=f,fill=(196,60,40),anchor='mm'); d.text((w//2,h//2),txt,font=f,fill=INK,anchor='mm')
        _DB[txt]=L.rotate(-6,Image.BICUBIC,expand=True)
    L=_DB[txt]; s_=max(0.05,eb(u/0.3)*1.0)*(0.6+0.4*q)
    r=L.resize((max(1,int(L.width*s_)),max(1,int(L.height*s_))),Image.BILINEAR) if abs(s_-1)>0.01 else L
    sh=8*math.sin(2*math.pi*14*u)*math.exp(-3*u)
    LY.note('text',txt,(cx-L.width*0.42,cy-L.height*0.3,cx+L.width*0.42,cy+L.height*0.3),g)
    pa(im,r,int(cx-r.width/2+sh),int(cy-r.height/2),cl(p*3)*q)
def teaser(im,txt,g,t0,t1):
    """open loop: small pill 'ada bonus di akhir' bottom-left of the content zone, pulsing, so viewers wait for it"""
    if not (t0<=g<=t1+0.3): return
    if g<t0+0.05: cue(t0,'blip')
    p=eoe((g-t0)/0.5)*(1-eoe((g-t1)/0.3) if g>t1 else 1)
    f=font(26,'Bold'); w=int(f.getlength(txt))+76; h=58
    L=glass(w,h,h//2,(8,16,48,236),YEL+(255,)).copy(); d=ImageDraw.Draw(L)
    r=9+2*math.sin(g*6); d.ellipse((h//2-r,h//2-r,h//2+r,h//2+r),fill=YEL)
    d.text((h-2,h//2+1),txt,font=f,fill=WHITE,anchor='lm')
    x,y=LY.SAFE_LEFT,1072; LY.note('pill',txt,(x,y,x+w,y+h),g)
    pa(im,L,int(x-(1-p)*(w+80)),y,cl(p*2))
def keys(g,ks):
    """piecewise-linear lookup; two keys at (almost) the same time = a hard cut"""
    if g<=ks[0][0]: return ks[0][1]
    for (a,va),(b,vb) in zip(ks[:-1],ks[1:]):
        if a<=g<b: return va+(vb-va)*(g-a)/(b-a)
    return ks[-1][1]
CONF=[(random.Random(i).random(),random.Random(i+99).random(),random.Random(i+7).randint(10,22),random.Random(i+3).choice([YEL,(255,255,255),(255,150,60),(120,170,255)]),random.Random(i+5).uniform(0.12,0.3)) for i in range(70)]
def confetti(im,g,t0,dur=None):
    if g<t0 or (dur and g>t0+dur): return
    d=ImageDraw.Draw(im)
    for (rx,ry,sz,col,sp) in CONF:
        y=((g-t0)*sp*H*0.9+ry*H*1.3)%(H*1.3)-60; d.rectangle((rx*W,y,rx*W+sz,y+sz),fill=col)
# ------------------------------------------------------------------ 09 helpers
def _wrap(txt,f,maxw):
    out=[]; cur=''
    for w in txt.split():
        t=(cur+' '+w).strip()
        if f.getlength(t)<=maxw or not cur: cur=t
        else: out.append(cur); cur=w
    return out+[cur]
def say(im,txt,g,t0,t1,x=LY.SAFE_LEFT+6,yb=1118,w=600,tail=210,sz=38):
    """speech bubble of the lawan bicara (bottom-left, tail down toward his head); its blip is the cue"""
    if not (t0<=g<=t1+0.3): return
    cue(t0,'blip',-4)
    p=eb((g-t0)/0.45); q=1-eoe((g-t1)/0.28) if g>t1 else 1.0
    f=font(sz,'Bold'); lines=_wrap(txt,f,w-64); lh=int(sz*1.3); h=len(lines)*lh+40; S=3
    L=Image.new('RGBA',(w*S,(h+40)*S),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((0,0,w*S-1,h*S-1),radius=30*S,fill=(255,255,255,255),outline=YEL+(255,),width=5*S)
    d.polygon([(tail*S-26*S,(h-6)*S),(tail*S+20*S,(h-6)*S),(tail*S-34*S,(h+38)*S)],fill=(255,255,255,255))
    d.line([(tail*S-34*S,(h+38)*S),(tail*S+20*S,(h-2)*S)],fill=YEL+(255,),width=5*S)
    L=L.resize((w,h+40),Image.LANCZOS); d=ImageDraw.Draw(L)
    for i,ln in enumerate(lines): d.text((32,20+i*lh+lh//2),ln,font=f,fill=INK,anchor='lm')
    y=yb-h; LY.note('bubble',txt,(x,y,x+w,yb),g)
    s=max(0.05,0.6+0.4*p); r=L.resize((max(1,int(L.width*s)),max(1,int(L.height*s))),Image.BILINEAR) if s<0.999 else L
    pa_sh(im,r,int(x+tail*(1-s)),int(y+(h+40)*(1-s)),cl(p*2.5)*q,dy=8,blur=10,op=0.3)
def counter(im,val,cx,y,sz,g,t0,dur=1.2,suffix='',col=WHITE):
    """number that rolls up from 0"""
    if g<t0: return
    v=int(round(val*eoe((g-t0)/dur))); txt=f'{v:,}'.replace(',','.')+suffix
    f=font(sz,'Bold'); w=f.getlength(txt); bb=f.getbbox(txt); LY.note('text',txt,(cx-w/2,y+bb[1],cx+w/2,y+bb[3]),g)
    p=eb((g-t0)/0.45); d=ImageDraw.Draw(im); s=0.7+0.3*p
    ff=font(max(8,int(sz*s)),'Bold'); d.text((cx,y+sz*0.55),txt,font=ff,fill=col,anchor='mm')
# Crowd = our own characters, not silhouettes (Tuan, 2026-12-21): the cast that is not speaking in the scene, as
# head-and-shoulder sprites (asset_library/sprites_hd/<name>/head, copied to assets/hd/<name>/). Front row bigger,
# back row smaller and darker (depth), mirrored copies fill the back row. Smiling and swaying until a hop, then the
# laughing face and a jump, one after another.
CROWD_FRONT=[('baim',0),('ibnul',1),('santri',0),('arman',1)]      # 10: everyone but the presenter (Gufron)
CROWD_BACK=[('napi',0),('ibnul',0),('napi',1)]
_heads={}
def _head(c,kind,h,flip,shade):
    k=(c,kind,h,flip,shade)
    if k not in _heads:
        f=char4.AS+('hd/head_%s.png'%kind if c=='ibnul' else 'hd/%s/head_%s.png'%(c,kind))
        s=Image.open(f).convert('RGBA'); s=s.resize((max(1,round(s.width*h/s.height)),h),Image.LANCZOS)
        if flip: s=s.transpose(Image.FLIP_LEFT_RIGHT)
        a=np.asarray(s).astype(np.float32)
        if shade<1: a[...,:3]*=shade
        fh=int(h*0.24); a[-fh:,:,3]*=np.linspace(1,0,fh)[:,None]**1.4     # shoulders fade out: no straight cut line
        s=Image.fromarray(a.astype(np.uint8)); _heads[k]=s
    return _heads[k]
_hands={}
def _hand(skin,hw,hh,left):
    """one clapping hand (mitten + thumb, dark outline), drawn 3x and downsampled; left = the hand on the viewer's left"""
    k=(skin,hw,hh,left)
    if k not in _hands:
        S_=3; W_,H_=int(hw*1.5)*S_,int(hh*1.25)*S_; L=Image.new('RGBA',(W_,H_),(0,0,0,0)); d=ImageDraw.Draw(L)
        ol=(40,22,20,255); lw=max(2,int(hw*0.09))*S_; cx=W_/2; top=H_*0.06
        tx=cx+(hw*0.42*S_ if left else -hw*0.42*S_)                          # thumb towards the other hand
        d.ellipse((tx-hw*0.22*S_,top+hh*0.42*S_,tx+hw*0.22*S_,top+hh*0.82*S_),fill=skin+(255,),outline=ol,width=lw)
        d.rounded_rectangle((cx-hw*0.5*S_,top,cx+hw*0.5*S_,top+hh*S_),radius=int(hw*0.5*S_),fill=skin+(255,),outline=ol,width=lw)
        for j in (1,2):                                                       # finger lines
            fx=cx-hw*0.5*S_+hw*S_*j/3
            d.line((fx,top+hh*0.08*S_,fx,top+hh*0.32*S_),fill=ol,width=max(1,lw//2))
        L=L.resize((W_//S_,H_//S_),Image.LANCZOS)
        _hands[k]=L.rotate(-16 if left else 16,Image.BICUBIC,expand=True)
    return _hands[k]
CLAP_HZ=4.5
def claps_at(im,g,x,yb,h,skin,t0,t1,phase=0.0):
    """two hands clapping in front of a crowd head (x = head centre, yb = bottom of the head image): they pop in at t0,
    meet CLAP_HZ times a second with a small white burst at each meeting, and pop out at t1 (Tuan, after 10: the
    crowd claps when the claps sound plays)"""
    if not (t0<=g<t1+0.15): return
    u=g-t0; sc=min(1.0,u/0.15)*(1.0 if g<t1 else max(0.0,1-(g-t1)/0.15))
    if sc<=0.02: return
    hw=h*0.11*sc; hh=h*0.17*sc
    c=math.cos(2*math.pi*CLAP_HZ*u+phase)                                    # -1 = hands together
    sep=hw*(0.55+0.75*(0.5+0.5*c)); yc=yb-hh*0.62+hh*0.12*(0.5+0.5*c)      # in front of the chest, under the chin
    for left in (True,False):
        hd=_hand(skin,max(4,int(hw)),max(6,int(hh)),left)
        hx=x-sep if left else x+sep
        pa(im,hd,int(hx-hd.width/2),int(yc-hd.height/2),1.0)
    if c<-0.8 and g<t1:                                                       # the clap: short white burst lines
        d=ImageDraw.Draw(im,'RGBA'); r0=hh*0.55; r1=hh*0.85
        for ang in (-60,-90,-120):
            a_=math.radians(ang); d.line((x+math.cos(a_)*r0,yc-hh*0.3+math.sin(a_)*r0,x+math.cos(a_)*r1,yc-hh*0.3+math.sin(a_)*r1),
                                         fill=(255,255,255,230),width=max(2,int(h*0.02)))
def crowd(im,g,hops,y=1000,n=None,col=None,claps=None):
    """the audience along the bottom of the content zone (y = old silhouette top, heads end above the caption band);
    they laugh and jump at each hop time; claps=(t0,t1): everyone claps in that window (claps_at)"""
    rows=[(CROWD_BACK,[260,480,700],140,y+112,0.72,0.06),(CROWD_FRONT,[150,370,590,810],180,y+152,1.0,0.0)]
    for cast,xs,h,bottom,shade,dt0 in rows:
        for i,((c,fl),x) in enumerate(zip(cast,xs)):
            lift=0.0; laugh=False; dt=dt0+0.05*((i*3)%4)
            for t in hops:
                u=g-t-dt
                if 0<=u<0.5: lift=max(lift,math.sin(math.pi*u/0.5)*(44 if shade==1 else 32))
                if -dt<=u<0.95: laugh=True
            sway=math.sin(g*2.1+i*1.7)*4
            hd=_head(c,'laugh' if laugh else 'smile',h,fl,shade)
            pa(im,hd,int(x-hd.width/2+sway),int(bottom-hd.height-lift),1.0)
            if claps:
                sk=char4.base(c+'_point',0)['skin']; sk=tuple(int(v*shade) for v in sk)
                claps_at(im,g,x+sway,bottom-lift,h,sk,claps[0],claps[1],phase=1.3*i+(0.7 if shade<1 else 0.0))
def icon(d,kind,cx,cy,u,col,bg=(14,26,72)):
    """09 icons (flat, one colour): suitcase, board, cross, camera, ring, house, lock/unlock, shield, eye, person, code"""
    w_=max(3,int(u*0.22))
    if kind=='suitcase':
        d.rounded_rectangle((cx-u*0.9,cy-u*0.45,cx+u*0.9,cy+u*0.8),radius=int(u*0.2),fill=col)
        d.rounded_rectangle((cx-u*0.35,cy-u*0.8,cx+u*0.35,cy-u*0.4),radius=int(u*0.12),outline=col,width=w_)
        d.line((cx-u*0.9,cy+u*0.12,cx+u*0.9,cy+u*0.12),fill=bg,width=max(2,w_//2))
    elif kind=='board':
        d.rectangle((cx-u*0.95,cy-u*0.75,cx+u*0.95,cy+u*0.45),outline=col,width=w_)
        d.line((cx-u*0.5,cy+u*0.45,cx-u*0.75,cy+u*0.95),fill=col,width=w_); d.line((cx+u*0.5,cy+u*0.45,cx+u*0.75,cy+u*0.95),fill=col,width=w_)
        d.line((cx-u*0.6,cy-u*0.35,cx+u*0.2,cy-u*0.35),fill=col,width=max(2,w_//2)); d.line((cx-u*0.6,cy-u*0.05,cx+u*0.5,cy-u*0.05),fill=col,width=max(2,w_//2))
    elif kind=='cross':
        d.rounded_rectangle((cx-u*0.3,cy-u*0.85,cx+u*0.3,cy+u*0.85),radius=int(u*0.1),fill=col)
        d.rounded_rectangle((cx-u*0.85,cy-u*0.3,cx+u*0.85,cy+u*0.3),radius=int(u*0.1),fill=col)
    elif kind=='camera':
        d.rounded_rectangle((cx-u*0.95,cy-u*0.5,cx+u*0.95,cy+u*0.75),radius=int(u*0.18),fill=col)
        d.rectangle((cx-u*0.35,cy-u*0.75,cx+u*0.35,cy-u*0.45),fill=col)
        d.ellipse((cx-u*0.42,cy-u*0.3,cx+u*0.42,cy+u*0.54),fill=bg); d.ellipse((cx-u*0.24,cy-u*0.12,cx+u*0.24,cy+u*0.36),fill=col)
    elif kind=='ring':
        d.ellipse((cx-u*0.7,cy-u*0.35,cx+u*0.7,cy+u*1.05),outline=col,width=int(w_*1.3))
        d.polygon([(cx,cy-u*0.95),(cx-u*0.38,cy-u*0.55),(cx,cy-u*0.25),(cx+u*0.38,cy-u*0.55)],fill=col)
    elif kind=='house':
        d.polygon([(cx,cy-u*0.95),(cx-u*1.0,cy-u*0.05),(cx+u*1.0,cy-u*0.05)],fill=col)
        d.rectangle((cx-u*0.72,cy-u*0.1,cx+u*0.72,cy+u*0.85),fill=col); d.rectangle((cx-u*0.2,cy+u*0.3,cx+u*0.2,cy+u*0.85),fill=bg)
    elif kind in ('lock','unlock'):
        d.rounded_rectangle((cx-u*0.75,cy-u*0.15,cx+u*0.75,cy+u*0.95),radius=int(u*0.15),fill=col)
        sh=-u*0.45 if kind=='unlock' else 0.0
        d.arc((cx-u*0.5,cy-u*0.85+sh,cx+u*0.5,cy+u*0.15+sh),180,360,fill=col,width=int(w_*1.2))
        d.line((cx+u*0.5-w_*0.6,cy-u*0.35+sh,cx+u*0.5-w_*0.6,cy-u*0.1+(0 if kind=='lock' else sh)),fill=col,width=int(w_*1.2))
        if kind=='lock': d.line((cx-u*0.5+w_*0.6,cy-u*0.35,cx-u*0.5+w_*0.6,cy-u*0.1),fill=col,width=int(w_*1.2))
        d.ellipse((cx-u*0.14,cy+u*0.22,cx+u*0.14,cy+u*0.5),fill=bg)
    elif kind=='shield':
        d.polygon([(cx,cy-u*0.95),(cx+u*0.8,cy-u*0.6),(cx+u*0.7,cy+u*0.25),(cx,cy+u*0.95),(cx-u*0.7,cy+u*0.25),(cx-u*0.8,cy-u*0.6)],fill=col)
    elif kind=='eye':
        d.ellipse((cx-u*0.95,cy-u*0.5,cx+u*0.95,cy+u*0.5),fill=col); d.ellipse((cx-u*0.36,cy-u*0.36,cx+u*0.36,cy+u*0.36),fill=bg)
        d.ellipse((cx-u*0.15,cy-u*0.15,cx+u*0.15,cy+u*0.15),fill=col)
    elif kind=='person':
        d.ellipse((cx-u*0.38,cy-u*0.95,cx+u*0.38,cy-u*0.2),fill=col); d.chord((cx-u*0.8,cy-u*0.1,cx+u*0.8,cy+u*1.5),180,360,fill=col)
    elif kind=='code':
        d.line((cx-u*0.35,cy-u*0.6,cx-u*0.85,cy,),fill=col,width=w_); d.line((cx-u*0.85,cy,cx-u*0.35,cy+u*0.6),fill=col,width=w_)
        d.line((cx+u*0.35,cy-u*0.6,cx+u*0.85,cy),fill=col,width=w_); d.line((cx+u*0.85,cy,cx+u*0.35,cy+u*0.6),fill=col,width=w_)
        d.line((cx+u*0.15,cy-u*0.75,cx-u*0.15,cy+u*0.75),fill=col,width=w_)
    elif kind=='pin':
        d.ellipse((cx-u*0.6,cy-u*0.95,cx+u*0.6,cy+u*0.25),fill=col); d.polygon([(cx-u*0.5,cy-u*0.1),(cx+u*0.5,cy-u*0.1),(cx,cy+u*0.95)],fill=col)
        d.ellipse((cx-u*0.22,cy-u*0.57,cx+u*0.22,cy-u*0.13),fill=bg)
    else: glyph(d,kind,cx,cy,u,col,bg)
def disc(im,cx,cy,r,g,t0,kind,txt=None,col=YEL,ring=YEL,lab_sz=30,bob=True):
    """icon disc that pops with overshoot, bobs gently, optional label under it (its pop is the cue)"""
    if g<t0: return
    cue(t0,'pop',-2)
    p=eb((g-t0)/0.55); rr=int(r*cl(p,0.02,1.12)); yy=cy+(6*math.sin(g*2.4+cx*0.01) if bob else 0); d=ImageDraw.Draw(im,'RGBA')
    d.ellipse((cx-rr-10,yy-rr-10,cx+rr+10,yy+rr+10),fill=ring[:3]+(46,))
    d.ellipse((cx-rr,yy-rr,cx+rr,yy+rr),fill=(14,26,72,255),outline=ring+(255,) if len(ring)==3 else ring,width=6)
    if p>0.55: icon(d,kind,cx,yy,rr*0.5,col)
    LY.note('icon',kind,(cx-r,cy-r,cx+r,cy+r),g)
    if txt and p>0.5: label(im,txt,cx,int(cy+r+34),g,t0+0.15,'c',lab_sz)
def person_dots(im,g,t0,n,cx,cy,rad,seed=3,col=None,dur=1.6,size=15):
    """generic people (head + shoulders, no faces) streaming in from the edges and settling on a ring"""
    if g<t0: return
    rr=random.Random(seed); d=ImageDraw.Draw(im,'RGBA')
    for i in range(n):
        a=2*math.pi*i/n+rr.uniform(-0.1,0.1); r_=rad*rr.uniform(0.85,1.12); dl=rr.uniform(0,0.7)
        u=eoe((g-t0-dl)/dur)
        if u<=0: continue
        sx,sy=cx+math.cos(a)*900,cy+math.sin(a)*1100; tx,ty=cx+math.cos(a)*r_,cy+math.sin(a)*r_*0.8
        x=sx+(tx-sx)*u; y=sy+(ty-sy)*u+3*math.sin(g*3+i)
        c=(col or [YEL,WHITE,(120,200,255),(255,150,90)][i%4])+(int(255*cl(u*2)),); s=size
        d.ellipse((x-s*0.55,y-s*1.4,x+s*0.55,y-s*0.3),fill=c); d.chord((x-s,y-s*0.2,x+s,y+s*1.8),180,360,fill=c)
def kinetic(im,txt,cx,y,sz,g,t0,col=YEL,step=0.06):
    """letters drop in one by one with overshoot (kinetic type)"""
    if g<t0: return
    f=font(sz,'Bold'); w=f.getlength(txt); x=cx-w/2; d=ImageDraw.Draw(im)
    LY.note('text',txt,(cx-w/2,y-sz*0.6,cx+w/2,y+sz*0.6),g)
    for k,ch in enumerate(txt):
        cw=f.getlength(ch); u=eb((g-t0-k*step)/0.4)
        if u>0: d.text((x+cw/2,y-(1-cl(u))*120+4*math.sin(g*9+k)),ch,font=f,fill=col,anchor='mm')
        x+=cw
SRC={}
# ------------------------------------------------------------------ 10 helpers: evidence cards (real screenshots from github-pages)
def icon10(d,kind,cx,cy,u,col,bg=(14,26,72)):
    """10 icons: AI chip, pause, magnifier, rewind; falls back to icon()"""
    w_=max(3,int(u*0.2))
    if kind=='ai':
        d.rounded_rectangle((cx-u*0.7,cy-u*0.7,cx+u*0.7,cy+u*0.7),radius=int(u*0.18),fill=col)
        for k in (-0.4,0,0.4):
            for s in (-1,1):
                d.line((cx+k*u,cy+s*u*0.7,cx+k*u,cy+s*u*0.98),fill=col,width=w_); d.line((cx+s*u*0.7,cy+k*u,cx+s*u*0.98,cy+k*u),fill=col,width=w_)
        d.text((cx,cy+2),'AI',font=font(max(8,int(u*0.8)),'Bold'),fill=bg,anchor='mm')
    elif kind=='pause':
        d.rounded_rectangle((cx-u*0.55,cy-u*0.75,cx-u*0.15,cy+u*0.75),radius=int(u*0.1),fill=col)
        d.rounded_rectangle((cx+u*0.15,cy-u*0.75,cx+u*0.55,cy+u*0.75),radius=int(u*0.1),fill=col)
    elif kind=='magnifier':
        d.ellipse((cx-u*0.8,cy-u*0.8,cx+u*0.4,cy+u*0.4),outline=col,width=int(w_*1.4))
        d.line((cx+u*0.25,cy+u*0.25,cx+u*0.9,cy+u*0.9),fill=col,width=int(w_*2))
    elif kind=='rewind':
        d.polygon([(cx-u*0.95,cy),(cx-u*0.05,cy-u*0.65),(cx-u*0.05,cy+u*0.65)],fill=col)
        d.polygon([(cx-u*0.05,cy),(cx+u*0.85,cy-u*0.65),(cx+u*0.85,cy+u*0.65)],fill=col)
    else: icon(d,kind,cx,cy,u,col,bg)
def disc10(im,cx,cy,r,g,t0,kind,txt=None,col=YEL,ring=YEL,lab_sz=30,bob=True):
    if g<t0: return
    cue(t0,'pop',-2)
    p=eb((g-t0)/0.55); rr=int(r*cl(p,0.02,1.12)); yy=cy+(6*math.sin(g*2.4+cx*0.01) if bob else 0); d=ImageDraw.Draw(im,'RGBA')
    d.ellipse((cx-rr-10,yy-rr-10,cx+rr+10,yy+rr+10),fill=ring[:3]+(46,))
    d.ellipse((cx-rr,yy-rr,cx+rr,yy+rr),fill=(14,26,72,255),outline=ring[:3]+(255,),width=6)
    if p>0.55: icon10(d,kind,cx,yy,rr*0.5,col)
    LY.note('icon',kind,(cx-r,cy-r,cx+r,cy+r),g)
    if txt and p>0.5: label(im,txt,cx,int(cy+r+34),g,t0+0.15,'c',lab_sz)
def _hl_overlay(sz,rects,a,g,rad=12):
    ov=Image.new('RGBA',sz,(6,18,40,int(130*a))); d=ImageDraw.Draw(ov); pul=3*math.sin(g*6)
    for r in rects: d.rounded_rectangle((r[0]-pul,r[1]-pul,r[2]+pul,r[3]+pul),radius=rad,fill=(0,0,0,0))
    for r in rects: d.rounded_rectangle((r[0]-pul,r[1]-pul,r[2]+pul,r[3]+pul),radius=rad,outline=GOLD+(int(255*a),),width=4)
    return ov
def tagpill(im,txt,x,y,g,t0,fill=YEL,tc=INK,sz=26):
    if g<t0: return
    f=font(sz,'Bold'); w=int(f.getlength(txt))+40; h=int(sz*1.7)
    L=glass(w,h,h//2,fill+(255,),fill+(255,)).copy(); ImageDraw.Draw(L).text((w//2,h//2+1),txt,font=f,fill=tc,anchor='mm')
    LY.note('label',txt,(x,y,x+w,y+h),g); pa(im,L,int(x),int(y),cl(eoe((g-t0)/0.4)*2))
def evcard(im,key,view,g,t0,x=70,y=560,w=800,h=500,hls=(),maxy=None,tag=None,al=1.0):
    """an evidence card: a real screenshot inside a glass frame, the camera moving inside it.
    view=(sx0, sy0, sw): source top-left and width shown (height follows the card). Rows past maxy are never shown
    (e.g. the real name under the Facebook post). hls=[(ta,tb,[source rects])] dim the rest + gold outline"""
    if g<t0: return
    p=eb((g-t0)/0.6); img=V2.src(key); iw,ih=img.size; pad=12; cw,ch=w-2*pad,h-2*pad
    sx0,sy0,sw=view; sh=sw*ch/cw; lim=min(ih,maxy or ih)
    sx0=cl(sx0,0,max(0,iw-sw)); sy0=cl(sy0,0,max(0,lim-sh))
    c=Image.new('RGB',(cw,ch),(24,25,28)); k=cw/sw
    vis=img.crop((int(sx0),int(sy0),int(min(iw,sx0+sw)),int(min(lim,sy0+sh))))
    if vis.width>0 and vis.height>0: c.paste(vis.resize((max(1,int(vis.width*k)),max(1,int(vis.height*k))),Image.BICUBIC),(0,0))
    c=c.convert('RGBA')
    for (ta,tb,rects) in hls:
        a=min(eoe((g-ta)/0.35),eoe((tb-g)/0.3))
        if a>0.01: c.alpha_composite(_hl_overlay(c.size,[((r[0]-sx0)*k,(r[1]-sy0)*k,(r[2]-sx0)*k,(r[3]-sy0)*k) for r in rects],a,g))
    L=glass(w,h,30,(14,26,72,240),YEL+(255,)).copy()
    m=Image.new('L',(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle((0,0,cw-1,ch-1),radius=20,fill=255)
    L.paste(c,(pad,pad),m)
    LY.note('card',key,(x,y,x+w,y+h),g)
    pa(im,L,x,int(y+(1-cl(p))*260),cl(p*2)*al)
    if tag: tagpill(im,tag,x+24,int(y-22+(1-cl(p))*260),g,t0+0.2)
def loupe(im,key,rect,g,t0,t1,cx,cy,scale=3.5,maxw=700,src=None):
    """magnifier callout: the source rect of a screenshot enlarged (the evidence must be readable on a phone, a full
    screenshot on a card is ~13 px text), gold frame, pops in at t0 and out at t1; src=(x,y) on canvas = where that
    rect sits in the card: a gold leader line joins them"""
    if not (t0<=g<=t1+0.25): return
    if g<t0+0.05: cue(t0,'blip',-3)
    p=eb((g-t0)/0.4); q=1-eoe((g-t1)/0.25) if g>t1 else 1.0
    s_=V2.src(key).crop(rect); k=min(scale,maxw/s_.width); s_=s_.resize((max(1,int(s_.width*k)),max(1,int(s_.height*k))),Image.LANCZOS)
    pad=14; w,h=s_.width+2*pad,s_.height+2*pad
    L=glass(w,h,22,(250,250,246,255),YEL+(255,)).copy(); L.paste(s_,(pad,pad))
    ImageDraw.Draw(L).rounded_rectangle((2,2,w-3,h-3),radius=22,outline=YEL+(255,),width=6)
    if src:
        d=ImageDraw.Draw(im,'RGBA'); a=int(230*cl(p*2)*q); d.line((src[0],src[1],cx,cy),fill=YEL+(a,),width=5)
        d.ellipse((src[0]-9,src[1]-9,src[0]+9,src[1]+9),fill=YEL+(a,))
    sc=max(0.05,0.7+0.3*cl(p,0,1.05)); r=L.resize((max(1,int(w*sc)),max(1,int(h*sc))),Image.BILINEAR) if abs(sc-1)>0.01 else L
    sh=Image.new('RGBA',r.size,(0,0,0,0)); sh.putalpha(r.getchannel('A').point(lambda v:int(v*0.5))); sh=sh.filter(ImageFilter.GaussianBlur(10))
    LY.note('card','loupe',(cx-w/2,cy-h/2,cx+w/2,cy+h/2),g)
    pa(im,sh,int(cx-r.width/2+6),int(cy-r.height/2+12),cl(p*2)*q); pa(im,r,int(cx-r.width/2),int(cy-r.height/2),cl(p*2)*q)
_PL={}
def polaroid(im,key,box,cx,cy,pw,rot,g,t0,hls=(),cap=None,al=1.0,out=None):
    """a printed screenshot: white frame with a caption strip, slight tilt, soft shadow; pops in; out=(t,dx,dy) flies away"""
    if g<t0: return
    k_=(key,box,pw)
    if k_ not in _PL:
        s=V2.src(key).crop(box); _PL[k_]=s.resize((pw,int(s.height*pw/s.width)),Image.LANCZOS)
    s=_PL[k_].convert('RGBA'); kk=pw/(box[2]-box[0])
    for (ta,tb,rects) in hls:
        a=min(eoe((g-ta)/0.35),eoe((tb-g)/0.3))
        if a>0.01: s.alpha_composite(_hl_overlay(s.size,[((r[0]-box[0])*kk,(r[1]-box[1])*kk,(r[2]-box[0])*kk,(r[3]-box[1])*kk) for r in rects],a,g,8))
    m=14; capH=56 if cap else 14
    F=Image.new('RGBA',(pw+2*m,s.height+m+capH),(250,250,246,255)); F.paste(s,(m,m))
    if cap: ImageDraw.Draw(F).text((F.width//2,s.height+m+capH//2),cap,font=_fit(cap,28,pw),fill=INK,anchor='mm')
    p=eb((g-t0)/0.6); r_=rot+2.0*math.sin(g*1.3+cx*0.01)
    dx=dy=0; a=cl(p*2)*al
    if out and g>=out[0]:
        v=eoe((g-out[0])/0.6); dx,dy=out[1]*v,out[2]*v; a*=1-v
    sc=max(0.05,0.6+0.4*cl(p,0,1.05))
    if abs(sc-1)>0.01: F=F.resize((max(1,int(F.width*sc)),max(1,int(F.height*sc))),Image.BILINEAR)
    R=F.rotate(r_,Image.BICUBIC,expand=True)
    sh=Image.new('RGBA',R.size,(0,0,0,0)); sh.putalpha(R.getchannel('A').point(lambda v:int(v*0.45))); sh=sh.filter(ImageFilter.GaussianBlur(10))
    LY.note('card',key,(cx-F.width/2+dx,cy-F.height/2+dy,cx+F.width/2+dx,cy+F.height/2+dy),g)
    pa(im,sh,int(cx-R.width/2+dx+8),int(cy-R.height/2+dy+14),a); pa(im,R,int(cx-R.width/2+dx),int(cy-R.height/2+dy),a)
def comet(im,a,b,g,t0,t1,period=1.3,col=YEL,r=34):
    """a glowing head with a trail running a -> b again and again (anti-diam on a static diagram)"""
    if not (t0<=g<=t1): return
    d=ImageDraw.Draw(im,'RGBA'); u=((g-t0)/period)%1
    for k in range(7):
        v=u-k*0.035
        if v<0: continue
        e=eio3(v); x=a[0]+(b[0]-a[0])*e; y=a[1]+(b[1]-a[1])*e-40*math.sin(math.pi*e); rr=r*(1-k*0.12)
        d.ellipse((x-rr*1.8,y-rr*1.8,x+rr*1.8,y+rr*1.8),fill=col+(int(40*(1-k/7)),)); d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=col+(int(235*(1-k/7)),))
def orbit(im,cx,cy,g,t0,kinds,rx=250,ry=150,r=42,sp=1.1,t1=None):
    if g<t0 or (t1 and g>t1): return
    d=ImageDraw.Draw(im,'RGBA')
    for k,kind in enumerate(kinds):
        if g<t0+k*0.25: continue
        p=eb((g-t0-k*0.25)/0.45); a=k*2*math.pi/len(kinds)+g*sp; x=cx+math.cos(a)*rx; y=cy+math.sin(a)*ry; rr=int(r*cl(p,0.05,1.1))
        d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=(14,26,72,255),outline=YEL+(255,),width=4); icon10(d,kind,x,y,rr*0.5,YEL)
_ST={}
def sticker(im,txt,cx,cy,g,t0,rot=-8,fill=YEL,tc=INK,sz=58,t_out=None,strike=None,sfx=True):
    """die-cut sticker (white border), slaps on with overshoot; strike = time a red line crosses it; t_out = knocked off"""
    if g<t0: return
    if sfx: cue(t0,'pop',-2)
    k=(txt,fill,tc,sz)
    if k not in _ST:
        f=font(sz,'Bold'); w=int(f.getlength(txt))+int(sz*1.2); h=int(sz*1.7); b=10; S=2
        L=Image.new('RGBA',((w+2*b)*S,(h+2*b)*S),(0,0,0,0)); d=ImageDraw.Draw(L)
        d.rounded_rectangle((0,0,(w+2*b)*S-1,(h+2*b)*S-1),radius=(h//2+b)*S,fill=(255,255,255,255))
        d.rounded_rectangle((b*S,b*S,(w+b)*S,(h+b)*S),radius=h//2*S,fill=fill+(255,))
        L=L.resize((w+2*b,h+2*b),Image.LANCZOS); ImageDraw.Draw(L).text(((w+2*b)//2,(h+2*b)//2+2),txt,font=f,fill=tc,anchor='mm'); _ST[k]=L
    L=_ST[k].copy()
    if strike is not None and g>=strike:
        u=eoe((g-strike)/0.3); d=ImageDraw.Draw(L); d.line((14,L.height*0.62,14+(L.width-28)*u,L.height*0.38),fill=(220,40,40,255),width=12)
    u=g-t0; s=max(0.05,1.5-0.5*eb(u/0.35)) if u<0.35 else 1.0; a=cl(u*5)
    dx=dy=0; r=rot+1.5*math.sin(g*2+cx)
    if t_out is not None and g>=t_out:
        v=eoe((g-t_out)/0.5); dx=(1 if cx>540 else -1)*900*v; dy=-200*v; r+=60*v*(1 if cx>540 else -1); a*=1-v*0.7
    if abs(s-1)>0.01: L=L.resize((max(1,int(L.width*s)),max(1,int(L.height*s))),Image.BILINEAR)
    R=L.rotate(r,Image.BICUBIC,expand=True)
    if t_out is None or g<t_out: LY.note('label',txt,(cx-L.width/2,cy-L.height/2,cx+L.width/2,cy+L.height/2),g)
    pa(im,R,int(cx-R.width/2+dx),int(cy-R.height/2+dy),a)
_APP={}
def app_icon(sz):
    """the 2019 Kamus Bahasa Sambas launcher icon, cut from the Play Store screenshot"""
    if sz not in _APP:
        s=V2.src('store').crop((10,18,122,130)).resize((sz,sz),Image.LANCZOS).convert('RGBA')
        m=Image.new('L',(sz*3,sz*3),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sz*3-1,sz*3-1),radius=sz*3//5,fill=255)
        s.putalpha(m.resize((sz,sz),Image.LANCZOS)); _APP[sz]=s
    return _APP[sz]
def appicon(im,cx,cy,sz,g,t0,grey=0.0):
    if g<t0: return
    cue(t0,'pop',-2)
    p=eb((g-t0)/0.55); s=max(0.05,cl(p,0,1.1)); L=app_icon(sz)
    if grey>0:
        a=np.asarray(L).astype(np.float32); l=a[...,:3].mean(-1,keepdims=True); a[...,:3]=a[...,:3]*(1-grey)+l*grey*0.7; L=Image.fromarray(a.astype(np.uint8))
    r=L.resize((max(1,int(sz*s)),max(1,int(sz*s))),Image.BILINEAR) if abs(s-1)>0.01 else L
    LY.note('icon','app',(cx-sz/2,cy-sz/2,cx+sz/2,cy+sz/2),g)
    pa(im,r,int(cx-r.width/2),int(cy-r.height/2+5*math.sin(g*2.2)))
def repo_card2(im,g,t0,y,x=70,w=780,h=132):
    if g<t0: return
    cue(t0,'pop',-2)
    p=eb((g-t0)/0.5); L=glass(w,h,30).copy(); d=ImageDraw.Draw(L)
    d.ellipse((24,26,104,106),fill=YEL); icon(d,'code',64,66,26,INK,YEL)
    d.text((130,50),'sambasku/mobile-v1',font=font(36,'Bold'),fill=WHITE,anchor='lm')
    d.text((130,96),'arsip kode versi pertama  ·  Mar-Apr 2019',font=font(24,'Medium'),fill=SOFT,anchor='lm')
    f=font(24,'Bold'); tw=int(f.getlength('Archived'))+34; d.rounded_rectangle((w-tw-24,30,w-24,78),radius=24,fill=(120,128,150)); d.text((w-24-tw//2,54),'Archived',font=f,fill=WHITE,anchor='mm')
    LY.note('card','repo',(x,y,x+w,y+h),g)
    pa(im,L,int(x+(1-cl(p))*500),y,cl(p*2))
def comment_card(im,g,t0,t_chip,l1,l2):
    """closing question that invites comments (narration rule): stays on screen until the last frame"""
    if g>=t0: cue(t0,'pop')
    p=eb((g-t0)/0.6)
    if g<t0: return
    w,h=720,300; x=480-w//2; y=760
    Lc=glass(w,h,36).copy(); d=ImageDraw.Draw(Lc)
    d.rounded_rectangle((w//2-34,20,w//2+34,68),radius=14,fill=YEL); d.polygon([(w//2-16,64),(w//2+6,64),(w//2-20,86)],fill=YEL)
    for k in (-16,0,16): d.ellipse((w//2+k-5,39,w//2+k+5,49),fill=INK)
    f=_fit(l1,44,w-70)
    d.text((w//2,126),l1,font=f,fill=WHITE,anchor='mm'); d.text((w//2,182),l2,font=f,fill=WHITE,anchor='mm')
    LY.note('card','komentar',(x+35,y+100,x+w-35,y+210),g)
    pa(im,Lc,x,int(y+(1-cl(p))*200),cl(p*2))
    ychip(im,'Tulis di komentar ya!',480,y+206,g,t_chip,44)
# ------------------------------------------------------------------ S0  0 - 7.75  hook: Arman "paling aplikasi FOMO" -> DEMNNNN BRO!!!!
def S0(g):
    im=bg4(g,'navy')
    htxt(im,'SambasKu?',540,HY,64,g,-0.3) if g<2.84 else htxt(im,'Cuma FOMO?',540,HY,66,g,2.84)
    sticker(im,'FOMO?',760,620,g,2.84,-9,t_out=6.2)
    sticker(im,'ikut tren AI?',640,800,g,4.44,6,WHITE,INK,50,t_out=6.25)
    if g<2.84: sticker(im,'aplikasi',740,640,g,2.36,-4,(120,200,255),INK,46,sfx=False)
    if g<5.9: qbubble(im,850,560,g,1.1,50)
    say(im,'SambasKu? Ah, paling aplikasi FOMO. Ikut-ikutan tren AI.',g,0.0,5.6,w=540)
    demn(im,g,6.13,cx=600,cy=720)
    return im
# ------------------------------------------------------------------ S1  7.75 - 15.67  "eksekusinya memang teknologi baru, itu betul. Tapi..."
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    if g<12.12:
        htxt(im,'Eksekusinya?',540,HY,62,g,ts+0.2)
        orbit(im,540,700,g,9.3,['code','chat','pen','book'])
        disc10(im,540,700,120,g,8.84,'ai','teknologi baru')
        if g>=11.05: tickpill(im,'itu betul',360,CY-6,g,11.05,sz=34)
    else:
        htxt(im,'Tapi sebelum menilai...',540,HY,56,g,12.12)
        # the magnifier sweeps over a faint dotted trail = "jejak"
        d=ImageDraw.Draw(im,'RGBA')
        for k in range(9):
            x=150+k*90; y=760+40*math.sin(k*0.9); a=int(170*cl((g-12.6-k*0.08)*3))
            if a>0: d.ellipse((x-14,y-9,x+14,y+9),fill=(255,214,70,a)); d.ellipse((x+20-14,y-30-9,x+20+14,y-30+9),fill=(255,214,70,a//2))
        if g>=13.64:
            u=eio3((g-13.64)/1.6); mx=180+560*u; my=720+30*math.sin(g*3)
            ring=d.ellipse((mx-90,my-90,mx+90,my+90),fill=(255,255,255,40)); icon10(d,'magnifier',mx+20,my+20,110,WHITE)
        if g>=14.22: ychip(im,'buka jejaknya',540,CY,g,14.22,54)
    return im
# ------------------------------------------------------------------ S2  15.67 - 24.05  rewind to 2019: "Kamus Bahasa Sambas"
def S2(g):
    ts=BND[2]; im=bg4(g,'navy'); d=ImageDraw.Draw(im,'RGBA')
    if g<19.3:
        htxt(im,'Mundur ke...',540,HY,62,g,ts+0.4)
        u=eio3((g-16.4)/1.4); yr=round(2026-7*u) if g>=16.4 else 2026
        if 16.3<=g<17.9:                         # rewind: scanlines + double-triangle
            for k in range(10):
                yy=((g*900+k*190)%1100)+420; d.rectangle((0,yy,W,yy+6),fill=(255,255,255,26))
            icon10(d,'rewind',540,560,60,YEL)
        s=(1+0.12*eb((g-17.30)/0.4))*(1+0.18*eio3((g-17.7)/1.6)) if g>=17.30 else 1.0
        f=font(int(230*s),'Bold'); d.text((540,800),str(yr),font=f,fill=YEL if g>=17.3 else WHITE,anchor='mm')
        LY.note('text','year',(540-260,800-120,540+260,800+120),g)
        burst(im,540,800,g,17.32,18,300)
    elif g<21.3:
        htxt(im,'Namanya belum...',540,HY,60,g,19.43)
        logo_w(im,int(540+(9*math.sin(g*40)*math.exp(-3*(g-20.2)) if g>=20.2 else 0)),640,180,g,19.43)
        if g>=20.2:
            u=eoe((g-20.2)/0.35); d.line((300,620,300+480*u,620+240*u),fill=(230,50,50,255),width=16)
            if g>=20.35: d.line((780,620,780-480*cl((g-20.35)/0.35),620+240*cl((g-20.35)/0.35)),fill=(230,50,50,255),width=16)
    else:
        htxt(im,'Namanya',540,HY,62,g,21.42)
        appicon(im,540,760,260,g,21.6)
        if g>=21.96: ychip(im,'Kamus Bahasa Sambas',540,CY,g,21.96,60)
        burst(im,540,760,g,22.0,16,280)
    header(im,1,'Jejak 2019',g,ts+0.1); lockw(im,g,ts+0.2)
    return im
# ------------------------------------------------------------------ S3  24.05 - 34.23  the 2019 app screen: bersin -> kasek; Santri
BETA_IN=(12,183,402,330); BETA_OUT=(12,345,402,492)
def S3(g):
    ts=BND[3]; im=bg4(g,'navy')
    htxt(im,'Tampilannya sederhana',540,HY,58,g,24.28) if g<30.9 else htxt(im,'Sudah ada dari 2019',540,HY,58,g,30.9)
    hls=[(24.78,26.0,[(4,40,411,575)]),(26.10,27.55,[BETA_IN]),(27.62,29.3,[BETA_OUT]),(29.32,30.15,[BETA_IN]),(30.16,34.5,[BETA_OUT])]
    u=eio3((g-30.7)/0.6)                         # Santri speaks: the print shrinks to the right
    pw=int(412-192*u); cx=540+205*u; cy=838-78*u        # big print (412 px: fills y 530..1140 between chip and captions) until Santri needs the room
    polaroid(im,'kbeta',(0,30,415,575),cx,cy,pw,-3,g,ts+0.1,hls,'Kamus Sambas, 2019')
    chip_seq(im,[(26.10,'ketik kata Indonesia'),(27.62,'keluar kata Sambas'),(29.32,'bersin?'),(30.16,'kasek!')],540,CY,g,50,[(WHITE,INK),(YEL,INK),(WHITE,INK),(YEL,INK)])
    say(im,'Udah ade dari 2019 rupenye, Wak?',g,31.26,34.0,w=500)
    header(im,1,'Jejak 2019',g,ts+0.1); lockw(im,g,ts+0.2)
    return im
# ------------------------------------------------------------------ S4  34.23 - 48.94  the Facebook post of 8 March 2019 (bukti 1)
FB_DATE=(58,36,154,54); FB_PAGE=(60,15,172,36); FB_ASK=(8,250,678,305); FB_800=(545,411,640,433)
def S4(g):
    ts=BND[4]; im=bg4(g,'navy')
    htxt(im,'Betul!',540,HY,66,g,ts+0.25) if g<35.62 else htxt(im,'Facebook, 8 Maret 2019',540,HY,54,g,35.62)
    ks=[(ts,(0,0,685)),(35.6,(0,0,685)),(36.4,(20,0,330)),(38.4,(0,20,685)),(39.4,(0,0,420)),(41.4,(40,10,380)),(42.2,(0,200,685)),
        (45.4,(20,225,620)),(46.4,(300,330,390)),(49.5,(300,340,390))]
    hls=[(35.92,38.4,[FB_DATE]),(39.6,41.4,[FB_PAGE]),(42.56,45.5,[FB_ASK]),(47.4,49.5,[FB_800])]
    evcard(im,'fb',vk(g,ks),g,ts+0.1,y=590,h=470,hls=hls,maxy=450,tag='BUKTI 1')
    chip_seq(im,[(37.2,'aplikasinya dibagikan'),(42.56,'warga diajak menyumbang kata'),(47.56,'baru sekitar 800 kata')],540,CY,g,48,[(WHITE,INK),(YEL,INK),(YEL,INK)])
    loupe(im,'fb',(0,0,180,58),g,36.0,38.3,470,960,4.0)               # Bahase Sambas + 8 Maret 2019
    loupe(im,'fb',(436,408,642,436),g,47.6,49.2,470,960,3.2)           # "... lebih kurang 800an"
    header(im,1,'Jejak 2019',g,ts+0.1); lockw(im,g,ts+0.2)
    return im
# ------------------------------------------------------------------ S5  48.94 - 62.56  Play Store 1.4.2 (bukti 2)
ST_VER=(144,84,338,106); ST_TITLE=(145,18,465,58); ST_KONTRIB=(410,310,604,650); ST_KRITIK=(610,310,805,650)
ST_500=(112,146,202,194); ST_47=(4,146,84,194)
def S5(g):
    ts=BND[5]; im=bg4(g,'navy')
    htxt(im,'Akhir Maret 2019',540,HY,60,g,49.14) if g<53.26 else htxt(im,'Menu kontribusi',540,HY,60,g,53.26) if g<56.72 else htxt(im,'Diunduh & dinilai',540,HY,58,g,56.72)
    ks=[(ts,(0,0,907)),(49.6,(0,0,907)),(50.4,(0,0,500)),(51.8,(0,0,500)),(52.6,(0,0,907)),(53.6,(0,0,907)),(54.3,(400,300,420)),
        (56.6,(400,300,420)),(57.4,(0,120,380)),(62.6,(30,150,300))]
    hls=[(49.8,51.9,[ST_VER]),(51.98,53.3,[ST_TITLE]),(54.48,55.9,[ST_KONTRIB]),(55.92,57.0,[ST_KRITIK]),(57.86,60.5,[ST_500]),(60.56,62.8,[ST_47])]
    evcard(im,'store',vk(g,ks),g,ts+0.1,y=590,h=470,hls=hls,tag='BUKTI 2')
    loupe(im,'store',(140,80,345,110),g,49.9,51.8,470,960,3.2)          # 1.4.2 · 31 Mar 2019
    loupe(im,'store',(0,140,210,198),g,57.9,62.4,470,960,3.2)           # 4,7 / 500+
    chip_seq(im,[(49.8,'versi 1.4.2'),(51.98,'terbit di Play Store'),(54.48,'kontribusi kosakata'),(55.92,'kritik & saran'),
                 (57.86,'500+ unduhan'),(60.56,'nilai 4,7')],540,CY,g,50,[(WHITE,INK),(YEL,INK)])
    if g>=60.56:
        d=ImageDraw.Draw(im)
        for k in range(5): sparkle(d,560+k*62,1010+6*math.sin(g*5+k),int(16*cl((g-60.56-k*0.08)*4)) if g>=60.56+k*0.08 else 0,YEL)
        burst(im,700,1000,g,60.6,14,180)
    header(im,1,'Jejak 2019',g,ts+0.1); lockw(im,g,ts+0.2)
    return im
# ------------------------------------------------------------------ S6  62.56 - 77.61  Napi + timeline 2019 -> ChatGPT 2022 (3+ taon)
TL_Y=740; TL_X0,TL_X1=250,820
def tl_node(im,x,top,sub,g,t0,col=YEL,dim=False):
    if g<t0: return
    cue(t0,'pop',-2); p=eb((g-t0)/0.5); d=ImageDraw.Draw(im,'RGBA'); r=int(26*cl(p,0.02,1.15))
    c=(150,160,190) if dim else col
    d.ellipse((x-r-10,TL_Y-r-10,x+r+10,TL_Y+r+10),fill=c+(50,)); d.ellipse((x-r,TL_Y-r,x+r,TL_Y+r),fill=c+(255,))
    if p>0.4:
        f=font(44,'Bold'); d.text((x,TL_Y-80),top,font=f,fill=WHITE if not dim else (170,178,200),anchor='mm')
        f2=font(26,'Bold'); d.text((x,TL_Y+70),sub,font=f2,fill=SOFT if not dim else (150,158,180),anchor='mm')
        hw=max(f.getlength(top),f2.getlength(sub))/2; LY.note('text',top,(x-hw,TL_Y-105,x+hw,TL_Y+90),g)
def S6(g):
    ts=BND[6]; im=bg4(g,'navy'); d=ImageDraw.Draw(im,'RGBA')
    if g<66.19: htxt(im,'Zaman itu...',540,HY,62,g,ts+0.3)
    elif g<72.79: htxt(im,'ChatGPT? akhir 2022',540,HY,58,g,66.19)
    else: htxt(im,'Kamus Bahase Sambas',540,HY,58,g,72.79)
    p=eoe((g-ts-0.2)/0.8); d.line((TL_X0-60,TL_Y,TL_X0-60+(TL_X1-TL_X0+120)*p,TL_Y),fill=(96,130,225,255),width=8)
    tl_node(im,TL_X0,'2019','Kamus Bahasa Sambas',g,ts+0.4)
    if g>=64.74 and g<66.6:                      # "sian AI": a greyed AI chip with a question mark over 2019
        icon10(d,'ai',TL_X0+190,TL_Y-150,44,(150,160,190)); d.text((TL_X0+260,TL_Y-190),'?',font=font(60,'Bold'),fill=(150,160,190),anchor='mm')
    if g>=67.2:
        tl_node(im,TL_X1,'2022','ChatGPT muncul',g,67.2,(120,200,255))
    if g>=70.86: d.text((TL_X1,TL_Y-150),'akhir',font=font(30,'Bold'),fill=(120,200,255),anchor='mm')
    comet(im,(TL_X0,TL_Y),(TL_X1,TL_Y),g,63.0,66.1,1.0,(150,160,190),26)
    comet(im,(TL_X0,TL_Y),(TL_X1,TL_Y),g,67.4,72.6,1.3,(120,200,255))
    if g>=73.3:                                  # the gap fills: the dictionary was already running (its icon walks it)
        u=eio3((g-73.3)/1.8); d.line((TL_X0,TL_Y,TL_X0+(TL_X1-TL_X0)*u,TL_Y),fill=YEL+(255,),width=14)
        if g<76.9:
            x=TL_X0+(TL_X1-TL_X0)*eio3(cl((g-73.3)/1.8))
            L=app_icon(96); pa(im,L,int(x-48),int(TL_Y-170-14*abs(math.sin(g*7))))
    if g>=75.7:
        y=TL_Y+150; d.line((TL_X0,y,TL_X1,y),fill=YEL+(255,),width=5); d.line((TL_X0,y-18,TL_X0,y+18),fill=YEL+(255,),width=5); d.line((TL_X1,y-18,TL_X1,y+18),fill=YEL+(255,),width=5)
        ychip(im,'labeh dari 3 taon!',540,y+24,g,75.7,56)
    say(im,'Jaman itok maseh sian AI, Wak!',g,63.18,65.95,w=480)
    header(im,2,'Garis waktu',g,ts+0.1); lockw(im,g,ts+0.2)
    return im
# ------------------------------------------------------------------ S7  77.61 - 89.2  stopped -> 2026 SambasKu -> "ikut tren?"
def S7(g):
    ts=BND[7]; im=bg4(g,'navy'); d=ImageDraw.Draw(im,'RGBA')
    if g<81.32: htxt(im,'Lalu sempat berhenti',540,HY,58,g,78.28)
    elif g<86.66: htxt(im,'2026: hidup lagi',540,HY,62,g,81.32)
    else: htxt(im,'Jadi, ikut tren?',540,HY,62,g,86.66)
    grey=cl((g-79.66)/0.8)
    appicon(im,300,700,190,g,ts+0.2,grey)
    if g>=79.9:
        disc10(im,300,900,44,g,79.9,'pause',None,(190,198,220),(150,160,190),bob=False)
        if g<81.6:
            for k in range(3):                   # "z z z"
                u=((g-79.9)*0.8+k/3)%1; d.text((390+u*60,620-u*110),'z',font=font(int(30+20*u),'Bold'),fill=(200,210,240,int(230*(1-u))),anchor='mm')
    if 79.9<=g<81.58:                            # years go by while it is stopped
        yr=2020+min(5,int((g-79.9)/0.28)); f=font(96,'Bold'); x,y=760,700
        d.rounded_rectangle((x-150,y-95,x+150,y+95),radius=26,fill=(30,44,96,255),outline=(150,160,190,255),width=5)
        d.rectangle((x-150,y-95,x+150,y-55),fill=(150,160,190,255)); d.text((x,y+20),str(yr),font=f,fill=(200,210,240),anchor='mm')
        LY.note('icon','calendar',(x-150,y-95,x+150,y+95),g)
    if g>=81.58:
        dotted(im,(420,700),(640,700),g,81.58,0.5,cnt=3)
        if g<85.0:
            for k in range(2):
                u=((g-81.58)*0.9+k*0.5)%1; rr=70+170*u; d.ellipse((760-rr,700-rr*0.75,760+rr,700+rr*0.75),outline=YEL+(int(200*(1-u)),),width=6)
        if g<85.0: d.text((760,700),'2026',font=font(int(96*cl(eb((g-81.58)/0.4),0.05,1.1)),'Bold'),fill=YEL,anchor='mm')
        else:
            logo_w(im,760,630,140,g,85.0,(85.3,0.9)); burst(im,760,700,g,85.05,16,220)
            label(im,'nama baru',760,860,g,85.2,'c',32)
    if g>=87.16: qbubble(im,880,520,g,87.16,48)
    if g>=88.16: sticker(im,'ikut tren?',540,1010,g,88.16,-5,WHITE,INK,50)
    header(im,2,'Garis waktu',g,ts+0.1); lockw(im,g,ts+0.2)
    return im
# ------------------------------------------------------------------ S8  89.2 - 102.12  INAMA SYUDUDU! niat 2019, AI = alat
def S8(g):
    ts=BND[8]; im=bg4(g,'navy')
    bigchip(im,'INAMA SYUDUDU!',HY+10,g,89.57,78) if g<92.21 else htxt(im,'Niat vs alat',540,HY,64,g,92.21)
    if g<92.2: sticker(im,'ikut tren?',540,760,g,ts-0.05,-5,WHITE,INK,64,strike=89.65,t_out=91.5,sfx=False)
    sc_n=1+0.18*eio3((g-100.47)/0.5) if g>=100.47 else 1.0
    orbit(im,320,720,g,92.5,['book','chat','pen'],180,130,30,1.4,94.6)
    if g>=92.21: disc10(im,320,720,int(112*sc_n),g,92.21,'heart','Niat: 2019',bob=False)
    if g>=94.44: disc10(im,760,720,112,g,94.44,'ai','Alat: AI',col=(120,200,255),ring=(120,200,255),bob=False)
    comet(im,(760,720),(320,720),g,95.0,98.9,1.0,(120,200,255),30)
    if g>=97.68:                                 # "lebih cepat": speed lines off the tool
        d=ImageDraw.Draw(im,'RGBA')
        for k in range(4):
            u=((g-97.68)*2+k/4)%1; y=640+k*50; d.line((880-60*u,y,880+40-60*u,y),fill=(120,200,255,int(220*(1-u))),width=6)
    if g>=92.21 and g<98.9: ychip(im,'sudah ada dari 2019' if g<94.44 else 'alat baru, lebih cepat',540,CY,g,92.21 if g<94.44 else 94.44,50,*((YEL,INK) if g<94.44 else (WHITE,INK)))
    chip_seq(im,[(98.9,'alatnya baru'),(100.47,'niatnya lama')],540,CY,g,56,[(WHITE,INK),(YEL,INK)]) if g>=98.9 else None
    return im
# ------------------------------------------------------------------ S9  102.12 - 106.75  Baim: "bukan FOMO, tapi senior!"
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    htxt(im,'Berarti...',540,HY,64,g,ts+0.2)
    sticker(im,'FOMO',740,640,g,103.72,-8,(120,200,255),INK,70,t_out=104.9,strike=104.02)
    if g>=105.18:
        sticker(im,'SENIOR!',640,830,g,105.18,6,YEL,INK,76); burst(im,640,830,g,105.2,18,260)
    say(im,'Berarti bukan FOMO, tapi senior!',g,102.41,106.2,w=470)
    return im
# ------------------------------------------------------------------ S10 106.75 - 117.31  all the traces are open; anyone can check
def S10(g):
    ts=BND[10]; im=bg4(g,'navy')
    htxt(im,'Semua jejaknya terbuka',540,HY,58,g,107.33) if g<114.47 else htxt(im,'Periksa sendiri',540,HY,62,g,114.47)
    polaroid(im,'kbeta',(0,30,415,575),290,750,200,-5,g,108.78,cap='screenshot')
    polaroid(im,'fb',(0,0,685,450),660,730,320,4,g,109.98,cap='postingan')
    repo_card2(im,g,111.42,960)
    chip_seq(im,[(108.78,'screenshot'),(109.98,'postingan'),(111.42,'arsip kode di GitHub')],540,CY,g,50,[(WHITE,INK),(WHITE,INK),(YEL,INK)])
    if g>=114.47:                                 # the magnifier passes over each proof, a check pops on it
        d=ImageDraw.Draw(im,'RGBA'); u=eio3((g-114.6)/1.8); mx=220+560*u; my=740-40*math.sin(math.pi*u)
        icon10(d,'magnifier',mx,my,90,WHITE)
        for k,(x,y,t) in enumerate(((370,600,115.3),(780,620,115.9),(820,980,116.4))):
            if g>=t: cue(t,'blip',-4); rr=int(30*cl(eb((g-t)/0.4),0.05,1.1)); d.ellipse((x-rr,y-rr,x+rr,y+rr),fill=(46,170,96,255)); glyph(d,'check',x,y,int(rr*0.6),WHITE)
    return im
# ------------------------------------------------------------------ S11 117.31 - 125.95  from 800 words to a kamus guarded together; BETULLL!
BETUL_T=124.0                     # crowd answer (crowd_betul cue): narration leaves 2.3 s after "BETUL?"
def S11(g):
    ts=BND[11]; im=bg4(g,'sun')
    htxt(im,'Dari 800 kata',540,HY,62,g,117.59) if g<119.06 else htxt(im,'jadi kamus bersama',540,HY,58,g,119.06)
    if g<119.06: counter(im,800,540,620,170,g,117.86,0.9,'',YEL)
    else:
        disc10(im,540,660,95,g,119.06,'book',None,bob=True)
        if g>=119.9: person_dots(im,g,119.9,16,540,660,200,seed=21,size=14)
    if g>=122.45: ychip(im,'BETUL APA BETUL?',540,CY,g,122.45,62,WHITE,INK)
    if 122.6<=g<BETUL_T: qbubble(im,930,600,g,122.6,46)
    crowd(im,g,[BETUL_T,BETUL_T+0.45],1000)
    if g>=BETUL_T:
        bigchip(im,'BETULLL!',790,g,BETUL_T,96)
        confetti(im,g,BETUL_T,1.4)
    return im
# ------------------------------------------------------------------ S12 125.95 - end  KEPROK ATUH! -> CTA + ajakan berkomentar
def cta_card(g):
    im=bg4(g,'sun'); confetti(im,g,126.14)
    ir,irx,iy=idle(g); p=eoe((g-CTA_T-0.3)/1.2); q=eio3((g-131.4)/0.6)
    if q<1: phone_crop(im,sshot('detail',(295,90,1.1)),540,700+iy+(1-p)*500+q*600,0.9,ir*0.4,irx,0,cl(p*3)*(1-q),fade=(1170,1250))
    logo_w(im,540,300,150,g,CTA_T-1.0)
    htxt(im,'Cari SambasKu',540,486,64,g,128.4,dur=0.7)
    ychip(im,'lihat sendiri jejaknya',540,590,g,129.78,46)
    comment_card(im,g,131.69,134.38,'Dulu kamu pernah pakai','Kamus Bahasa Sambas?')
    return im
def S12(g):
    ts=BND[12]; im=bg4(g,'sun'); confetti(im,g,126.14)
    logo_w(im,540,300,190,g,ts+0.05,(ts+0.5,0.9))
    bigchip(im,'KEPROK ATUH!',600,g,126.14,88)
    crowd(im,g,[126.25,126.75,127.25],1000,claps=(126.14,CTA_T))
    if g>=CTA_T-0.05:
        k=cl((g-CTA_T)/0.9); c=cta_card(g)
        r=eio3(k)*1300; a=np.clip(r-DD+0.5,0,1); ring=np.clip(1-np.abs(DD-(r+16))/16,0,1)*(DD>r)
        A_=np.asarray(im).astype(np.float32); B_=np.asarray(c).astype(np.float32)
        o=A_*(1-a[...,None])+B_*a[...,None]; o=o*(1-ring[...,None]*0.9)+np.array(GOLD,np.float32)*ring[...,None]*0.9
        im=Image.fromarray(o.astype(np.uint8))
    return im
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12]

# ------------------------------------------------------------------ transitions (SKILL.md "Transisi bervariasi"): one kind per cut,
# never the same kind twice in a row; each kind has its own sound (TSND), cut/match are silent
TRANS={1:'cut',2:'dip',3:'zoom',4:'whip',5:'stack',6:'sweep',7:'dip',8:'glitch',9:'cut',10:'zoom',11:'whip',12:'stack'}
TWK={'sweep':0.36,'whip':0.30,'zoom':0.40,'dip':0.50,'glitch':0.26,'stack':0.42,'iris':0.60,'cut':0.0,'match':0.0}
TSND={'sweep':('whoosh',0),'whip':('whip',0),'zoom':('zoomin',0),'dip':('riser',0),'glitch':('glitch',0),'stack':('paper',0),'iris':('swell',-4)}
_TR={}
def trans(kind,A,B,p,fi):
    if kind=='sweep': return streak(A,B,p)
    a=np.asarray(A).astype(np.float32); b=np.asarray(B).astype(np.float32)
    if kind=='whip':                              # both frames whip left with horizontal motion blur
        off=int(eio3(p)*W); o=np.empty_like(a); o[:,:W-off]=a[:,off:]; o[:,W-off:]=b[:,:off]
        k=1+int(140*math.sin(math.pi*p)); o=cv2.blur(o,(k,1)) if k>2 else o
        return Image.fromarray(o.clip(0,255).astype(np.uint8))
    if kind=='zoom':                              # push into A, flash, B settles from slightly zoomed
        if p<0.5: src_,s=a,1+0.45*eio3(p/0.5)
        else: src_,s=b,1.18-0.18*eoe((p-0.5)/0.5)
        z=cv2.resize(src_,(int(W*s),int(H*s)),interpolation=cv2.INTER_LINEAR); x0=(z.shape[1]-W)//2; y0=(z.shape[0]-H)//2
        o=z[y0:y0+H,x0:x0+W]; fl=max(0.0,1-abs(p-0.5)/0.18)*0.7
        return Image.fromarray((o*(1-fl)+255*fl).clip(0,255).astype(np.uint8))
    if kind=='dip':                               # dip to dark navy and back
        dk=np.array((6,10,30),np.float32); u=eio3(p/0.5) if p<0.5 else 1-eio3((p-0.5)/0.5)
        return Image.fromarray(((a if p<0.5 else b)*(1-u)+dk*u).clip(0,255).astype(np.uint8))
    if kind=='glitch':                            # RGB split + torn horizontal slices, switch at the middle
        o=(a if p<0.5 else b).copy(); s=math.sin(math.pi*p); r=random.Random(fi); sh=int(26*s)
        o[...,0]=np.roll(o[...,0],sh,1); o[...,2]=np.roll(o[...,2],-sh,1)
        for _ in range(int(14*s)):
            y=r.randint(0,H-60); h_=r.randint(8,70); o[y:y+h_]=np.roll(o[y:y+h_],r.randint(-120,120),1)
        return Image.fromarray(o.clip(0,255).astype(np.uint8))
    if kind=='stack':                             # B slides up over a shrinking, darkening A
        u=eoe(p); s=1-0.06*u; z=cv2.resize(a,(int(W*s),int(H*s))); o=np.zeros_like(a); o[:]=(6,10,30)
        x0=(W-z.shape[1])//2; y0=(H-z.shape[0])//2; o[y0:y0+z.shape[0],x0:x0+z.shape[1]]=z*(1-0.45*u)
        top=int((1-u)*H)
        if top<H: o[top:]=b[:H-top]
        if 0<top<H: o[max(0,top-24):top]=o[max(0,top-24):top]*np.linspace(1,0.5,top-max(0,top-24))[:,None,None]
        return Image.fromarray(o.clip(0,255).astype(np.uint8))
    if kind=='iris':                              # circle opens from the focal point, gold ring on its edge
        r=eio3(p)*1300; m=np.clip(r-DD+0.5,0,1); ring=np.clip(1-np.abs(DD-(r+16))/16,0,1)*(DD>r)
        o=a*(1-m[...,None])+b*m[...,None]; o=o*(1-ring[...,None]*0.9)+np.array(GOLD,np.float32)*ring[...,None]*0.9
        return Image.fromarray(o.clip(0,255).astype(np.uint8))
    return B
# ------------------------------------------------------------------ anti-diam (SKILL.md, since 09): the whole scene layer drifts
# 1.5 percent per scene (Ken Burns, push in / pull out alternating, so the scale is continuous across cuts) and punches in
# 3 to 5 percent on key words (PUNCH). Applied BEFORE the characters are drawn: pixel art is never resampled.
DRIFT=0.015
def drift_scale(g):
    i=scene_at(g); u=cl((g-BND[i])/max(0.1,BND[i+1]-BND[i])); e=u*u*(3-2*u)
    return 1+DRIFT*(e if i%2==0 else 1-e)
def word_punch(g):
    s=0.0
    for t,amp in PUNCH:
        u=g-t
        if 0<=u<0.95: s=max(s,amp*(1-(1-u/0.1)**3 if u<0.1 else (1.0 if u<0.3 else 1-float(char4._sm((u-0.3)/0.6)))))
    return s
def camera_move(im,g,center=LY.FOCUS):
    s=drift_scale(g)*(1+word_punch(g))
    if s<1.0005: return im
    a=np.asarray(im); z=cv2.resize(a,(round(W*s),round(H*s)),interpolation=cv2.INTER_LINEAR)
    x0=round(center[0]*(s-1)); y0=round(center[1]*(s-1)); return Image.fromarray(z[y0:y0+H,x0:x0+W])
# motion blur on transitions (Tuan, after 11): 3 time samples over half a frame, averaged; whip blurs itself
MBLUR=3; SHUTTER=0.5
# per-episode look: grain = luma noise sigma (0..255; 2 = fine film grain, 0 = off), sat = saturation x, warm = shift
# toward orange (+) or blue (-) in levels. Applied to the finished frame, captions (capt.py) stay clean on top.
GRADE=dict(grain=2.0,sat=1.04,warm=0.0)
_GN=[]
def grade(im,fi):
    gr,sat,wm=GRADE.get('grain',0),GRADE.get('sat',1.0),GRADE.get('warm',0.0)
    if not gr and abs(sat-1)<0.005 and not wm: return im
    a=np.asarray(im).astype(np.float32)
    if abs(sat-1)>=0.005:
        y_=a@np.float32([0.299,0.587,0.114]); a=y_[...,None]+(a-y_[...,None])*sat
    if wm: a+=np.float32([wm,wm*0.3,-wm])
    if gr:
        if not _GN:
            rs=np.random.RandomState(7)
            for _ in range(6): _GN.append((rs.standard_normal((H//2,W//2))*gr).astype(np.float32))
        n=_GN[fi%len(_GN)]; n=cv2.resize(n,(W,H),interpolation=cv2.INTER_LINEAR)   # 2 px grain, softer than per-pixel
        a+=n[...,None]
    return Image.fromarray(a.clip(0,255).astype(np.uint8))
def _trans_at(j,k,tw,g,fi):
    return trans(k,SC4[j-1](g),SC4[j](g),cl((g-(BND[j]-tw/2))/tw),fi)
def frame4(fi):
    g=fi/FPS; i=scene_at(g); im=None
    for j in (i,i+1):
        if 1<=j<NS:
            k=TRANS.get(j,'sweep'); tw=TWK[k]
            if tw>0 and abs(g-BND[j])<tw/2:
                if MBLUR>1 and k!='whip':
                    acc=None
                    for s_ in range(MBLUR):
                        gs=g+(s_/(MBLUR-1)-0.5)*SHUTTER/FPS
                        a_=np.asarray(_trans_at(j,k,tw,gs,fi)).astype(np.float32); acc=a_ if acc is None else acc+a_
                    im=Image.fromarray((acc/MBLUR).clip(0,255).astype(np.uint8))
                else: im=_trans_at(j,k,tw,g,fi)
                break
    if im is None: im=SC4[i](g)
    im=camera_move(im,g)              # drift + word punches: the scene only
    im=char4.punch(im,g)              # camera punch-in on the reactions: the scene only, BEFORE the characters
    presenter(im,g,CUES)
    fg_bokeh(im,g)                    # in front of everything but the progress bar
    im=grade(im,fi)
    ImageDraw.Draw(im).rectangle((0,0,int(W*g/DUR),6),fill=YEL)
    return im

CHUNK=2.0                        # seconds per render task: short chunks keep every core busy until the end
def chunks_of(i):
    f0=round(BND[i]*FPS); f1=round(BND[i+1]*FPS); n=max(1,round((f1-f0)/(CHUNK*FPS)))
    cuts=[f0+round((f1-f0)*k/n) for k in range(n+1)]
    return [(i,k,cuts[k],cuts[k+1]) for k in range(n)]
def render_chunk(task):
    i,k,f0,f1=task; base=SP+BD4+f's{i:02d}_c{k:02d}'
    if os.path.exists(base+'.mp4'): return task,0
    CUE_LOG.clear()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),'-g',str(FPS),base+'.tmp.mp4'],stdin=subprocess.PIPE)
    for fi in range(f0,f1): p.stdin.write(frame4(fi).tobytes())
    p.stdin.close(); rc=p.wait()
    if rc==0:
        json.dump([[t,kd,g_] for (t,kd),g_ in CUE_LOG.items()],open(base+'.sfx.json','w')); os.rename(base+'.tmp.mp4',base+'.mp4')
    return task,rc
def join_scene(i):
    """concat a scene's chunks into build/sNN.mp4 and merge their cue logs into build/sNN.sfx.json"""
    cs=chunks_of(i); parts=[SP+BD4+f's{i:02d}_c{k:02d}' for (_,k,_,_) in cs]
    if not all(os.path.exists(b+'.mp4') for b in parts): return False
    lst=SP+BD4+f's{i:02d}.txt'; open(lst,'w').write(''.join(f"file '{b}.mp4'\n" for b in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',SP+BD4+f's{i:02d}.mp4'],check=True)
    cues={}
    for b in parts:
        for t,kd,g_ in json.load(open(b+'.sfx.json')): cues[(t,kd)]=max(g_,cues.get((t,kd),-99))
    json.dump([[t,kd,g_] for (t,kd),g_ in sorted(cues.items())],open(SP+BD4+f's{i:02d}.sfx.json','w'))
    for b in parts:
        for ext in ('.mp4','.sfx.json'): os.remove(b+ext)
    os.remove(lst); return True
# ------------------------------------------------------------------ sound effects (sfx.py synthesises them)
# Most cues register themselves: ychip/card/disc -> pop, label/qbubble/say -> blip, burst -> sparkle, screen taps -> tap,
# comment cards -> paper, demn -> impact; every cut gets its transition's own sound (TSND). SFX lists what a helper cannot
# know: key points (chime), jokes, the crowd (recorded samples in asset_library/sfx/samples), applause, the CTA swell.
SFX=[
    [16.40,'scratch',-6],                                 # rewind to 2019
    [17.30,'chime',-3],                                   # "2019"
    [75.70,'chime',-3],                                   # "labeh dari 3 taon"
    [79.90,'crickets',-8],                                # "sempat berhenti"
    [89.57,'chime',0],                                    # "INAMA SYUDUDU!"
    [90.95,'crowd_ooh',0],                                # penonton: Ooooh!
    [105.18,'impact',-4],                                 # "SENIOR!" stamp
    [106.25,'crowd_laugh',0],                             # penonton tertawa
    [BETUL_T,'crowd_betul',0],                            # penonton: BETULLL!
    [126.14,'claps',0],                                   # "KEPROK ATUH!"
    [126.35,'crowd_cheer',0],                             # penonton bersorak
    [CTA_T+0.35,'swell',0],                               # CTA iris
]
def sfx_cues():
    """transition sounds + cues the helpers logged while rendering (build/sNN.sfx.json) + the manual SFX list"""
    import glob
    auto={}
    for f in glob.glob(SP+BD4+'s[0-9][0-9].sfx.json'):
        for t,k,g_ in json.load(open(f)): auto[(t,k)]=max(g_,auto.get((t,k),-99))
    if not auto: print('note: no build/sNN.sfx.json yet, only transitions + SFX (render once with: all)')
    tr=[[BND[j],*TSND[TRANS[j]]] for j in range(1,NS) if TRANS[j] in TSND]
    return thin_cues(sorted(tr+[[t,k,g_] for (t,k),g_ in auto.items()]+SFX))
SFX_RANK={'impact':6,'thump':4,'crickets':7,'scratch':7,'kaching':7,'boing':7,'flutter':7,'chime':6,'claps':5,'swell':5,'tap':4,'pop':3,'blip':2}     # one main sound per moment; transition + crowd sounds ride along
def thin_cues(cues,run_gap=0.4,moment=0.12):
    """no machine-gun runs: same-kind cues closer than run_gap s chain into one run that sounds once, at its start
    (a row of nodes popping every 0.25 s = one blip; taps 0.6 s apart stay separate), and within one moment only the
    highest-ranked main sound stays (a key chip's chime replaces its pop, a tap replaces the chip pop)"""
    out=[]; prev={}
    for t,k,g_ in cues:
        chained=k in prev and t-prev[k]<run_gap; prev[k]=t
        if chained: continue
        if k in SFX_RANK:
            rival=[c for c in out if c[1] in SFX_RANK and abs(c[0]-t)<moment]
            if any(SFX_RANK[c[1]]>=SFX_RANK[k] for c in rival): continue
            for c in rival: out.remove(c)
        out.append([t,k,g_])
    return out
# ------------------------------------------------------------------ cover (assemble.py makes it after every video)
# Feed and profile grids show the cover, cropped to 3:4 around the centre (y 240..1680): keep the title and the key
# visual there, text inside the social safe zone. Per video: the title, the chip and the screen to show.
COVER=dict(title=['SambasKu cuma','FOMO ikut tren AI?'],chip='Cek jejaknya dari 2019',bg='sun',
           screen=lambda: sshot('kbeta',(207,40,1.0)),pose='gufron_point',t=49.8)   # t: a pointing frame without a reaction
def cover(out):
    g=999.0; im=bg4(58.0,COVER['bg'])
    logo_w(im,540,300,140,g,0)
    y=470
    for line in COVER['title']: htxt(im,line,540,y,88,g,0); y+=104
    ychip(im,COVER['chip'],540,y+10,g,0,70)
    phone_crop(im,COVER['screen'](),540,y+150,1.15,0,0,0,1.0,fade=(1380,1520))
    t=COVER.get('t') or next(t for t,p_,f in CUES if p_==COVER['pose'])+0.6   # a frame where the presenter makes that gesture
    layer,x,y_=char4.render_presenter(t,CUES,lambda _g:0.0,540,1580,rise_t=-9)
    glow=blob(1180,(255,214,120),0.6); pa(im,glow,540-glow.width//2,1680-glow.height//2,1.0)
    pa(im,layer,x,y_,1.0)
    im.save(SP+out,quality=92); print(SP+out)
if __name__=='__main__':
    if sys.argv[1]=='cover':
        cover(sys.argv[2] if len(sys.argv)>2 else 'cover.jpg'); sys.exit()
    # nocap: the lawan bicara's lines already show in a speech bubble (say), so capt.py drops the karaoke caption
    # there (no doubled text on screen); from speakers.json
    _spk=json.load(open(SP+'speakers.json')) if os.path.exists(SP+'speakers.json') else []
    NOCAP=[(s_['t0']-0.1,s_['t1']+0.25) for s_ in _spk if s_.get('role')=='lawan']
    json.dump(dict(hold=HOLD,music_dip=MUSIC_DIP,nocap=NOCAP),open(SP+'timing.json','w'))    # read by qa.py, assemble.py, capt.py
    if sys.argv[1]=='sfx':
        json.dump(sfx_cues(),open(SP+'sfx.json','w')); print(SP+'sfx.json',len(sfx_cues()),'cues'); sys.exit()
    os.makedirs(SP+BD4,exist_ok=True); os.makedirs(SP+'frames',exist_ok=True)
    if sys.argv[1]=='frames':
        import time; t_=time.time()
        gd='--guides' in sys.argv; ts_=[float(x) for x in sys.argv[2:] if not x.startswith('--')]
        for t in ts_:
            LY.LOG.clear(); im=frame4(int(t*FPS))
            if gd: LY.guides(im)
            im.resize((540,960),Image.LANCZOS).save(SP+f'frames/f_{t:07.2f}.png')
            bad,band=LY.audit()
            for k,tx,b,_ in bad: print(f'  UNSAFE  t={t:6.2f} {k:6s} {tx!r} box={b}')
            for k,tx,b,_ in band: print(f'  CAPTION t={t:6.2f} {k:6s} {tx!r} box={b} (in caption band {LY.CAPTION_BAND})')
        print('s/frame',(time.time()-t_)/max(1,len(ts_)))
    elif sys.argv[1]=='all':
        from multiprocessing import Pool
        jobs=int(os.environ.get('SAMBASKU_JOBS',max(2,(os.cpu_count() or 4)-2)))
        todo=[c for i in range(NS) if not os.path.exists(SP+BD4+f's{i:02d}.mp4') for c in chunks_of(i)]
        todo.sort(key=lambda c:(c[0],c[1]))
        print(f'{len(todo)} chunks on {jobs} processes',flush=True)
        with Pool(jobs) as p:
            for (i,k,_,_),rc in p.imap_unordered(render_chunk,todo):
                if rc: print('chunk failed',i,k,rc,flush=True)
                elif join_scene(i): print('scene',i,'done',flush=True)
        json.dump(sfx_cues(),open(SP+'sfx.json','w')); print(SP+'sfx.json written')
