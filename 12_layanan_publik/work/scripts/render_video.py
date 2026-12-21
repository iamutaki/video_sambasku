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
# No emboss/deboss (Tuan, after 12): no directional light, no offset shadows. Floating pieces get only a faint halo
# straight behind them (no offset, wide blur) so they lift off the background without looking stamped or pressed.
HALO_OP=0.16; HALO_BLUR=22
def pa_sh(im,l,x,y,al=1.0,dy=10,blur=12,op=0.38):
    """pa() with a faint, centred halo from the layer's alpha (caller dy/op/blur are ignored: see HALO_*)"""
    if al<=0.01: return
    dy,blur,op=0,max(blur,HALO_BLUR),HALO_OP
    a=np.asarray(l.getchannel('A')); pad=blur*2
    sm=cv2.resize(np.pad(a,pad),None,fx=0.5,fy=0.5,interpolation=cv2.INTER_AREA)
    sm=cv2.GaussianBlur(sm,(0,0),blur/2); sh=cv2.resize(sm,(a.shape[1]+2*pad,a.shape[0]+2*pad),interpolation=cv2.INTER_LINEAR)
    L=Image.new('RGBA',(sh.shape[1],sh.shape[0]),SHADOW+(0,)); L.putalpha(Image.fromarray((sh*op*al).astype(np.uint8)))
    im.paste(L,(int(x)-pad,int(y)-pad+dy),L)
    pa(im,l,x,y,al)
def depth_char(layer,sun):
    """off (Tuan, after 12: rim light + offset shadow read as emboss); the soft glow presenter() draws behind the
    character is the only separation"""
    return layer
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
    if 0<=g-t0<0.6: cue(t0,'pop')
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
# ------------------------------------------------------------------ 12_layanan_publik: two voices (SKILL.md "Narasi dua suara")
# Presenter (narrator voice) = Gufron (gufron_* poses, he shouts "DEMNNNN BRO!!!!"). Lawan bicara = Napi, twice: the
# panicked hook (someone fainted, which ambulance number?) and the objection (the app is empty?).
# The narration came as ONE composed file: speakers.py aligned the lines and wrote work/voice_main.wav and
# work/voice_lawan.wav (the other voice silenced), so each mouth moves only on its own voice.
CTA_T=66.3                       # iris reveal of the closing card (in the pause before "Yuk, lengkapi")
SUN={15,16}                      # sunset scenes; everything else is navy
PIP={1,7,8,9,10,11,12}           # recording scenes: big phone, the presenter becomes the circle (S2 keeps him: sad + DEMN)
HOLD=[(25.62,25.98)]             # still beat before "INAMA SYUDUDU!" (qa.py skips it)
MUSIC_DIP=[(9.4,11.6),(12.95,18.1),(25.4,26.4),(62.9,63.4)]   # music ducks: empty screen, the calm 119 card, punchlines
CALM=[(12.9,18.16)]              # the 119 card: no bokeh, no jokes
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
DUO=[(-0.5,3.95),(22.95,25.75)]   # starts before 0: the lawan's face is on screen at frame 0 (hook)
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
    if m>0.001: pip(im,layer,m,fade*cl(m*2.5),sun,g)
POPOUT=[(33.25,34.6),(54.3,55.4)]   # 12: the presenter steps out of the circle on 'langsung menelepon' and 'Kirim usulan'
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
def pip(im,layer,m,al,sun,g=0.0):
    r=LY.PIP_R; cx,cy=LY.PIP_C; d=2*r
    face=layer.crop(char4.pip_box()).resize((d,d),Image.LANCZOS)
    if d not in _PM:
        S=3; mk=Image.new('L',(d*S,d*S),0); ImageDraw.Draw(mk).ellipse((0,0,d*S-1,d*S-1),fill=255); _PM[d]=mk.resize((d,d),Image.LANCZOS)
    disc_=Image.new('RGBA',(d,d),((255,214,140) if sun else (44,66,150))+(255,)); disc_.alpha_composite(face); disc_.putalpha(_PM[d])
    L_=Image.new('RGBA',(d+40,d+40),(0,0,0,0)); dd=ImageDraw.Draw(L_)
    dd.ellipse((4,8,d+36,d+40),fill=(0,0,0,70)); L_=L_.filter(ImageFilter.GaussianBlur(6))
    L_.alpha_composite(disc_,(20,20)); ImageDraw.Draw(L_).ellipse((18,18,d+21,d+21),outline=YEL+(255,),width=6)
    bump=max([math.sin(math.pi*(g-t)/0.6) for t,_ in char4.REACT if 0<=g-t<0.6]+[0.0])   # the circle bounces on a reaction
    s_=max(0.05,eb(m))*(1+0.16*bump); w=max(1,int(L_.width*s_))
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
# presenter (Gufron): faces Napi (flip 1) inside the DUO windows; calm open hands on the 119 card (no joke there)
CUES=mk_cues([(0.0,'gufron_arms',1),(4.1,'gufron_open',0),(6.27,'gufron_point',0),(9.38,'gufron_open',0),(11.73,'gufron_point',0),
    (13.1,'gufron_open',0),(19.2,'gufron_think',0),(22.07,'gufron_arms',0),(23.23,'gufron_arms',1),(26.0,'gufron_point',0),
    (28.16,'gufron_open',0),(32.55,'gufron_point',0),(35.9,'gufron_open',0),(40.2,'gufron_point',0),(44.44,'gufron_open',0),
    (48.47,'gufron_point',0),(50.98,'gufron_open',0),(53.8,'gufron_point',0),(55.26,'gufron_open',0),(58.95,'gufron_point',0),
    (60.6,'gufron_open',0),(62.07,'gufron_point',0),(64.77,'gufron_arms',0),(66.91,'gufron_open',0)])
# pose = meaning (SKILL.md "Disiplin gerak"): point = at the screen or the viewer, open = explaining, think = a question,
# arms = listening or resigned. Napi: panic twice in the hook, skeptical (think + confused) on "kosong melompong"
LCUES=mk_cues([(0.0,'napi_point',1),(1.9,'napi_open',1),(20.0,'napi_think',1)])
REACT=[(9.4,'sad'),(11.73,'demn'),(26.0,'shock'),(33.4,'sparkle'),(54.4,'jump'),(63.3,'laugh'),(64.8,'jump')]
LREACT=[(0.1,'shock'),(2.7,'shock'),(24.4,'confused')]
char4.REACT=REACT
PUNCH=[(2.7,0.04),(10.0,0.04),(29.9,0.04),(37.9,0.035),(49.7,0.035),(57.5,0.04)]   # >= 6 s apart, none on the 119 card

# ------------------------------------------------------------------ screen helpers (from 07)
VIDS={'vid':'layanan_publik.mp4'}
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
    kz=SW/(384/view[2]); return int(LY.PHONE_TOP+(BZ+(sy-view[1])*kz)*LY.PHONE_S_WIDE)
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
    s_=(key if isinstance(key,Image.Image) else V2.src(key)).crop(rect); k=min(scale,maxw/s_.width); s_=s_.resize((max(1,int(s_.width*k)),max(1,int(s_.height*k))),Image.LANCZOS)
    pad=14; w,h=s_.width+2*pad,s_.height+2*pad
    L=glass(w,h,22,(250,250,246,255),YEL+(255,)).copy(); L.paste(s_,(pad,pad))
    ImageDraw.Draw(L).rounded_rectangle((2,2,w-3,h-3),radius=22,outline=YEL+(255,),width=6)
    if src:
        d=ImageDraw.Draw(im,'RGBA'); a=int(230*cl(p*2)*q); d.line((src[0],src[1],cx,cy),fill=YEL+(a,),width=5)
        d.ellipse((src[0]-9,src[1]-9,src[0]+9,src[1]+9),fill=YEL+(a,))
    sc=max(0.05,0.7+0.3*cl(p,0,1.05)); r=L.resize((max(1,int(w*sc)),max(1,int(h*sc))),Image.BILINEAR) if abs(sc-1)>0.01 else L
    sh=Image.new('RGBA',r.size,(0,0,0,0)); sh.putalpha(r.getchannel('A').point(lambda v:int(v*HALO_OP*1.2))); sh=sh.filter(ImageFilter.GaussianBlur(HALO_BLUR))
    LY.note('card','loupe',(cx-w/2,cy-h/2,cx+w/2,cy+h/2),g)
    pa(im,sh,int(cx-r.width/2),int(cy-r.height/2),cl(p*2)*q); pa(im,r,int(cx-r.width/2),int(cy-r.height/2),cl(p*2)*q)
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
# ------------------------------------------------------------------ episode kit (since 12): pieces every episode repeats.
# A new episode copies the newest scripts and rewrites only the episode section below: CUES/REACT/DUO, the middle scenes,
# CTA, TRANS, SFX, COVER. Times come from wt('word') (asr.json, pause-trimmed by analyze_audio.py), not hand maths.
_WT=None
def wt(word,after=0.0,end=False):
    """time of the first spoken `word` (case and punctuation ignored) at or after `after`; end=True: when it ends"""
    global _WT
    if _WT is None:
        f=SP+'asr.json'; _WT=[(''.join(ch for ch in w['w'].lower() if ch.isalnum()),w['t0'],w['t1']) for w in json.load(open(f))] if os.path.exists(f) else []
    k=''.join(ch for ch in word.lower() if ch.isalnum())
    for w,t0,t1 in _WT:
        if w==k and t0>=after-1e-3: return t1 if end else t0
    raise KeyError('wt: %r not spoken after %.2f s (check work/asr.txt)'%(word,after))
def betul(im,g,t_ask,t_ans,y_ans=790):
    """BETUL APA BETUL? (chip + question bubble) -> the crowd answers BETULLL! at t_ans (crowd_betul in SFX)"""
    if g>=t_ask: ychip(im,'BETUL APA BETUL?',540,CY,g,t_ask,62,WHITE,INK)
    if t_ask+0.25<=g<t_ans: qbubble(im,930,600,g,t_ask+0.25,46)
    crowd(im,g,[t_ans,t_ans+0.45],1000)
    if g>=t_ans:
        bigchip(im,'BETULLL!',y_ans,g,t_ans,96); confetti(im,g,t_ans,1.4)
def cta_card(g):
    """closing card from CTA (episode section): logo, title, chip, the phone (leaves before the comment card),
    the comment question, and loop_back() on the last frames"""
    c=CTA; t_c=c['comment'][0]
    im=bg4(g,'sun'); confetti(im,g,c['confetti_t'])
    ir,irx,iy=idle(g); p=eoe((g-CTA_T-0.3)/1.2); q=eio3((g-(t_c-0.3))/0.6)
    if q<1: phone_crop(im,c['screen'](),540,700+iy+(1-p)*500+q*600,0.9,ir*0.4,irx,0,cl(p*3)*(1-q),fade=(1170,1250))
    logo_w(im,540,300,150,g,CTA_T-1.0)
    htxt(im,c['title'],540,486,58,g,c['title_t'],dur=0.7)
    ychip(im,c['chip'],540,590,g,c['chip_t'],46)
    comment_card(im,g,*c['comment'])
    loop_back(im,g)
    return im
def keprok(g,ts,t_kep):
    """KEPROK ATUH! (crowd claps until CTA_T) -> iris into cta_card() at CTA_T"""
    im=bg4(g,'sun'); confetti(im,g,t_kep)
    logo_w(im,540,300,190,g,ts+0.05,(ts+0.5,0.9))
    bigchip(im,'KEPROK ATUH!',600,g,t_kep,88)
    crowd(im,g,[t_kep+0.08,t_kep+0.58,t_kep+1.08],1000,claps=(t_kep,CTA_T))
    if g>=CTA_T-0.05:
        k=cl((g-CTA_T)/0.9); c=cta_card(g)
        r=eio3(k)*1300; a=np.clip(r-DD+0.5,0,1); ring=np.clip(1-np.abs(DD-(r+16))/16,0,1)*(DD>r)
        A_=np.asarray(im).astype(np.float32); B_=np.asarray(c).astype(np.float32)
        o=A_*(1-a[...,None])+B_*a[...,None]; o=o*(1-ring[...,None]*0.9)+np.array(GOLD,np.float32)*ring[...,None]*0.9
        im=Image.fromarray(o.astype(np.uint8))
    return im
def loop_back(im,g,dur=0.75):
    """last `dur` s: the frame falls back to the hook's look (navy night + CTA['loop'] prop + siren if any), so the
    replay starts where the video ended (SKILL.md rule 5)"""
    t0=DUR-dur
    if g<t0: return
    u=eio3((g-t0)/0.4); ov=Image.new('RGBA',(W,H),NAVY+(int(215*u),)); im.paste(ov,(0,0),ov)
    lp=CTA.get('loop') or {}
    if lp.get('siren'): siren_glow(im,g,t0,DUR+0.5,amp=0.9)
    if lp.get('prop'): prop(im,lp['prop'],lp['x'],lp['y'],lp['w'],g,t0+0.1,None,lights=0.25,sfx=None)
# ------------------------------------------------------------------ 12 helpers
# Recording (work/vid, 384 x 848, 30 fps) moments: explore 0-2.1 (Layanan Publik tile at 52,515), list 2.5-12, detail
# BPKS Karya Bhakti Bersama Semparuk 13.6-17, form 29.5-36, Kategori sheet 36.5-37.3, list again 41-42.8, Ambulan
# filter empty 42.95-45.5, form scrolled 48.3-48.8 (49+ = iPhone control centre: never used)
EMPTY_T=43.6; DET_T=16.3; FORM_T=30.5; SHEET_T=37.0; FORM2_T=48.6; LIST_T=3.5
READ=[(9.6,11.5),(32.9,35.6),(38.2,39.9),(43.3,44.0),(44.8,45.5),(49.5,50.5),(51.8,53.4),(53.9,54.8)]   # the phone is still here
def vnav(g,t,A,B,kind='push',dur=0.3):
    """in-app navigation between two screen images (callables A before t, B after): push = B slides in from the
    right over A moving 30 percent left (new page); sheet = B uncovers upward from the bottom (bottom sheet opens);
    unsheet = the reverse; fade = quick cross-fade"""
    if g<t: return A()
    u=eio3((g-t)/dur)
    if u>=1: return B()
    a=A(); b=B(); o=a.copy()
    if kind=='push':
        o=Image.new('RGB',a.size,(10,10,12)); o.paste(a,(-int(0.3*SW*u),0)); o.paste(b,(int(SW*(1-u)),0))
    elif kind in ('sheet','unsheet'):
        v=u if kind=='sheet' else 1-u; top=int(SH*(1-v))
        o=a.copy() if kind=='sheet' else b.copy()
        src=b if kind=='sheet' else a; o.paste(src.crop((0,top,SW,SH)),(0,top))
    else: o=Image.blend(a,b,u)
    return o
def mphone(im,g,ts,scr,slide=True,taps=()):
    """the main phone (recording inside) at the default scale, the presenter under it; slides up at the scene start"""
    ir,irx,iy=idle(g); p=eoe((g-ts-0.05)/0.7) if slide else 1.0; big=scene_at(g) in PIP
    k=max([min(eio3((g-a+0.25)/0.25),eio3((b+0.25-g)/0.25)) for a,b in READ if a-0.25<=g<=b+0.25]+[0.0])
    ir,irx,iy=ir*(1-k),irx*(1-k),iy*(1-k)
    s=(LY.PHONE_S_WIDE if big else LY.PHONE_S)*(1+0.03*tap_bump(g,taps))
    phone_crop(im,scr,540,LY.PHONE_TOP+iy+(1-p)*560,s,ir*0.35+(1-p)*0.6,irx,0,cl(p*3),fade=LY.PHONE_FADE_WIDE if big else None)
KEC_ALL=['paloh','sajingan-besar','galing','tangaran','teluk-keramat','sejangkung','sajad','sambas','jawai','sebawi',
         'tekarang','subah','jawai-selatan','tebas','semparuk','pemangkat','salatiga','selakau','selakau-timur']
GREY=(150,158,180)
def kec_pins(im,g,t0,step=0.0,col=GREY,w=50):
    for i,k in enumerate(KEC_ALL): kec_pin(im,g,k,t0+i*step,col=col,label=False,w=w,hl=False)
_KS=kec('sambas')
CAMK=[(0.0,109.29,1.42,600,830),(18.3,109.29,1.42,600,830),(23.0,109.29,1.42,640,830),(55.1,109.29,1.42,640,830),
      (58.8,109.29,1.42,640,830),(59.9,_KS['lng'],_KS['lat'],1050,800)]
# ------------------------------------------------------------------ S0  0 - 3.93  hook: Napi panics, siren lights from frame 0
def S0(g):
    im=bg4(g,'navy'); siren_glow(im,g,0.0,3.95)
    htxt(im,'Darurat!',540,HY,66,g,-0.6) if g<2.64 else htxt(im,'Nomor ambulans?',540,HY,62,g,2.64)
    prop(im,'ambulance',700,700,380,g,-0.35,3.7,lights=0.25)
    if g>=2.9: qbubble(im,890,540,g,2.9,50)
    say(im,'Wak! Ade urang pengsan di depan rumah! Nomor ambulans berape?!',g,-0.45,3.7,w=560)
    return im
# ------------------------------------------------------------------ S1  3.93 - 9.17  "Tenang. Ada di SambasKu: Layanan Publik. Pilih Ambulan"
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    htxt(im,'Tenang',540,HY,66,g,ts+0.1) if g<6.27 else htxt(im,'Layanan Publik',540,HY,62,g,6.27)
    fa=lambda: vclip(g,ts,2.0-(6.3-ts),vk(g,[(ts,(192,250,1.2)),(5.6,(110,380,1.6))]),1.0,taps=[(2.0,(52,515))])
    fb=lambda: vclip(g,6.72,2.55,(192,60,1.0),1.0,taps=[])
    fc=lambda: vclip(g,7.3,42.05,vk(g,[(7.4,(192,60,1.0)),(7.8,(150,240,1.4))]),1.0,taps=[(42.75,(116,377))])
    scr=vnav(g,6.72,fa,fb,'fade',0.15) if g<7.3 else vnav(g,7.3,fb,fc,'fade',0.25)
    mphone(im,g,ts,scr,taps=[6.3,8.0])
    chip_seq(im,[(5.0,'ada di SambasKu'),(7.59,'pilih Ambulan')],540,CY,g,50,[(WHITE,INK),(YEL,INK)])
    return im
# ------------------------------------------------------------------ S2  9.17 - 12.9  "Sian data ambulan, Wak." DEMNNNN BRO!!!!
def S2(g):
    ts=BND[2]; im=bg4(g,'navy')
    htxt(im,'Ambulan...',540,HY,64,g,ts+0.05) if g<9.38 else htxt(im,'Sian data!',540,HY,66,g,9.38)
    v=vk(g,[(ts,(150,240,1.4)),(9.6,(192,520,1.6))])
    mphone(im,g,ts,vscreen(EMPTY_T,v,[(9.5,12.9,[(60,555,324,645)])],g=g),slide=False)
    loupe(im,vframe(EMPTY_T),(60,555,324,645),g,9.7,11.4,540,960,2.4)
    demn(im,g,11.73,cx=520,cy=940)
    return im
# ------------------------------------------------------------------ S3  12.9 - 18.16  CALM: "Kalau darurat, telepon 119 dulu. Gratis..."
def S3(g):
    ts=BND[3]; im=bg4(g,'navy')
    emergency_card(im,g,13.1,18.0)
    htxt(im,'Kalau darurat',540,HY,62,g,ts+0.15) if g<16.13 else htxt(im,'Gratis, dari HP mana saja',540,HY,52,g,16.13)
    return im
# ------------------------------------------------------------------ S4  18.16 - 23.05  "nomor ambulans terdekat di kecamatan kite? Masih kosong"
def S4(g):
    ts=BND[4]; im=bg4(g,'navy'); im=comp_map(im,g,cl((g-ts)/0.5))
    htxt(im,'Tapi...',540,HY,64,g,ts+0.1) if g<19.2 else htxt(im,'Di kecamatan kite?',540,HY,60,g,19.2) if g<22.07 else htxt(im,'Masih kosong',540,HY,64,g,22.07)
    kec_pins(im,g,19.4,0.08)
    kec_pin(im,g,'sambas',20.4,col=(232,58,58),label=True,w=78)
    if 20.7<=g: qbubble(im,*map(int,proj(g,_KS['lng']+0.13,_KS['lat']+0.1)),g,20.7,34)
    if g>=22.07: ychip(im,'nomor ambulans: 0',540,CY,g,22.07,52,(232,58,58),WHITE)
    return im
# ------------------------------------------------------------------ S5  23.05 - 25.8  Napi: "Jadi aplikasi itok kosong melompong, Wak?"
def S5(g):
    ts=BND[5]; im=bg4(g,'navy'); im=comp_map(im,g,0.75)
    kec_pins(im,g,-9); kec_pin(im,g,'sambas',-9,col=(232,58,58),label=True,w=78)
    htxt(im,'Kosong?',540,HY,66,g,ts+0.1)
    if g>=23.6: qbubble(im,890,600,g,23.6,50)
    say(im,'Jadi aplikasi itok kosong melompong, Wak?',g,23.23,25.61,w=520)
    return im
# ------------------------------------------------------------------ S6  25.8 - 28.0  INAMA SYUDUDU! (crowd: oooh) -> the fire trucks
def S6(g):
    ts=BND[6]; im=bg4(g,'navy')
    bigchip(im,'INAMA SYUDUDU!',HY+10,g,26.0,78)
    prop(im,'firetruck',540,780,420,g,27.35,None,lights=0.3)
    crowd(im,g,[27.3],1000)
    return im
# ------------------------------------------------------------------ S7  28.0 - 32.39  "Pemadam kebakaran sudah terisi belasan pos..."
def S7(g):
    ts=BND[7]; im=bg4(g,'navy')
    htxt(im,'Pemadam kebakaran',540,HY,60,g,ts+0.15)
    mphone(im,g,ts,vclip(g,ts,4.4,(192,90,1.0),1.7,taps=[]))
    prop(im,'firetruck',946,640,130,g,ts+0.4,None,lights=0.3)
    chip_seq(im,[(29.9,'belasan pos'),(30.86,'Paloh sampai Semparuk')],540,CY,g,52,[(YEL,INK),(WHITE,INK)])
    return im
# ------------------------------------------------------------------ S8  32.39 - 35.9  "Ketuk nomornya, langsung menelepon. Ada WhatsApp-nya"
def S8(g):
    ts=BND[8]; im=bg4(g,'navy')
    htxt(im,'Ketuk nomornya',540,HY,62,g,ts+0.15)
    taps=[(33.2,(110,487)),(34.9,(110,534))]
    v=vk(g,[(ts,(192,120,1.0)),(ts+0.6,(0,330,1.3))])
    mphone(im,g,ts,vscreen(DET_T,v,[(33.2,34.7,[(8,466,376,508)]),(34.9,36.2,[(8,512,376,556)])],taps,g),slide=False,taps=[t for t,_ in taps])
    prop(im,'phone',946,640,120,g,33.4,None)
    prop(im,'chat',134,700,120,g,35.0,None)
    chip_seq(im,[(33.4,'langsung menelepon'),(34.9,'ada WhatsApp juga')],540,CY,g,50,[(YEL,INK),(WHITE,INK)])
    return im
# ------------------------------------------------------------------ S9  35.9 - 40.02  "Semuanya diusulkan warga. Nama pengusulnya tercatat"
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    htxt(im,'Diusulkan warga',540,HY,60,g,ts+0.15)
    v=vk(g,[(ts,(0,330,1.3)),(37.7,(0,470,1.7))])
    mphone(im,g,ts,vscreen(DET_T,v,[(37.9,40.2,[(6,582,130,640)])],g=g),slide=False)
    loupe(im,vframe(DET_T),(0,580,200,640),g,38.3,39.8,540,1000,3.0)
    if g>=37.84: ychip(im,'nama pengusul tercatat',540,CY,g,37.84,50)
    return im
# ------------------------------------------------------------------ S10 40.02 - 42.06  "Ambulans tinggal menunggu kamu"
def S10(g):
    ts=BND[10]; im=bg4(g,'navy')
    htxt(im,'Menunggu kamu',540,HY,62,g,ts+0.15)
    mphone(im,g,ts,vscreen(EMPTY_T,(192,470,1.35),[(40.3,42.4,[(22,672,362,712)])],g=g),slide=False)
    prop(im,'ambulance',946,600,130,g,40.6,None,lights=0.3)
    sticker(im,'giliran kamu!',600,1010,g,41.3,-6,YEL,INK,50)
    return im
# ------------------------------------------------------------------ S11 42.06 - 48.3  ketuk Usulkan; kategori, kecamatan, nama instansi
def S11(g):
    ts=BND[11]; im=bg4(g,'navy')
    htxt(im,'Usulkan',540,HY,64,g,ts+0.15)
    fe=lambda: vscreen(EMPTY_T,(192,470,1.35),[],[(43.7,(192,692))],g)
    ff=lambda: vscreen(FORM_T,vk(g,[(45.75,(0,330,1.25)),(46.25,(0,90,1.35))]),[(45.87,46.9,[(8,150,376,200)]),(46.98,48.5,[(8,210,376,276)])],g=g)
    fs=lambda: vscreen(SHEET_T,(0,330,1.25),[(44.44,45.8,[(8,512,376,548)])],[(45.1,(70,530))],g)
    if g<44.5: scr=vnav(g,44.05,fe,ff,'push',0.32)
    elif g<45.73: scr=vnav(g,44.5,ff,fs,'sheet',0.3)
    else: scr=vnav(g,45.73,fs,ff,'unsheet',0.28)
    mphone(im,g,ts,scr,slide=False,taps=[43.7,45.1])
    chip_seq(im,[(43.28,'ketuk Usulkan'),(44.44,'kategori: Ambulan'),(45.87,'pilih kecamatan'),(46.98,'tulis nama instansi')],540,CY,g,50,[(WHITE,INK),(YEL,INK)])
    return im
# ------------------------------------------------------------------ S12 48.3 - 55.1  nomor (sampai 5), keterangan, Kirim usulan
def S12(g):
    ts=BND[12]; im=bg4(g,'navy')
    htxt(im,'Isi nomornya',540,HY,62,g,ts+0.15) if g<53.8 else htxt(im,'Kirim!',540,HY,66,g,53.8)
    v=vk(g,[(ts,(192,140,1.05)),(53.2,(192,140,1.05)),(53.7,(192,480,1.05))])
    hls=[(48.47,49.6,[(8,218,376,266)]),(49.61,50.9,[(296,160,376,194)]),(50.98,53.3,[(8,284,376,336)]),(53.8,55.3,[(8,772,376,816)])]
    taps=[(50.0,(357,176)),(54.35,(192,794))]
    mphone(im,g,ts,vscreen(FORM2_T,v,hls,taps,g),slide=False,taps=[t for t,_ in taps])
    loupe(im,vframe(FORM2_T),(12,292,260,330),g,51.9,53.25,540,1000,2.4)
    if g<49.61: ychip(im,'masukkan nomor',540,CY,g,48.47,50)
    elif g<50.98: ychip(im,'%d/5 nomor'%min(5,1+int((g-49.61)/0.18)),540,CY,g,49.61,54)
    elif g<53.8: ychip(im,'plus keterangan',540,CY,g,50.98,50,WHITE,INK)
    else: ychip(im,'Kirim usulan',540,CY,g,53.8,54)
    burst(im,540,900,g,54.4,16,260)
    return im
# ------------------------------------------------------------------ S13 55.1 - 58.79  "Tim SambasKu memeriksa, lalu nomormu tayang"
GREEN_K=['sambas','paloh','tebas','pemangkat','jawai','selakau','galing','sejangkung']
def S13(g):
    ts=BND[13]; im=bg4(g,'navy'); im=comp_map(im,g,cl((g-ts)/0.5))
    htxt(im,'Diperiksa tim',540,HY,62,g,ts+0.15) if g<57.5 else htxt(im,'Tayang untuk semua',540,HY,58,g,57.5)
    kec_pins(im,g,-9)
    for j,k in enumerate(GREEN_K): kec_pin(im,g,k,57.6+j*0.16,col=GREEN,label=False,w=58,hl=False)
    if g<57.5: ychip(im,'Menunggu tinjauan',540,CY,g,55.6,50,WHITE,INK)
    else: ychip(im,'Sudah tayang',540,CY,g,57.5,54,GREEN,WHITE)
    return im
# ------------------------------------------------------------------ S14 58.79 - 61.89  "Satu nomor dari kamu bisa jadi penolong orang lain"
def S14(g):
    ts=BND[14]; im=bg4(g,'navy'); im=comp_map(im,g,1.0)
    htxt(im,'Satu nomor',540,HY,64,g,ts+0.1) if g<60.6 else htxt(im,'jadi penolong',540,HY,64,g,60.6)
    x,y=proj(g,_KS['lng'],_KS['lat'])
    for i in range(6):
        a_=-math.pi/2+i*math.pi/3+0.35; hx=x+math.cos(a_)*250; hy=y-40+math.sin(a_)*190; t=60.0+i*0.15
        dotted(im,(x,y-40),(hx,hy),g,t,0.45,col=GREEN,cnt=3)
        disc(im,int(hx),int(hy),38,g,t+0.2,'house',col=WHITE,ring=GREEN)
    kec_pin(im,g,'sambas',-9,col=GREEN,label=False,w=90,hl=True)
    return im
# ------------------------------------------------------------------ S15 61.89 - 64.3  BETUL APA BETUL? -> crowd: BETULLL!
BETUL_T=63.3                      # crowd answer (crowd_betul cue): narration leaves 1.6 s after "BETUL?"
def S15(g):
    ts=BND[15]; im=bg4(g,'sun')
    htxt(im,'Penolong!',540,HY,64,g,ts+0.1)
    prop(im,'ambulance',540,720,360,g,ts+0.05,BETUL_T-0.15,lights=0.35)
    betul(im,g,wt('betul',61),BETUL_T)
    return im
# ------------------------------------------------------------------ S16 64.3 - end  KEPROK ATUH! -> CTA + ajakan berkomentar (loops to the siren)
CTA=dict(screen=lambda: vscreen(LIST_T,(192,60,1.0)),confetti_t=wt('keprok'),title='Lengkapi Layanan Publik',title_t=wt('yuk'),
         chip='bareng SambasKu',chip_t=68.5,comment=(wt('kamu',69),wt('tulis',72),'Tahu nomor ambulans','di kecamatanmu?'),
         loop=dict(prop='ambulance',x=700,y=700,w=380,siren=True))
def S16(g): return keprok(g,BND[16],wt('keprok'))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14,S15,S16]

# ------------------------------------------------------------------ transitions (SKILL.md "Transisi bervariasi"): one kind per cut,
# never the same kind twice in a row; each kind has its own sound (TSND), cut/match are silent
TRANS={1:'zoom',2:'dip',3:'cut',4:'sweep',5:'cut',6:'glitch',7:'stack',8:'whip',9:'zoom',10:'match',11:'stack',12:'whip',13:'sweep',14:'dip',15:'cut',16:'stack'}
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
    [0.0,'siren',0],                                      # hook: ambulance wail under Napi (soft)
    [9.6,'crickets',-8],                                  # "Sian data ambulan"
    [26.0,'chime',0],                                     # "INAMA SYUDUDU!"
    [27.3,'crowd_ooh',0],                                 # penonton: Ooooh!
    [33.4,'ring',0],                                      # the number is tapped: the phone rings
    [37.84,'chime',-3],                                   # "nama pengusul tercatat"
    [54.4,'kaching',-2],                                  # Kirim usulan
    [57.5,'chime',-3],                                    # "Sudah tayang"
    [57.6,'success',0],                                   # the pins turn green one by one
    [60.0,'warm',0],                                      # the homes connect to the helper
    *[[49.61+0.18*k,'tick',0] for k in range(1,5)],       # 1/5 -> 5/5
    [BETUL_T,'crowd_betul',0],                            # penonton: BETULLL!
    [64.77,'claps',0],                                    # "KEPROK ATUH!"
    [65.0,'crowd_cheer',0],                               # penonton bersorak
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
SFX_GAP={'pop':3.0,'blip':3.0,'sparkle':2.5,'paper':2.0}   # s between two of these that sound (since 12: about 30-40 cues/min)
def thin_cues(cues,run_gap=0.4,moment=0.12):
    """no machine-gun runs: same-kind cues closer than run_gap s chain into one run that sounds once, at its start
    (a row of nodes popping every 0.25 s = one blip; taps 0.6 s apart stay separate), and within one moment only the
    highest-ranked main sound stays (a key chip's chime replaces its pop, a tap replaces the chip pop)"""
    out=[]; prev={}; kept={}
    for t,k,g_ in cues:
        chained=k in prev and t-prev[k]<run_gap and k!='tick'; prev[k]=t       # counter ticks are meant as a run
        if chained: continue
        if k in SFX_GAP and k in kept and t-kept[k]<SFX_GAP[k]: continue
        if k in SFX_RANK:
            rival=[c for c in out if c[1] in SFX_RANK and abs(c[0]-t)<moment]
            if any(SFX_RANK[c[1]]>=SFX_RANK[k] for c in rival): continue
            for c in rival: out.remove(c)
        out.append([t,k,g_]); kept[k]=t
    return out
# ------------------------------------------------------------------ cover (assemble.py makes it after every video)
# Feed and profile grids show the cover, cropped to 3:4 around the centre (y 240..1680): keep the title and the key
# visual there, text inside the social safe zone. Per video: the title, the chip and the screen to show.
COVER=dict(title=['Nomor ambulans','di kecamatanmu?'],chip='Masih kosong, isi yuk',bg='navy',
           screen=lambda: vscreen(EMPTY_T,(192,330,1.25)),pose='gufron_point',t=22.6)   # t: a pointing frame without a reaction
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
