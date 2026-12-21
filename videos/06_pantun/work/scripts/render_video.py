import sys, os, math, subprocess, json, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from kit_motion import *
import kit_base as V2
import mapl, char4
import layout as LY
import privacy as PRIV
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
# ------------------------------------------------------------------ camera over the map (lon,lat,scale,screen-y of centre)
# Region framed around the focal point LY.FOCUS (y 845); Sambas at scale ~560 fills the content zone (about y 530 to 1160).
PROV=(111.44,-0.49); SAM=(109.35,1.52)
CAMK=[(0.0,PROV[0],PROV[1],180,980),(8.7,PROV[0],PROV[1],180,980),(12.6,SAM[0],SAM[1],560,850),(14.6,SAM[0],SAM[1],590,850)]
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
    pa(im,r,int(cx-w/2),int(y+(l.height-h)/2),cl(p*2.5))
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
    pa(im,r_,int(x-r_.width/2),int(y-r_.height/2),cl(p*3))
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
# ------------------------------------------------------------------ presenter
# ------------------------------------------------------------------ 06_pantun: closing timing, scene moods
CTA_T=95.4                       # iris reveal of the closing card ("Yuk, hidupkan lagi pantun Sambas bersama SambasKu")
SUN={2,12,13}                    # sunset scenes; everything else is navy
PIP={5,6,7,8,9,11}               # single-screenshot scenes: presenter shrinks into a circle, phone goes wide
def scene_at(g): return max(j for j in range(NS) if g>=BND[j]-1e-6) if g<BND[-1] else NS-1
# ------------------------------------------------------------------ presenter
def presenter(im,g,cues):
    if g>=CTA_T: return
    fade=1.0 if g<CTA_T-0.35 else max(0.0,(CTA_T-g)/0.35)
    sun=scene_at(g) in SUN; m=pip_mix(g)
    ex,ey=LY.PRES_EYE; gs=int(1180*LY.PRES_K/2.4)
    layer,x,y=char4.render_presenter(g,cues,env,ex,ey,rise_t=0.15,rise_dur=0.9)
    if m<0.999:                                  # full presenter at the bottom; slides down and fades into the circle
        dy=int(eio3(m)*520); a_=fade*(1-m)
        glow=blob(gs,(255,214,120) if sun else (110,150,255),0.60 if sun else 0.55)
        pa(im,glow,ex-glow.width//2,int(ey+100*LY.PRES_K/2.4)-glow.height//2+dy,a_)
        pa(im,fade_bottom(layer,y),x,y+dy,a_)
    if m>0.001: pip(im,layer,m,fade*cl(m*2.5),sun)
POPOUT=[(57.3,60.3)]             # (t0,t1): inside a PIP scene the presenter pops out of the circle, full size, for one
                                 # joke line (pair it with a REACT laugh/confused), then shrinks back
def pip_mix(g,ramp=0.35):
    """0 = full presenter, 1 = circle; eases across scene boundaries where the PIP state changes, and out of the
    circle during POPOUT windows"""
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
    """presenter's face in a ringed circle (picture-in-picture), lip-flap and blink keep running"""
    r=LY.PIP_R; cx,cy=LY.PIP_C; d=2*r
    face=layer.crop((330,40,750,460)).resize((d,d),Image.LANCZOS)
    if d not in _PM:
        S=3; mk=Image.new('L',(d*S,d*S),0); ImageDraw.Draw(mk).ellipse((0,0,d*S-1,d*S-1),fill=255); _PM[d]=mk.resize((d,d),Image.LANCZOS)
    disc=Image.new('RGBA',(d,d),((255,214,140) if sun else (44,66,150))+(255,)); disc.alpha_composite(face); disc.putalpha(_PM[d])
    L_=Image.new('RGBA',(d+40,d+40),(0,0,0,0)); dd=ImageDraw.Draw(L_)
    dd.ellipse((4,8,d+36,d+40),fill=(0,0,0,70)); L_=L_.filter(ImageFilter.GaussianBlur(6))
    L_.alpha_composite(disc,(20,20)); ImageDraw.Draw(L_).ellipse((18,18,d+21,d+21),outline=YEL+(255,),width=6)
    s_=max(0.05,eb(m)); w=max(1,int(L_.width*s_))
    if abs(s_-1)>0.01: L_=L_.resize((w,w),Image.BILINEAR)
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
def mk_cues():
    P=json.load(open(PF)); starts=[b for a,b in P]
    def S(t): return min(starts,key=lambda s:abs(s-t))-0.14
    # pose changes at phrase starts (speech segments from analyze_audio.py)
    raw=[(0.0,'open',0),(4.76,'think',1),(6.40,'point',0),(8.88,'arms',1),(10.58,'open',0),(12.78,'point',1),
         (14.44,'open',1),(17.28,'point',0),(19.90,'open',0),(22.30,'think',1),(23.66,'point',0),(27.27,'think',0),
         (30.95,'open',1),(32.40,'point',0),(35.24,'open',1),(37.80,'point',1),(39.58,'open',0),(40.96,'point',0),
         (43.76,'open',1),(46.04,'point',1),(51.02,'open',0),(55.24,'think',1),(58.42,'open',0),(60.74,'point',0),
         (62.70,'open',1),(65.42,'point',1),(66.76,'think',0),(67.76,'point',0),(69.04,'open',1),(72.18,'point',1),
         (75.30,'open',0),(78.42,'think',1),(80.10,'open',1),(82.04,'think',0),(83.10,'point',0),(85.24,'open',1),
         (87.04,'point',1),(89.36,'open',0),(91.78,'think',1),(92.98,'point',0),(94.23,'arms',1)]
    return [(0.0 if t==0 else S(t),p,f) for t,p,f in raw]
CUES=mk_cues()
REACT=[(4.8,'confused'),(30.95,'shock'),(57.8,'laugh'),(81.0,'confused'),(93.0,'laugh'),(94.23,'jump')]   # jokes + seruan
char4.REACT=REACT
# ------------------------------------------------------------------ screen recordings (frames in WORK/vid, WORK/vid2)
VIDS={'vid':'buat_pantun.mp4','vid2':'listing_dan_baca_pantun.mp4'}   # frame folder -> input file (blur regions)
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
    pa(im,Image.fromarray(a,'RGBA'),int(cx-w/2),oy)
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
    pa(im,Lc,x,int(y+(1-cl(pp))*240),cl(pp*2))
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
# ------------------------------------------------------------------ S0  0 - 8.65  hook: an unfinished pantun, "lanjutannya apa?"
CYAN=(120,210,255)
def typed(words,g,cps=0.28):
    """typewriter text of [(t,word),...] at g: each word types over cps s from its spoken time. -> (text, busy)"""
    out=[]; busy=False
    for t,w in words:
        if g<t: break
        u=cl((g-t)/cps); out.append(w[:max(1,int(math.ceil(u*len(w))))]); busy=u<1
    return ' '.join(out),busy
H1=[(0.0,'Pisang'),(0.42,'amas'),(0.90,'dibawa'),(1.44,'belayar,')]
H2=[(2.42,'masak'),(2.92,'sigek'),(3.28,'di'),(3.52,'dalam'),(3.76,'patti...')]
H3=[(87.04,'utang'),(87.58,'emas'),(88.02,'boleh'),(88.38,'dibayar,')]
H4=[(89.36,'utang'),(89.84,'budi'),(90.30,'dibawak'),(90.88,'mati.')]
def pcard(im,g,t_in,rows,y=590):
    """the opening pantun on a card: 4 rows (2 pembayang + 2 isi), typed as spoken, empty rows show '? ? ?';
    the last word of a finished row takes its rhyme colour (ABAB: yellow / cyan)"""
    if g<t_in: return
    pp=eb((g-t_in)/0.5); w,h=800,470; x=72
    L=glass(w,h,36).copy(); d=ImageDraw.Draw(L)
    d.text((44,44),'PANTUN',font=font(26,'Bold'),fill=YEL,anchor='lm')
    d.text((w-44,44),'tebak lanjutannya',font=font(24,'Medium'),fill=SOFT,anchor='rm')
    f=font(44,'Medium')
    for i,(words,col) in enumerate(rows):
        yy=118+i*86+(26 if i>=2 else 0)
        if i==2: d.line((44,yy-40,w-44,yy-40),fill=(96,130,225,200),width=2)
        s,busy=typed(words,g)
        if not s:
            d.text((56,yy),'? ? ?',font=f,fill=(120,140,205),anchor='lm'); continue
        full=not busy and len(s.split(' '))==len(words)
        if full and col:
            pre,last=(s.rsplit(' ',1)+[''])[:2] if ' ' in s else ('',s)
            pre=pre+' ' if pre else ''
            d.text((56,yy),pre,font=f,fill=WHITE,anchor='lm'); d.text((56+f.getlength(pre),yy),last,font=f,fill=col,anchor='lm')
        else:
            d.text((56,yy),s,font=f,fill=WHITE,anchor='lm')
            if busy and int(g*4)%2==0: xc=56+f.getlength(s)+4; d.line((xc,yy-24,xc,yy+24),fill=WHITE,width=3)
    LY.note('card','pantun',(x,y,x+w,y+h),g)
    pa(im,L,x,int(y+(1-cl(pp))*200),cl(pp*2))
def S0(g):
    im=bg4(g,'navy')
    htxt(im,'Bisa lanjutkan pantun ini?',540,HY,58,g,-1.0)
    if g>=4.76: ychip(im,'Hayo, lanjutannya apa?',540,CY,g,4.76,56)
    pcard(im,g,-1.0,[(H1,YEL),(H2,CYAN),([],None),([],None)])
    qbubble(im,930,600,g,4.9,48)
    teaser(im,'jawabannya di akhir video',g,6.4,8.6)
    return im
# ------------------------------------------------------------------ S1  8.65 - 14.3  pantun = napas budaya Melayu, termasuk Melayu Sambas
def S1(g):
    ts=BND[1]; im=bg4(g,'navy'); im=comp_map(im,g,0.85)
    header(im,1,'Pantun dan Melayu',g,ts+0.1); lockw(im,g,ts+0.2)
    htxt(im,'Pantun itu napas',540,HY,64,g,10.58)
    chip_seq(im,[(11.74,'budaya Melayu'),(12.78,'termasuk Melayu Sambas')],540,CY,g,56,[(YEL,INK),(WHITE,INK)])
    return im
# ------------------------------------------------------------------ S2  14.3 - 22.2  pantun di pernikahan, tradisi mulang-mulangkan
_HERO=None
def hero():
    """the app's own pantun illustration (warga berbalas pantun di tepi sungai), cut from the feed header"""
    global _HERO
    if _HERO is None:
        src=vframe(3.6,'vid2').crop((0,78,589,300)); w=770; hh=int(src.height*w/589)
        L=src.resize((w,hh),Image.LANCZOS).convert('RGBA'); mk=Image.new('L',(w*3,hh*3),0)
        ImageDraw.Draw(mk).rounded_rectangle((0,0,w*3-1,hh*3-1),radius=96,fill=255); L.putalpha(mk.resize((w,hh),Image.LANCZOS))
        fr=Image.new('RGBA',(w+12,hh+12),(0,0,0,0)); ImageDraw.Draw(fr).rounded_rectangle((0,0,w+11,hh+11),radius=38,fill=YEL+(255,))
        fr.alpha_composite(L,(6,6)); _HERO=fr
    return _HERO
def S2(g):
    ts=BND[2]; im=bg4(g,'sun')
    header(im,2,'Pantun di pernikahan',g,ts+0.1); lockw(im,g,ts+0.2)
    htxt(im,'Hidup di acara pernikahan',540,HY,58,g,14.44)
    if g>=18.56: ychip(im,'tradisi mulang-mulangkan',540,CY,g,18.56,56)
    p=eoe((g-ts-0.2)/0.8); L=hero(); s=1+0.03*cl((g-ts)/8)
    if abs(s-1)>0.002: L=L.resize((int(L.width*s),int(L.height*s)),Image.BILINEAR)
    LY.note('card','hero',(472-L.width/2,600,472+L.width/2,600+L.height),g)
    pa(im,L,int(472-L.width/2),int(600+(1-p)*260),cl(p*2))
    if g>=19.9: label(im,'pengantin diserahkan dengan pantun',472,600+L.height+40,g,19.9,'c',28)
    return im
# ------------------------------------------------------------------ S3  22.2 - 27.0  isinya: nasihat agama, cinta, sindiran halus
def S3(g):
    ts=BND[3]; im=bg4(g,'navy')
    header(im,3,'Isi pantun',g,ts+0.1); lockw(im,g,ts+0.2)
    htxt(im,'Isinya macam-macam',540,HY,62,g,22.3)
    card(im,0,'book','Nasihat','tentang','agama',64,585,g,23.66,292)
    card(im,1,'heart','Cinta','dan','kasih sayang',394,585,g,24.9,292)
    card(im,2,'chat','Sindiran','yang','halus',724,585,g,26.04,292)
    return im
# ------------------------------------------------------------------ S4  27.0 - 32.4  makin jarang terdengar -> INAMA SYUDUDU!
def chat_bubble(im,x,y,w,h,head,flip,g,t0,al=1.0,icon=None,dots=False,grey=0.0):
    """speech bubble with a head avatar beside it (left or right), two text bars inside"""
    if g<t0 or al<=0.01: return
    cue(t0,'pop',-3); p=eb((g-t0)/0.45)
    L=glass(w,h,30).copy(); d=ImageDraw.Draw(L); bar=(230,236,255) if grey<0.5 else (120,128,150)
    if dots:
        for k in range(3): d.ellipse((w//2-50+k*40,h//2-10,w//2-30+k*40,h//2+10),fill=bar)
    else:
        x0=34
        if icon: d.ellipse((24,h//2-26,76,h//2+26),fill=YEL); glyph(d,icon,50,h//2,18,INK,YEL); x0=96
        d.rounded_rectangle((x0,h//2-24,w-40,h//2-8),radius=8,fill=bar); d.rounded_rectangle((x0,h//2+8,w-110,h//2+24),radius=8,fill=bar)
    hs=spr(head,h-10,True)
    if flip: hs=hs.transpose(Image.FLIP_LEFT_RIGHT)
    if grey>0.01:
        L=Image.blend(L,L.convert('LA').convert('RGBA'),grey); hs=Image.blend(hs,hs.convert('LA').convert('RGBA'),grey)
    hx=x+w+10 if flip else x-hs.width-10
    LY.note('card','bubble',(min(x,hx),y,max(x+w,hx+hs.width),y+h),g)
    dy=int((1-cl(p))*60); a=cl(p*2)*al
    pa(im,hs,hx,y+dy+5,a); pa(im,L,x,y+dy,a)
def S4(g):
    ts=BND[4]; im=bg4(g,'navy')
    header(im,4,'Sekarang',g,ts+0.1); lockw(im,g,ts+0.2)
    if g<30.9:
        htxt(im,'Tapi sekarang, berbalas pantun',540,HY,52,g,27.27)
        if g>=29.56: ychip(im,'makin jarang terdengar',540,CY,g,29.56,56,RED2,WHITE)
        fade=1-0.75*eio3((g-29.1)/1.2); grey=eio3((g-29.1)/1.0)
        chat_bubble(im,250,640,560,130,'head_smile',False,g,27.4,fade,grey=grey)
        chat_bubble(im,210,820,560,130,'head_laugh',True,g,27.95,fade,grey=grey)
        if g>=29.6:                                   # dust drifting off the fading bubbles
            dd=ImageDraw.Draw(im,'RGBA')
            for k in range(14):
                u=(g-29.6)*0.5+k/14; xx=260+((k*97)%560)+math.sin(u*6+k)*14; yy=980-(u%1)*420; a=int(150*(1-(u%1)))
                dd.ellipse((xx-4,yy-4,xx+4,yy+4),fill=(200,200,215,a))
    else:
        bigchip(im,'INAMA SYUDUDU!',640,g,30.95,92)
    return im
# ------------------------------------------------------------------ S5  32.4 - 37.7  fitur Pantun: Eksplorasi -> Pantun
def S5(g):
    ts=BND[5]; im=bg4(g,'navy')
    v=vk(g,[(ts,(295,380,1.1)),(35.6,(295,380,1.1)),(36.5,(240,520,1.45)),(37.2,(240,520,1.45)),(37.7,(295,300,1.1))])
    if g<37.05: scr=sshot('explore',v,[(36.0,37.0,[(176,598,270,722)])],[(36.85,(223,650))],g)
    else: scr=vscreen(2.5+(g-37.05)*1.3,v,(),(),g,'vid2')
    wide(im,g,ts,scr,taps=[36.85])
    header(im,5,'Fitur Pantun',g,ts+0.1); lockw(im,g,ts+0.2)
    if g<35.2:
        htxt(im,'SambasKu punya',540,HY,62,g,32.5)
        ychip(im,'fitur Pantun',540,CY,g,34.22,64); burst(im,540,CY+50,g,34.27,16,260)
    else:
        htxt(im,'Buka Eksplorasi',540,HY,62,g,35.24)
        ychip(im,'pilih Pantun',540,CY,g,36.8,60)
    return im
# ------------------------------------------------------------------ S6  37.7 - 45.95  ada dua cara; cara 1: tulis -> Buat pantun, 4 baris
def steps(im,g,t0,active):
    """two step chips side by side: '1 Tulis' and '2 Rekam'; the active one is yellow"""
    if g<t0: return
    cue(t0,'pop'); p=eb((g-t0)/0.5)
    for k,(txt,cx) in enumerate((('1  Tulis',360),('2  Rekam',720))):
        on=active in (0,k+1); l=ychip_layer(txt,54,YEL if on else (70,84,140),INK if on else (200,208,235))
        s=max(0.05,0.55+0.45*p); w_=max(1,int(l.width*s)); h_=max(1,int(l.height*s)); r=l.resize((w_,h_),Image.BILINEAR) if abs(s-1)>0.01 else l
        LY.note('chip',txt,(cx-l.width/2,CY,cx+l.width/2,CY+l.height),g); pa(im,r,int(cx-w_/2),int(CY+(l.height-h_)/2),cl(p*2.5))
def S6(g):
    ts=BND[6]; im=bg4(g,'navy')
    vt=keys(g,[(ts,0.3),(41.1,0.4),(41.34,0.9),(44.34,3.9)])
    v=vk(g,[(ts,(295,820,1.1)),(41.6,(295,820,1.1)),(42.6,(236,385,1.25))])
    hl=[(43.98,44.95,[(6,399,561,461),(6,483,561,545)]),(44.98,46.4,[(6,567,561,629),(6,651,561,713)])]
    wide(im,g,ts+1.4,vscreen(vt,v,hl,[(41.34,(295,1215))],g),taps=[41.34])
    if g>=44.0: label(im,'pembayang',858,yk(472,v),g,44.0,'r',28)
    if g>=45.0: label(im,'isi',858,yk(640,v),g,45.0,'r',28)
    if g<39.5:
        header(im,6,'Cara buat pantun',g,ts+0.1); lockw(im,g,ts+0.2)
        htxt(im,'Cara buatnya ada dua',540,HY,60,g,37.8); steps(im,g,38.9,0)
    else:
        header(im,6,'Cara 1: Tulis',g,39.5); lockw(im,g,ts+0.2)
        htxt(im,'Pertama, tulis',540,HY,62,g,39.58); steps(im,g,38.9,1)
    return im
# ------------------------------------------------------------------ S7  45.95 - 65.3  contoh pantun Sambas, rima meleset ditegur, rima cocok, Kirim
P1=[(46.98,'Paggi'),(47.28,'ke'),(47.44,'Sambas'),(47.90,'malli'),(48.26,'ikan,')]
P2=[(48.98,'singgah'),(49.50,'bantar'),(49.96,'mali'),(50.30,'keropok.')]
P3=[(51.02,'Panton'),(51.36,'Sambas'),(51.90,'usah'),(52.38,'dilupakan,')]
P4=[(53.26,'biar'),(53.64,'budaya'),(53.90,'daan'),(54.40,'lapok.')]
EDITS=[(56.0,'ikan,','roti,'),(60.9,'roti,','ikan,')]     # (start, old last word, new last word): backspace 0.3 s, type 0.4 s
def row1(g):
    s,busy=typed(P1,g); last='ikan,'
    for t0,old,new in EDITS:
        if g>=t0:
            base=s.rsplit(' ',1)[0]
            if g<t0+0.3: return base+' '+old[:max(0,len(old)-int((g-t0)/0.3*len(old)))],True
            if g<t0+0.7: return base+' '+new[:max(1,int(math.ceil((g-t0-0.3)/0.4*len(new))))],True
            last=new
    return s,busy
def rhyme_state(g):
    if g<54.95: return 'none'
    if 56.7<=g<60.9: return 'bad'
    if 56.0<=g<56.7 or 60.9<=g<61.6: return 'none'
    return 'ok'
def form_img(g):
    """the empty Tulis-pantun form of the recording with the example typed in, the rhyme status and Kirim state
    drawn the way the app shows them (the recording has no typing)"""
    im=vframe(3.9).copy(); d=ImageDraw.Draw(im); f=font(24,'Medium')
    rows=[row1(g),typed(P2,g),typed(P3,g),typed(P4,g)]; cur=None
    for i,(s,busy) in enumerate(rows):
        if not s: continue
        y=430+84*i; bgc=im.getpixel((548,y)); d.rectangle((16,y-20,540,y+20),fill=bgc)
        d.text((23,y),s,font=f,fill=(238,238,238),anchor='lm')
        if busy: cur=(23+f.getlength(s)+3,y)
    if cur and int(g*2.4)%2==0: d.line((cur[0],cur[1]-15,cur[0],cur[1]+15),fill=(238,238,238),width=2)
    st=rhyme_state(g); bgc=im.getpixel((570,751)); d.rectangle((6,735,582,768),fill=bgc)
    if st=='none': d.text((8,751),'Lengkapi keempat baris dulu ya.' if g<54.95 else '',font=f,fill=(150,150,150),anchor='lm')
    elif st=='bad': d.text((8,751),'Baris 1 & 3 belum berima',font=f,fill=(235,95,85),anchor='lm')
    else: d.text((8,751),'Pola rima ABAB cocok',font=f,fill=(96,206,128),anchor='lm')
    if st=='ok':
        d.rounded_rectangle((8,1193,561,1245),radius=12,fill=(236,236,236)); d.text((284,1219),'Kirim',font=font(24,'Bold'),fill=(20,20,20),anchor='mm')
    if st!='none':                                   # rhyme marks: last word of each row underlined (ABAB colours)
        for i,(s,busy) in enumerate(rows):
            if busy or not s: continue
            y=430+84*i; last=s.rsplit(' ',1)[-1].rstrip(',.'); x1=23+f.getlength(s.rstrip(',.')); x0=x1-f.getlength(last)
            col=((235,95,85) if (st=='bad' and i in (0,2)) else (YEL if i%2==0 else CYAN))
            d.rounded_rectangle((x0,y+15,x1,y+19),radius=2,fill=col)
    return im
def S7(g):
    ts=BND[7]; im=bg4(g,'navy')
    v=vk(g,[(ts,(236,385,1.25)),(63.3,(236,385,1.25)),(63.9,(295,700,1.0))])
    hl=[(56.75,60.5,[(6,399,561,461),(6,567,561,629)]),(62.6,63.7,[(4,733,420,770)])]
    wide(im,g,ts-3,screen4(form_img(g),v,hl,[(64.42,(285,1219))],g),taps=[64.42])
    header(im,7,'Cara 1: Tulis',g,ts-3); lockw(im,g,ts-3)
    if g<55.2:
        htxt(im,'Contohnya begini',540,HY,62,g,46.04)
        ychip(im,'pantun Sambas',540,CY,g,46.98,58)
    elif g<60.7:
        htxt(im,'Rimanya meleset?',540,HY,62,g,55.3)
        ychip(im,'langsung ditegur',540,CY,g,57.6,58,RED2,WHITE)
    else:
        htxt(im,'Rimanya pas?',540,HY,62,g,60.74)
        chip_seq(im,[(62.7,'Pola rima cocok'),(64.06,'tinggal ketuk Kirim')],540,CY,g,56,[(GREEN,WHITE),(WHITE,INK)])
    return im
# ------------------------------------------------------------------ S8  65.3 - 71.95  cara 2: rekam suara
def S8(g):
    ts=BND[8]; im=bg4(g,'navy')
    vt=keys(g,[(ts,3.85),(67.82,3.95),(72.1,8.23)])
    v=vk(g,[(ts,(236,150,1.25)),(68.95,(236,150,1.25)),(69.6,(295,960,1.1))])
    hl=[(67.9,68.8,[(8,280,580,372)]),(70.9,72.5,[(10,1104,560,1146)])]
    wide(im,g,ts-3,vscreen(vt,v,hl,[(68.0,(295,326)),(68.82,(295,425)),(70.55,(290,1191))],g),taps=[68.0,68.82,70.55])
    header(im,8,'Cara 2: Rekam',g,ts+0.1); lockw(im,g,ts+0.2)
    htxt(im,'Kedua, rekam',540,HY,62,g,65.42)
    chip_seq(im,[(66.76,'malas mengetik?'),(67.76,'pilih Rekam suara'),(69.26,'bacakan pantunmu')],540,CY,g,56,[(WHITE,INK),(YEL,INK),(YEL,INK)])
    return im
# ------------------------------------------------------------------ S9  71.95 - 77.8  bisa dibalas warga lain, ditulis atau direkam
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    vt=max(5.5,g-70.63); v=(295,300,1.1)
    wide(im,g,ts,vscreen(vt,v,[(76.4,77.9,[(60,382,500,482)]),(76.86,78.0,[(54,690,575,750)])],[(76.9,(101,718))],g,'vid2'),taps=[76.9])
    if g>=76.42: label(im,'ditulis',858,yk(432,v),g,76.42,'r',28)
    if g>=76.86: label(im,'direkam',858,yk(760,v),g,76.86,'r',28)
    header(im,9,'Berbalas pantun',g,ts+0.1); lockw(im,g,ts+0.2)
    htxt(im,'Serunya, bisa dibalas',540,HY,60,g,72.18)
    chip_seq(im,[(74.46,'oleh warga lain'),(75.3,'pakai pantun juga'),(76.42,'ditulis atau direkam')],540,CY,g,56,[(YEL,INK),(WHITE,INK),(YEL,INK)])
    return im
# ------------------------------------------------------------------ S10  77.8 - 81.9  dibalas, dibalas lagi, sampai kehabisan kata
CHAIN=[(78.42,0,'pen'),(79.16,1,'mic'),(79.5,0,'pen'),(80.1,1,'pen'),(80.72,0,'mic'),(81.05,1,None)]
def S10(g):
    ts=BND[10]; im=bg4(g,'navy')
    header(im,10,'Berbalas pantun',g,ts+0.1); lockw(im,g,ts+0.2)
    htxt(im,'Dibalas, dibalas lagi',540,HY,60,g,78.42)
    if g>=80.88: ychip(im,'sampai kehabisan kata',540,CY,g,80.88,56,WHITE,INK)
    n=sum(1 for t,_,_ in CHAIN if g>=t)
    if n:
        tl=CHAIN[n-1][0]; e=eoe((g-tl)/0.3); h=104; step=124; bot=1085
        for i,(t0,side,icon) in enumerate(CHAIN[:n]):
            y=bot-h-(n-1-i)*step+(1-e)*step if i<n-1 else bot-h+(1-e)*40
            if y<560: continue
            a=cl((y-560)/70); dots=icon is None
            if side==0: chat_bubble(im,190,int(y),560,h,'head_smile',False,g,t0,a,icon,dots)
            else: chat_bubble(im,230,int(y),560,h,'head_laugh',True,g,t0,a,icon,dots,0.6 if dots else 0.0)
        if g>=81.05:                                  # sweat drop on the side that ran out of words
            dd=ImageDraw.Draw(im,'RGBA'); u=g-81.05; yy=bot-h-6+int(min(u,0.6)*30)
            dd.ellipse((864,yy,880,yy+22),fill=(150,205,255,230)); dd.polygon([(866,yy+6),(878,yy+6),(872,yy-10)],fill=(150,205,255,230))
    return im
# ------------------------------------------------------------------ S11  81.9 - 85.05  tahan tombol hati untuk kasih reaksi
def S11(g):
    ts=BND[11]; im=bg4(g,'navy')
    vt=max(21.77,g-60.13); v=(295,520,1.1)
    wide(im,g,ts,vscreen(vt,v,(),[(83.3,(85,773)),(84.83,(106,709))],g,'vid2'),taps=[83.3,84.83])
    if g>=83.6: label(im,'tahan, pilih emoji',858,yk(709,v),g,83.6,'r',28)
    header(im,11,'Kasih reaksi',g,ts+0.1); lockw(im,g,ts+0.2)
    htxt(im,'Suka pantunnya?',540,HY,62,g,82.04)
    ychip(im,'tahan tombol hati',540,CY,g,83.1,58)
    return im
# ------------------------------------------------------------------ S12  85.05 - 94.05  jawaban pantun pembuka + BETUL APA BETUL?
def S12(g):
    ts=BND[12]; im=bg4(g,'sun')
    header(im,12,'Jawabannya',g,ts+0.1); lockw(im,g,ts+0.2)
    if g<91.7:
        htxt(im,'Lanjutan pantun tadi',540,HY,60,g,85.24)
        if g>=87.04: ychip(im,'nasihat balas budi',540,CY,g,89.36,54)
    else:
        htxt(im,'Tebakanmu benar?',540,HY,62,g,91.78)
        if g>=92.98: ychip(im,'BETUL APA BETUL?',540,CY,g,92.98,64,WHITE,INK)
    pcard(im,g,ts+0.1,[(H1,YEL),(H2,CYAN),(H3,YEL),(H4,CYAN)])
    if g>=92.98:
        qbubble(im,930,600,g,93.05,46)
    return im
# ------------------------------------------------------------------ S13  94.05 - end  "KEPROK ATUH!" -> CTA + ajakan berkomentar
def comment_card(im,g,t0,t_chip):
    """closing question that invites comments (narration rule): stays on screen until the last frame"""
    if g>=t0: cue(t0,'pop')
    p=eb((g-t0)/0.6)
    if g<t0: return
    w,h=680,300; x=540-w//2; y=760
    Lc=glass(w,h,36).copy(); d=ImageDraw.Draw(Lc)
    d.rounded_rectangle((w//2-34,20,w//2+34,68),radius=14,fill=YEL); d.polygon([(w//2-16,64),(w//2+6,64),(w//2-20,86)],fill=YEL)
    for k in (-16,0,16): d.ellipse((w//2+k-5,39,w//2+k+5,49),fill=INK)
    l1,l2='Masih ingat pantun dari','nenek atau ibumu?'; f=_fit(l1,42,w-70)
    d.text((w//2,126),l1,font=f,fill=WHITE,anchor='mm'); d.text((w//2,178),l2,font=f,fill=WHITE,anchor='mm')
    LY.note('card','komentar',(x+35,y+100,x+w-35,y+200),g)
    pa(im,Lc,x,int(y+(1-cl(p))*200),cl(p*2))
    ychip(im,'Tulis di komentar ya!',540,y+206,g,t_chip,44)
def cta_card(g):
    im=bg4(g,'sun'); confetti(im,g,94.23)
    ir,irx,iy=idle(g); p=eoe((g-CTA_T-0.3)/1.2); q=eio3((g-98.3)/0.6)
    if q<1: phone_crop(im,vscreen(5.5,(295,60,1.1),(),(),g,'vid2'),540,740+iy+(1-p)*500+q*600,0.66,ir*0.4,irx,0,cl(p*3)*(1-q),fade=(1170,1250))
    logo_w(im,540,300,150,g,CTA_T-1.0)
    htxt(im,'Yuk, hidupkan lagi',540,486,64,g,CTA_T+0.2,dur=0.7)
    ychip(im,'pantun Sambas bersama SambasKu',540,580,g,96.56,44)
    comment_card(im,g,98.52,101.0)
    return im
def S13(g):
    ts=BND[13]; im=bg4(g,'sun'); confetti(im,g,94.23)
    if g>=94.23:
        e=eoe((g-94.23)/0.8); ch=spr('chibi_cheer',230,True); b=1130
        pa(im,ch,int(830-ch.width/2),int(b-ch.height+(1-e)*300-abs(math.sin(g*3.2))*14),cl(e*2))
        ch2=ch.transpose(Image.FLIP_LEFT_RIGHT); pa(im,ch2,int(220-ch2.width/2),int(b-ch2.height+(1-e)*300-abs(math.sin(g*3.2+1.2))*14),cl(e*2))
    logo_w(im,540,300,190,g,ts+0.05,(ts+0.5,0.9))
    bigchip(im,'KEPROK ATUH!',600,g,94.23,88)
    if g>=CTA_T-0.05:
        k=cl((g-CTA_T)/0.9); c=cta_card(g)
        r=eio3(k)*1300; a=np.clip(r-DD+0.5,0,1); ring=np.clip(1-np.abs(DD-(r+16))/16,0,1)*(DD>r)
        A_=np.asarray(im).astype(np.float32); B_=np.asarray(c).astype(np.float32)
        o=A_*(1-a[...,None])+B_*a[...,None]; o=o*(1-ring[...,None]*0.9)+np.array(GOLD,np.float32)*ring[...,None]*0.9
        im=Image.fromarray(o.astype(np.uint8))
    return im
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13]

TW=0.36
def frame4(fi):
    g=fi/FPS; i=max(j for j in range(NS) if g>=BND[j]-1e-6) if g<BND[-1] else NS-1
    im=None
    if i>0 and g<BND[i]+TW*0.5 or (i<NS-1 and g>BND[i+1]-TW*0.5):
        j=i if (i>0 and g<BND[i]+TW*0.5) else i+1      # boundary index j: between scene j-1 and j
        p=(g-(BND[j]-TW*0.5))/TW
        A=SC4[j-1](g); B=SC4[j](g); im=streak(A,B,cl(p))
    else:
        im=SC4[i](g)
    im=char4.punch(im,g)              # camera punch-in on the reactions: the scene only, BEFORE the presenter, so the
    presenter(im,g,CUES)              # pixel art is never resampled (it moves on its own: jump, jolt)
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
        '-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),'-g','30',base+'.tmp.mp4'],stdin=subprocess.PIPE)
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
# Most cues register themselves: ychip/card -> pop, label/wnode/qbubble -> blip, burst -> sparkle, screen taps -> tap,
# and every scene cut -> whoosh. SFX only lists what a helper cannot know: key points (chime), applause, the CTA swell,
# the opening logo. [time, kind, gain_db]
SFX=[
    [12.78,'chime',-3],                                   # "termasuk Melayu Sambas"
    [18.56,'chime',-3],                                   # "mulang-mulangkan"
    [29.6,'crickets',0],                                  # "makin jarang terdengar"
    [30.95,'chime',0],                                    # "INAMA SYUDUDU!"
    [34.22,'chime',-2],                                   # "fitur Pantun"
    [57.8,'boing',0],                                     # "langsung menegur"
    [62.7,'chime',-2],                                    # "pola rima cocok"
    [81.3,'crickets',0],                                  # "kehabisan kata"
    [87.04,'chime',-2],                                   # jawaban pantun pembuka
    [94.23,'claps',0],                                    # "KEPROK ATUH!"
    [CTA_T+0.35,'swell',0],                               # CTA iris
]
def sfx_cues():
    """transitions + cues the helpers logged while rendering (build/sNN.sfx.json) + the manual SFX list"""
    import glob
    auto={}
    for f in glob.glob(SP+BD4+'s[0-9][0-9].sfx.json'):
        for t,k,g_ in json.load(open(f)): auto[(t,k)]=max(g_,auto.get((t,k),-99))
    if not auto: print('note: no build/sNN.sfx.json yet, only transitions + SFX (render once with: all)')
    return thin_cues(sorted([[BND[j],'whoosh',0] for j in range(1,NS)]+[[t,k,g_] for (t,k),g_ in auto.items()]+SFX))
SFX_RANK={'crickets':7,'scratch':7,'kaching':7,'boing':7,'flutter':7,'chime':6,'claps':5,'swell':5,'tap':4,'pop':3,'blip':2}     # one main sound per moment; sparkle/whoosh ride along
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
COVER=dict(title=['Berbalas pantun','di SambasKu'],chip='tulis atau rekam suara',bg='sun',
           screen=lambda: vscreen(5.5,(295,130,1.1),(),(),0.0,'vid2'),pose='point')
def cover(out):
    g=999.0; im=bg4(58.0,COVER['bg'])
    logo_w(im,540,300,140,g,0)
    y=470
    for line in COVER['title']: htxt(im,line,540,y,88,g,0); y+=104
    ychip(im,COVER['chip'],540,y+10,g,0,70)
    phone_crop(im,COVER['screen'](),540,y+150,1.15,0,0,0,1.0,fade=(1380,1520))
    t=next(t for t,p_,f in CUES if p_==COVER['pose'])+0.6          # a frame where the presenter makes that gesture
    layer,x,y_=char4.render_presenter(t,CUES,lambda _g:0.0,540,1580,rise_t=-9)
    glow=blob(1180,(255,214,120),0.6); pa(im,glow,540-glow.width//2,1680-glow.height//2,1.0)
    pa(im,layer,x,y_,1.0)
    im.save(SP+out,quality=92); print(SP+out)
if __name__=='__main__':
    if sys.argv[1]=='cover':
        cover(sys.argv[2] if len(sys.argv)>2 else 'cover.jpg'); sys.exit()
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
