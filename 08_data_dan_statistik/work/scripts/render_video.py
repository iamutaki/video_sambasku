import sys, os, math, subprocess, json, random
import numpy as np, cv2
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
# ------------------------------------------------------------------ 08_data_dan_statistik: two voices, roles swapped
# Presenter (narrator voice) = tokoh kedua (old man in a black peci, t2_* poses); lawan bicara (the TOKOH2 lines) = the
# usual SambasKu presenter. Voices were generated per line; work/voice_main.wav and work/voice_lawan.wav hold each
# speaker alone (same timeline as the mix), so each mouth moves only on its own voice.
CTA_T=112.9                      # iris reveal of the closing card
SUN={11,12,13}                   # sunset scenes; everything else is navy
PIP={2,3,4,7,8,10}               # single-screenshot scenes: presenter shrinks into a circle, phone goes wide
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
# dialog windows: the lawan bicara slides in from the left, the presenter steps right (non-PIP scenes only)
DUO=[(BND[1],BND[2]-0.4),(BND[6],BND[7]-0.4),(BND[9],BND[10]-0.4),(101.95,BND[12]-0.4),(BND[13],CTA_T)]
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
    if d>0.001 and m<0.999:                      # lawan bicara: the main presenter, flipped to face the old man
        lx=int(-320+(LAW_X+320)*d)
        ll,x_,y_=char4.render_presenter(g,LCUES,ENV_L,lx,ey+16,rise_t=-9,react=LREACT,seed=8)
        glow=blob(int(gs*0.8),(120,200,255) if not sun else (255,220,140),0.45)
        pa(im,glow,lx-glow.width//2,int(ey+100*LY.PRES_K/2.4)-glow.height//2,fade*d)
        pa(im,fade_bottom(ll,y_),x_,y_,fade*cl(d*1.6))
    layer,x,y=char4.render_presenter(g,cues,ENV_M,ex,ey,rise_t=0.15,rise_dur=0.9)
    if m<0.999:                                  # full presenter at the bottom; slides down and fades into the circle
        dy=int(eio3(m)*520); a_=fade*(1-m)
        glow=blob(gs,(255,214,120) if sun else (110,150,255),0.60 if sun else 0.55)
        pa(im,glow,ex-glow.width//2,int(ey+100*LY.PRES_K/2.4)-glow.height//2+dy,a_)
        pa(im,fade_bottom(layer,y),x,y+dy,a_)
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
    """presenter's face in a ringed circle (picture-in-picture), lip-flap and blink keep running"""
    r=LY.PIP_R; cx,cy=LY.PIP_C; d=2*r
    face=layer.crop((320,20,760,460)).resize((d,d),Image.LANCZOS)    # peci top included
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
def mk_cues(raw):
    P=json.load(open(PF)); starts=[b for a,b in P]
    def S(t): return min(starts,key=lambda s:abs(s-t))-0.14 if min(abs(s-t) for s in starts)<0.4 else t-0.14
    return [(0.0 if t==0 else S(t),p,f) for t,p,f in raw]
# presenter (old man) poses at the starts of his lines; listening poses while the lawan talks. Faces left in the duo.
CUES=mk_cues([(0.0,'t2_open',0),(5.0,'t2_point',0),(10.3,'t2_think',0),(14.16,'t2_point',0),(19.07,'t2_open',1),
    (26.06,'t2_point',1),(31.11,'t2_open',0),(36.89,'t2_point',0),(43.91,'t2_think',1),(45.3,'t2_open',1),
    (49.83,'t2_point',1),(55.86,'t2_arms',0),(60.0,'t2_open',0),(62.42,'t2_point',0),(65.95,'t2_open',1),
    (71.96,'t2_point',1),(76.82,'t2_arms',0),(82.70,'t2_point',0),(87.68,'t2_open',0),(91.77,'t2_point',1),
    (97.31,'t2_open',1),(101.9,'t2_think',0),(106.07,'t2_point',0),(110.7,'t2_arms',0),(113.09,'t2_point',0)])
LCUES=mk_cues([(0.0,'open',1),(10.38,'point',1),(14.16,'think',1),(55.86,'think',1),(60.0,'open',1),
    (76.82,'open',1),(101.95,'think',1),(103.88,'open',1),(110.7,'arms',1)])
REACT=[(16.2,'laugh'),(60.0,'shock'),(80.4,'laugh'),(95.3,'sparkle'),(109.35,'laugh'),(110.78,'jump')]
LREACT=[(14.3,'confused'),(60.05,'shock'),(81.6,'laugh'),(103.95,'shock'),(110.78,'jump')]
char4.REACT=REACT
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
# ------------------------------------------------------------------ 08 helpers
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
    pa(im,r,int(x+tail*(1-s)),int(y+(h+40)*(1-s)),cl(p*2.5)*q)
def counter(im,val,cx,y,sz,g,t0,dur=1.2,suffix='',col=WHITE):
    """number that rolls up from 0 (headline position)"""
    if g<t0: return
    v=int(round(val*eoe((g-t0)/dur))); txt=f'{v:,}'.replace(',','.')+suffix
    f=font(sz,'Bold'); w=f.getlength(txt); bb=f.getbbox(txt); LY.note('text',txt,(cx-w/2,y+bb[1],cx+w/2,y+bb[3]),g)
    p=eb((g-t0)/0.45); d=ImageDraw.Draw(im); s=0.7+0.3*p
    ff=font(max(8,int(sz*s)),'Bold'); d.text((cx,y+sz*0.55),txt,font=ff,fill=col,anchor='mm')
_DOTS={}
def _dots(n,seed,w):
    k=(n,seed,w)
    if k not in _DOTS:
        r=random.Random(seed); _DOTS[k]=[(r.uniform(14,w-14),r.uniform(14,w-14),r.random()) for _ in range(n)]
    return _DOTS[k]
def density_box(im,x,y,w,n,g,t0,label,col,dur=1.2,hl=0.0):
    """1 km2 square filled with n people-dots (dot count rolls up), big number under it"""
    if g<t0: return
    p=eb((g-t0)/0.5); L=glass(w,w,28).copy(); d=ImageDraw.Draw(L)
    k=int(n*eoe((g-t0-0.15)/dur)); rr=6 if n>100 else 11
    for i,(dx,dy,ph) in enumerate(_dots(n,n,w)[:k]):
        bob=2*math.sin(g*3+ph*6); d.ellipse((dx-rr,dy-rr+bob,dx+rr,dy+rr+bob),fill=col)
    d.rounded_rectangle((14,14,150,58),radius=20,fill=(8,16,48,230)); d.text((82,37),'1 km²',font=font(28,'Bold'),fill=WHITE,anchor='mm')
    if hl>0.01: ImageDraw.Draw(L).rounded_rectangle((2,2,w-3,w-3),radius=28,outline=YEL+(int(255*hl),),width=8)
    pa(im,L,x,int(y+(1-cl(p))*160),cl(p*2))
    counter(im,n,x+w//2,y+w+18,84,g,t0+0.15,dur,'',col)
    if g>=t0+0.5:
        f=font(30,'Bold'); tw=f.getlength(label); LY.note('text',label,(x+w/2-tw/2,y+w+120,x+w/2+tw/2,y+w+156),g)
        ImageDraw.Draw(im).text((x+w//2,y+w+138),label,font=f,fill=SOFT,anchor='mm')
def browser(im,img,view,g,t_in,hls=(),x=90,y=580,w=900,h=470,url='opendata.sambas.go.id'):
    """desktop page inside a browser card: view=(x0,y0,width) in source px; hls=[(ta,tb,rect)] gold outlines"""
    if g<t_in: return
    p=eb((g-t_in)/0.6); bar=56; x0,y0,vw=view; vh=vw*(h-bar)/w
    crop=img.crop((int(x0),int(y0),int(x0+vw),int(y0+vh))).resize((w,h-bar),Image.BICUBIC)
    card=Image.new('RGBA',(w,h),(236,238,244,255)); card.paste(crop,(0,bar)); d=ImageDraw.Draw(card,'RGBA')
    for k,c in enumerate(((236,96,90),(246,190,60),(98,196,98))): d.ellipse((22+k*28,bar//2-8,38+k*28,bar//2+8),fill=c)
    d.rounded_rectangle((130,10,w-24,bar-10),radius=18,fill=(255,255,255)); d.text((154,bar//2),url,font=font(24,'Medium'),fill=(70,80,110),anchor='lm')
    k=w/vw
    for ta,tb,r in hls:
        a=min(eoe((g-ta)/0.35),eoe((tb-g)/0.3))
        if a>0.01:
            pul=3*math.sin(g*6); d.rounded_rectangle(((r[0]-x0)*k-pul,(r[1]-y0)*k+bar-pul,(r[2]-x0)*k+pul,(r[3]-y0)*k+bar+pul),radius=14,outline=GOLD+(int(255*a),),width=5)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=26,fill=255); card.putalpha(m)
    sh=Image.new('RGBA',(w+40,h+40),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((20,28,w+20,h+28),radius=30,fill=(0,0,0,110)); sh=sh.filter(ImageFilter.GaussianBlur(12))
    oy=int(y+(1-cl(p))*220); pa(im,sh,x-20,oy-20,cl(p*2)); pa(im,card,x,oy,cl(p*2))
def table_card(w=300,h=200):
    """a dull grey data table (the 'pening' pile)"""
    L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((0,0,w-1,h-1),radius=14,fill=(214,218,228,255),outline=(150,156,172,255),width=3)
    d.rectangle((0,0,w,34),fill=(160,166,184,255))
    for r in range(1,6): d.line((0,34+r*28,w,34+r*28),fill=(170,176,192,255),width=2)
    for c in range(1,4): d.line((c*w//4,0,c*w//4,h),fill=(170,176,192,255),width=2)
    rr=random.Random(w+h)
    for r in range(6):
        for c in range(4):
            if r: d.rounded_rectangle((c*w//4+10,34+(r-1)*28+9,c*w//4+10+rr.randint(20,48),34+(r-1)*28+19),radius=4,fill=(120,128,148,255))
    return L
TABLE=None
PILE=[(56.0,250,640,-14),(56.5,560,600,9),(57.1,380,720,-4),(57.6,690,760,15),(58.2,200,820,7),(58.8,520,860,-11)]
def table_pile(im,g,t_out=60.0):
    global TABLE
    if TABLE is None: TABLE=table_card()
    for k,(t0,x,y,ang) in enumerate(PILE):
        if g<t0: continue
        cue(t0,'paper',-8)
        u=eoe((g-t0)/0.45); yy=y-(1-u)*500; a=cl((g-t0)*4)
        if g>t_out:                                # INAMA: the pile bursts away
            v=eoe((g-t_out)/0.6); dx=(x-540)*1.6*v; yy+= (y-700)*1.2*v-200*v; a*=1-v; ang=ang+120*v*(1 if k%2 else -1)
        else: dx=0
        r=TABLE.rotate(ang,Image.BICUBIC,expand=True)
        pa(im,r,int(x+dx-r.width/2),int(yy-r.height/2),a)
def mini_chart(im,g,t0,x=170,y=600,w=740,h=360):
    """after INAMA: a colourful line chart draws itself where the tables were"""
    if g<t0: return
    p=eb((g-t0)/0.5); L=glass(w,h,30).copy(); d=ImageDraw.Draw(L)
    for k in range(4): d.line((40,60+k*70,w-30,60+k*70),fill=(70,96,170,255),width=2)
    u=eoe((g-t0-0.2)/1.0); pts1=[(50+i*(w-90)/6,250-[20,60,40,110,90,150,170][i]) for i in range(7)]
    pts2=[(50+i*(w-90)/6,280-[10,30,60,50,90,80,120][i]) for i in range(7)]
    for pts,col in ((pts1,YEL),(pts2,(120,200,255))):
        n=max(2,int(len(pts)*u)+1); seg=pts[:min(len(pts),n)]
        if len(seg)>=2: d.line(seg,fill=col,width=8,joint='curve')
        for q in seg: d.ellipse((q[0]-8,q[1]-8,q[0]+8,q[1]+8),fill=col)
    pa(im,L,x,int(y+(1-cl(p))*150),cl(p*2))
def bars_card(im,g,t_in,rows,x=70,y=590,w=810,h=390):
    """answer card: horizontal bars, each row revealed at its time ('?' and a grey stub before)"""
    if g<t_in: return
    p=eb((g-t_in)/0.55); L=glass(w,h,32).copy(); d=ImageDraw.Draw(L); mx=max(r[1] for r in rows)
    for i,(name,val,tr,col) in enumerate(rows):
        yy=70+i*112; on=g>=tr
        d.text((36,yy),name if on else '?????',font=font(38,'Bold'),fill=WHITE if on else (120,136,190),anchor='lm')
        bx=300; bw=w-bx-140
        if on:
            u=eoe((g-tr)/0.8); ln=max(14,int(bw*val/mx*u))
            d.rounded_rectangle((bx,yy-24,bx+ln,yy+24),radius=24,fill=col)
            d.text((bx+ln+16,yy),f'{int(round(val*u))}',font=font(44,'Bold'),fill=col,anchor='lm')
        else:
            d.rounded_rectangle((bx,yy-24,bx+60,yy+24),radius=24,fill=(60,80,140)); d.text((bx+80,yy),'?',font=font(44,'Bold'),fill=(120,136,190),anchor='lm')
    d.text((36,h-32),'jiwa per km²  -  Data Penduduk Kab. Sambas 2025 (Open Data Sambas)',font=font(22,'Medium'),fill=SOFT,anchor='lm')
    LY.note('card','bars',(x,y,x+w,y+h),g)
    pa(im,L,x,int(y+(1-cl(p))*200),cl(p*2))
def crowd(im,g,hops,y=1000,n=9,col=(12,22,60)):
    """audience silhouettes along the bottom of the content zone; they jump at each hop time"""
    d=ImageDraw.Draw(im,'RGBA')
    for i in range(n):
        x=110+i*(780/(n-1)); lift=0.0
        for t in hops:
            u=g-t-0.03*i
            if 0<=u<0.5: lift=max(lift,math.sin(math.pi*u/0.5)*46)
        yy=y-lift; s=1+0.12*((i*37)%3)
        d.rounded_rectangle((x-46*s,yy+40*s,x+46*s,yy+160*s),radius=int(40*s),fill=col+(235,))
        d.ellipse((x-30*s,yy-22*s,x+30*s,yy+38*s),fill=col+(235,))
        if lift>8:                                # arms up while jumping
            d.line((x-40*s,yy+60*s,x-64*s,yy-10*s),fill=col+(235,),width=int(16*s)); d.line((x+40*s,yy+60*s,x+64*s,yy-10*s),fill=col+(235,),width=int(16*s))
def inapp_screen():
    """in-app browser screen (589 px wide, like the app screenshots) showing the Open Data page"""
    if 'inapp' in SRC: return SRC['inapp']
    im=Image.new('RGB',(589,1280),(10,10,12)); d=ImageDraw.Draw(im)
    d.text((40,150),'x',font=font(34,'Bold'),fill=WHITE,anchor='mm')
    d.rounded_rectangle((80,126,560,176),radius=24,fill=(34,34,40)); d.text((104,151),'opendata.sambas.go.id',font=font(24,'Medium'),fill=(220,220,230),anchor='lm')
    pg=V2.src('weblist'); pg=pg.resize((589,int(pg.height*589/pg.width)),Image.LANCZOS); im.paste(pg,(0,196))
    ab=V2.src('webabout'); ab=ab.resize((589,int(ab.height*589/ab.width)),Image.LANCZOS); im.paste(ab.crop((0,0,589,1280-196-pg.height)),(0,196+pg.height))
    SRC['inapp']=im; return im
SRC={}
# ------------------------------------------------------------------ S0  0 - 10.25  hook: 559 vs 47 orang per km2
def S0(g):
    im=bg4(g,'navy')
    if g<5.0:
        counter(im,559,540,HY-10,92,g,0.25,1.3,' orang!',YEL)
        if g>=3.65: ychip(im,'dalam 1 km persegi',540,CY+30,g,3.65,56)
    else:
        htxt(im,'Ada kecamatan sepadat itu...',540,HY,56,g,5.0)
        if g>=7.79: ychip(im,'ada juga yang cuma 47!',540,CY,g,7.79,54,WHITE,INK)
    hl=min(eoe((g-5.2)/0.3),1-eoe((g-7.6)/0.3)) if 5.2<g<7.9 else 0.0
    density_box(im,110,580,350,559,g,0.25,'orang per km²',YEL,1.3,hl)
    density_box(im,590,580,350,47,g,7.79,'orang per km²',(120,200,255),0.8)
    if g>=9.55: qbubble(im,540,560,g,9.55,50)
    return im
# ------------------------------------------------------------------ S1  10.25 - 19.0  dialog: "pasti kecamatan Sambas!" / "balom tantu"
KMAP_SAMBAS=(293,802)
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    htxt(im,'Kecamatan mana?',540,HY,62,g,ts+0.05)
    v=vk(g,[(ts,(295,330,1.1)),(12.6,(295,330,1.1)),(13.3,(300,560,1.9))])
    scr=sshot('kmap',v,[(13.3,18.8,[(232,770,352,850)])],(),g)
    phone_crop(im,scr,735,560,0.62,0,0,0,cl((g-ts)*3),fade=(980,1080))
    if g>=13.32 and g<14.1: label(im,'pasti Sambas?',860,640,g,13.32,'r',30)
    say(im,'Ape ye? Yang padat pasti kecamatan Sambas!',g,10.38,13.95,w=480)
    if g>=14.16:
        ychip(im,'Eits, balom tantu!',540,CY,g,14.16,56)
        teaser(im,'jawabannye di akhir video',g,16.48,19.2)
    return im
# ------------------------------------------------------------------ S2  19.0 - 30.95  fitur Data & Statistik, buka dari Eksplorasi
DS_TILE=(82,900)
def trect(c): return (c[0]-64,c[1]-46,c[0]+64,c[1]+76)
def S2(g):
    ts=BND[2]; im=bg4(g,'navy')
    v=vk(g,[(ts,(295,90,1.1)),(26.0,(295,90,1.1)),(27.2,(295,420,1.1)),(28.9,(295,420,1.1)),(29.4,(190,760,1.7))])
    hl=[(23.77,25.9,[trect(DS_TILE)]),(27.42,28.9,[(10,470,580,1010)]),(29.3,31.5,[trect(DS_TILE)])]
    wide(im,g,ts,sshot('explore',v,hl,[(29.23,DS_TILE)],g),taps=[29.23])
    header(im,1,'Fitur baru',g,ts+0.1); lockw(im,g,ts+0.2)
    if g<23.7:
        htxt(im,'Angka seperti ini',540,HY,62,g,19.07)
        if g>=21.56: ychip(im,'ada di SambasKu!',540,CY,g,21.56,58)
    elif g<26.0:
        htxt(im,'Data & Statistik',540,HY,70,g,23.77)
    else:
        htxt(im,'Caranya gampang',540,HY,62,g,26.06)
        chip_seq(im,[(27.42,'Buka Eksplorasi'),(29.23,'ketuk Data & Statistik')],540,CY,g,52)
    return im
# ------------------------------------------------------------------ S3  30.95 - 36.8  kabupaten + kecamatan, desa menyusul
CH_KAB=(123,216,253,257); CH_KEC=(263,216,395,257); CH_DESA=(405,216,484,257)
def S3(g):
    ts=BND[3]; im=bg4(g,'navy')
    v=vk(g,[(ts,(295,120,1.1)),(31.9,(295,120,1.1)),(32.5,(250,150,1.5))])
    hl=[(32.02,33.9,[CH_KAB,CH_KEC]),(33.98,37.2,[CH_DESA])]
    wide(im,g,ts,sshot('dlist',v,hl,[(32.02,(188,236)),(32.71,(329,236))],g),taps=[32.02,32.71])
    header(im,2,'Jenis data',g,ts+0.1); lockw(im,g,ts+0.2)
    htxt(im,'Kabupaten & kecamatan',540,HY,60,g,31.11)
    if g>=33.98: ychip(im,'data desa menyusul',540,CY,g,33.98,52,WHITE,INK)
    return im
# ------------------------------------------------------------------ S4  36.8 - 43.7  satu kecamatan: Wilayah > pilih > tab Data & statistik
def S4(g):
    ts=BND[4]; im=bg4(g,'navy')
    if g<39.75:
        v=vk(g,[(ts,(295,420,1.1)),(37.9,(295,420,1.1)),(38.6,(200,380,1.6))])
        scr=sshot('explore',v,[(38.78,39.8,[trect((82,507))])],[(39.22,(82,507))],g)
    elif g<41.2:
        v=vk(g,[(39.75,(295,300,1.1)),(40.1,(240,520,1.35))])
        scr=sshot('kmap',v,[(40.0,41.3,[(40,690,170,850)])],[(40.3,(95,760))],g)
    elif g<41.85:
        scr=sshot('ksel',(295,700,1.1),[(41.2,41.9,[(37,1166,209,1204)])],[(41.37,(123,1185))],g)
    else:
        v=vk(g,[(41.85,(295,80,1.1)),(42.9,(295,80,1.1)),(43.4,(295,150,1.1))])
        scr=sshot('kdata',v,[(42.33,44.2,[(208,176,373,216)])],[(42.33,(290,196))],g)
    wide(im,g,ts,scr,taps=[39.22,40.3,41.37,42.33])
    header(im,3,'Per kecamatan',g,ts+0.1); lockw(im,g,ts+0.2)
    htxt(im,'Satu kecamatan saja?',540,HY,60,g,36.89)
    chip_seq(im,[(38.78,'1. Wilayah'),(40.0,'2. pilih kecamatan'),(41.37,'3. tab Data & statistik')],540,CY,g,52)
    return im
# ------------------------------------------------------------------ S5  43.7 - 55.75  sumber: Open Data Sambas, 400 set data
def S5(g):
    ts=BND[5]; im=bg4(g,'navy')
    header(im,4,'Sumber data',g,ts+0.1); lockw(im,g,ts+0.2)
    if g<49.75:
        v=(0,keys(g,[(ts,0.0),(46.0,0.0),(49.7,230.0)]),1327)
        browser(im,V2.src('webabout'),v,g,ts+0.1,[(45.3,47.0,(60,270,800,350)),(47.13,49.8,(880,205,1250,477))])
        if g<45.25: htxt(im,'Datanya dari mana?',540,HY,62,g,43.91)
        else:
            htxt(im,'Open Data Sambas',540,HY,66,g,45.3)
            if g>=47.13: ychip(im,'portal Satu Data Pemkab Sambas',540,CY,g,47.13,46)
    else:
        browser(im,V2.src('weblist'),(0,225,820),g,49.75,[(52.62,53.5,(56,556,290,598)),(53.57,54.9,(56,280,290,322)),(54.97,56.2,(56,498,290,546))])
        counter(im,400,540,HY-6,78,g,50.28,1.0,' set data!',YEL)
        chip_seq(im,[(52.62,'kesehatan'),(53.57,'ekonomi'),(54.97,'kependudukan')],540,CY,g,52,[(WHITE,INK),(YEL,INK),(WHITE,INK)])
    return im
# ------------------------------------------------------------------ S6  55.75 - 61.95  "paning kamek bacenye" -> INAMA SYUDUDU!
def S6(g):
    ts=BND[6]; im=bg4(g,'navy')
    if g<60.0: htxt(im,'Banyak tabel?',540,HY,62,g,55.86)
    table_pile(im,g,60.0)
    say(im,'Data pemerintah ye banyak inyan, paning kamek bacenye!',g,55.86,59.75,w=560)
    if g>=60.0:
        bigchip(im,'INAMA SYUDUDU!',HY+10,g,60.0,92)
        mini_chart(im,g,60.45)
    return im
# ------------------------------------------------------------------ S7  61.95 - 71.85  langsung jadi grafik: garis, batang, tabel; ketuk = ganti tahun
CHIP_G=(24,348,102,388); CHIP_V=(290,348,422,388); CHIP_T=(438,348,518,388)
def S7(g):
    ts=BND[7]; im=bg4(g,'navy')
    if g<68.4:
        v=vk(g,[(ts,(295,470,1.1)),(65.8,(295,470,1.1)),(66.5,(295,300,1.1))])
        scr=sshot('line',v,[(67.17,68.4,[CHIP_G])],[(67.17,(63,368))],g)
    else:
        v=vk(g,[(68.4,(295,300,1.1)),(69.6,(295,300,1.1)),(70.2,(295,560,1.1))])
        scr=sshot('vbar',v,[(68.4,69.0,[CHIP_V]),(69.05,69.6,[CHIP_T]),(70.2,72.2,[(25,648,565,770)])],[(68.25,(356,368)),(69.47,(444,930))],g)
    wide(im,g,ts,scr,taps=[67.17,68.25,69.47])
    header(im,5,'Grafik',g,ts+0.1); lockw(im,g,ts+0.2)
    if g<65.9:
        htxt(im,'Langsung jadi grafik',540,HY,62,g,62.42)
    else:
        htxt(im,'Pilih tampilannya',540,HY,62,g,65.95)
        if g<69.4: chip_seq(im,[(67.17,'garis'),(68.25,'batang'),(69.05,'tabel')],540,CY,g,56,[(YEL,INK),(WHITE,INK),(YEL,INK)])
        else: ychip(im,'ketuk = ganti tahun',540,CY,g,69.47,52)
    return im
# ------------------------------------------------------------------ S8  71.85 - 76.7  bandingkan sampai 3 kecamatan
def S8(g):
    ts=BND[8]; im=bg4(g,'navy')
    v=vk(g,[(ts,(295,190,1.1)),(73.9,(295,190,1.1)),(74.6,(295,470,1.1))])
    scr=sshot('cmp',v,[(73.58,74.5,[(25,232,565,280)]),(74.57,77.2,[(25,518,543,598)])],[(73.58,(295,256))],g)
    wide(im,g,ts,scr,taps=[73.58])
    header(im,6,'Bandingkan',g,ts+0.1); lockw(im,g,ts+0.2)
    htxt(im,'Mau cek perbedaan?',540,HY,62,g,71.96)
    if g>=74.3: ychip(im,'sampai 3 kecamatan!',540,CY,g,74.3,56)
    return im
# ------------------------------------------------------------------ S9  76.7 - 82.55  dialog: "usah bedabat di warong kopi agek"
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    header(im,6,'Bandingkan',g,ts+0.1); lockw(im,g,ts+0.2)
    htxt(im,'Usah bedabat agek!',540,HY,62,g,78.39)
    v=vk(g,[(ts,(295,470,1.1)),(80.2,(295,470,1.1)),(80.9,(400,780,1.6))])
    phone_crop(im,sshot('cmp',v,[(80.41,82.6,[(25,615,565,792)])],(),g),735,560,0.62,0,0,0,cl((g-ts)*3),fade=(980,1080))
    if g>=80.41: label(im,'mane yang paling ramai?',860,640,g,80.41,'r',28)
    say(im,'Jadi usah bedabat di warong kopi agek, mane yang paling ramai!',g,76.82,82.3,w=470)
    return im
# ------------------------------------------------------------------ S10 82.55 - 91.5  sumber tercantum, ketuk -> situs asli; data lain digali
def S10(g):
    ts=BND[10]; im=bg4(g,'navy')
    if g<85.5:
        v=vk(g,[(ts,(295,120,1.1)),(83.6,(295,120,1.1)),(84.3,(330,170,1.5))])
        scr=sshot('line',v,[(82.9,85.6,[(24,212,564,330)])],[(85.03,(532,270))],g)
    else:
        v=vk(g,[(85.5,(295,90,1.1)),(87.2,(295,90,1.1)),(88.2,(295,300,1.1))])
        scr=screen4(inapp_screen(),v,[],(),g)
    wide(im,g,ts,scr,taps=[85.03])
    header(im,7,'Sumber asli',g,ts+0.1); lockw(im,g,ts+0.2)
    if g<87.6:
        htxt(im,'Sumbernya tercantum',540,HY,60,g,82.70)
        if g>=85.03: ychip(im,'ketuk, buka situs aslinya',540,CY,g,85.03,50)
    else:
        htxt(im,'Data lain sedang digali',540,HY,58,g,87.68)
        if g>=89.58: ychip(im,'supaya sumbernya valid',540,CY,g,89.58,52,WHITE,INK)
    return im
# ------------------------------------------------------------------ S11 91.5 - 105.95  jawaban: Pemangkat 559, Paloh 47, Sambas 274
ROWS=[('Pemangkat',559,95.27,YEL),('Sambas',274,103.88,WHITE),('Paloh',47,99.16,(120,200,255))]
def S11(g):
    ts=BND[11]; im=bg4(g,'sun')
    header(im,8,'Jawabannya',g,ts+0.1); lockw(im,g,ts+0.2)
    if g<95.2: htxt(im,'Kecamatan terpadat?',540,HY,62,g,91.77)
    elif g<97.3: htxt(im,'PEMANGKAT!',540,HY,74,g,95.27,YEL)
    elif g<102.1: htxt(im,'Paling lowong: Paloh',540,HY,60,g,97.31)
    else: htxt(im,'Kecamatan Sambas?',540,HY,62,g,102.2)
    if 100.89<=g<102.1: ychip(im,'hampir 12 kali lipat!',540,CY,g,100.89,54)
    if g>=103.88: ychip(im,'274, bukan yang terpadat',540,CY,g,103.88,50,WHITE,INK)
    bars_card(im,g,ts+0.1,ROWS)
    if g>=95.27: burst(im,540,HY+40,g,95.3,18,300)
    return im
# ------------------------------------------------------------------ S12 105.95 - 110.5  BETUL APA BETUL? -> penonton: BETULLL!
BETUL_T=109.3                     # crowd answer (crowd_betul cue); narration leaves a 1.6 s gap after "BETUL?"
def S12(g):
    ts=BND[12]; im=bg4(g,'sun')
    htxt(im,'Data ternyata seru',540,HY,62,g,106.07)
    if g>=108.0: ychip(im,'BETUL APA BETUL?',540,CY,g,108.0,62,WHITE,INK)
    if 108.1<=g<BETUL_T: qbubble(im,930,600,g,108.1,46)
    if g>=BETUL_T:
        bigchip(im,'BETULLL!',700,g,BETUL_T,110)
        confetti(im,g,BETUL_T,1.4)
    crowd(im,g,[BETUL_T,BETUL_T+0.45],1000)
    return im
# ------------------------------------------------------------------ S13 110.5 - end  KEPROK ATUH! -> CTA + ajakan berkomentar
def comment_card(im,g,t0,t_chip):
    """closing question that invites comments (narration rule): stays on screen until the last frame"""
    if g>=t0: cue(t0,'pop')
    p=eb((g-t0)/0.6)
    if g<t0: return
    w,h=680,300; x=540-w//2; y=760
    Lc=glass(w,h,36).copy(); d=ImageDraw.Draw(Lc)
    d.rounded_rectangle((w//2-34,20,w//2+34,68),radius=14,fill=YEL); d.polygon([(w//2-16,64),(w//2+6,64),(w//2-20,86)],fill=YEL)
    for k in (-16,0,16): d.ellipse((w//2+k-5,39,w//2+k+5,49),fill=INK)
    l1,l2='Kecamatanmu padat','atau lowong?'; f=_fit(l1,46,w-70)
    d.text((w//2,126),l1,font=f,fill=WHITE,anchor='mm'); d.text((w//2,182),l2,font=f,fill=WHITE,anchor='mm')
    LY.note('card','komentar',(x+35,y+100,x+w-35,y+210),g)
    pa(im,Lc,x,int(y+(1-cl(p))*200),cl(p*2))
    ychip(im,'Tulis di komentar ya!',540,y+206,g,t_chip,44)
def cta_card(g):
    im=bg4(g,'sun'); confetti(im,g,110.76)
    ir,irx,iy=idle(g); p=eoe((g-CTA_T-0.3)/1.2); q=eio3((g-118.0)/0.6)
    if q<1: phone_crop(im,sshot('dlist',(295,120,1.1)),540,740+iy+(1-p)*500+q*600,0.66,ir*0.4,irx,0,cl(p*3)*(1-q),fade=(1170,1250))
    logo_w(im,540,300,150,g,CTA_T-1.0)
    htxt(im,'Cek data kecamatanmu',540,486,60,g,CTA_T+0.2,dur=0.7)
    ychip(im,'Eksplorasi > Data & Statistik',540,580,g,115.88,46)
    comment_card(im,g,118.54,121.11)
    return im
def S13(g):
    ts=BND[13]; im=bg4(g,'sun'); confetti(im,g,110.76)
    logo_w(im,540,300,190,g,ts+0.05,(ts+0.5,0.9))
    bigchip(im,'KEPROK ATUH!',600,g,110.76,88)
    crowd(im,g,[110.85,111.35,111.85],1000)
    if g>=CTA_T-0.05:
        k=cl((g-CTA_T)/0.9); c=cta_card(g)
        r=eio3(k)*1300; a=np.clip(r-DD+0.5,0,1); ring=np.clip(1-np.abs(DD-(r+16))/16,0,1)*(DD>r)
        A_=np.asarray(im).astype(np.float32); B_=np.asarray(c).astype(np.float32)
        o=A_*(1-a[...,None])+B_*a[...,None]; o=o*(1-ring[...,None]*0.9)+np.array(GOLD,np.float32)*ring[...,None]*0.9
        im=Image.fromarray(o.astype(np.uint8))
    return im
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13]
# ------------------------------------------------------------------ transitions (SKILL.md "Transisi bervariasi"): one kind per cut,
# never the same kind twice in a row; each kind has its own sound (TSND), cut/match are silent
TRANS={1:'cut',2:'whip',3:'zoom',4:'sweep',5:'dip',6:'cut',7:'glitch',8:'whip',9:'stack',10:'zoom',11:'iris',12:'cut',13:'stack'}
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
def frame4(fi):
    g=fi/FPS; i=scene_at(g); im=None
    for j in (i,i+1):
        if 1<=j<NS:
            k=TRANS.get(j,'sweep'); tw=TWK[k]
            if tw>0 and abs(g-BND[j])<tw/2:
                im=trans(k,SC4[j-1](g),SC4[j](g),cl((g-(BND[j]-tw/2))/tw),fi); break
    if im is None: im=SC4[i](g)
    im=char4.punch(im,g)              # camera punch-in on the reactions: the scene only, BEFORE the characters
    presenter(im,g,CUES)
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
# Most cues register themselves: ychip/card -> pop, label/qbubble/say -> blip, burst -> sparkle, screen taps -> tap,
# table pile -> paper; every cut gets its transition's own sound (TSND). SFX lists what a helper cannot know: key
# points (chime), jokes, the crowd (recorded samples in asset_library/sfx/samples), applause, the CTA swell. [t, kind, dB]
SFX=[
    [0.30,'impact',-3],                                   # "559 orang!" slams in
    [14.20,'scratch',-2],                                 # "Eits, balom tantu!"
    [23.90,'chime',-3],                                   # "fitur Data dan Statistik"
    [50.40,'chime',-3],                                   # "400 set data"
    [60.00,'chime',0],                                    # "INAMA SYUDUDU!"
    [61.60,'crowd_ooh',0],                                # penonton: Ooooh!
    [80.45,'boing',-2],                                   # "mane yang paling ramai!"
    [82.38,'crowd_laugh',0],                              # penonton tertawa
    [95.30,'chime',0],                                    # "PEMANGKAT!"
    [96.45,'crowd_wow',0],                                # penonton: Wooow!
    [103.90,'scratch',-3],                                # Kecamatan Sambas 274: tebakan meleset
    [BETUL_T,'crowd_betul',0],                            # penonton: BETULLL!
    [110.76,'claps',0],                                   # "KEPROK ATUH!"
    [110.95,'crowd_cheer',0],                             # penonton bersorak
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
COVER=dict(title=['Kecamatanmu','padat atau lowong?'],chip='Data & Statistik',bg='sun',
           screen=lambda: sshot('cmp',(295,470,1.1)),pose='t2_point')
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
