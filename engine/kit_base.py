import sys, os, math, subprocess, re, json, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import config as C
import glyphs
SP=C.WORK; AS=C.ASSETS; A=C.IN
MP3=C.find_audio()
W,H=1080,1920; FPS=C.FPS
DUR=C.duration(MP3)
CREAM=(250,250,248); INK=(16,26,62); GOLD=(214,168,46); TEAL=(26,48,120); DTEAL=(12,24,66)
LTEAL=(228,234,248); BROWN=(150,100,40); MUTED=(88,98,124); RED=(196,86,62)
FD=C.FD
# ---------- timing ----------
PF=SP+'pauses.json'
if not os.path.exists(PF):
    out=subprocess.run(['ffmpeg','-hide_banner','-i',MP3,'-af','silencedetect=noise=-28dB:d=0.22','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]
    en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
    json.dump(list(zip(st,en)),open(PF,'w'))
PAUSES=json.load(open(PF))
TARG=C.load_targets()
BND=[0.0]
SNAP=0.3                         # a cut snaps to a detected pause only when one is this close; otherwise the target
for t in TARG:                   # (from Whisper word timing) stands: silencedetect misses short pauses around exclamations
    best=min(PAUSES,key=lambda p:abs((p[0]+p[1])/2-t)); mid=(best[0]+best[1])/2
    BND.append(round(mid if abs(mid-t)<=SNAP else t,3))
BND.append(DUR)
NS=len(BND)-1
BEATS=[]                         # music beats on the video's clock, and the cuts nudged onto them (engine/beats.py)
if os.path.exists(SP+'beats.json'):
    _bj=json.load(open(SP+'beats.json')); BEATS=_bj['beats']
    if _bj['cuts_from']==BND[1:-1]: BND[1:-1]=_bj['cuts']
    else: print('note: work/beats.json belongs to other cuts, the nudges are ignored. Run engine/beats.py again',file=sys.stderr)
# ---------- audio envelope ----------
EF=SP+'env.npy'
if not os.path.exists(EF):
    raw=subprocess.run(['ffmpeg','-v','error','-i',MP3,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    n=len(a)//160; r=np.sqrt((a[:n*160].reshape(n,160)**2).mean(1))
    r=np.convolve(r,np.ones(5)/5,'same'); r=np.clip(r/np.percentile(r,95),0,1)
    np.save(EF,r)
ENV=np.load(EF)
def env(g): return float(ENV[min(max(int(g*100),0),len(ENV)-1)])
# ---------- helpers ----------
def cl(x,a=0,b=1): return max(a,min(b,x))
def eo(x): x=cl(x); return 1-(1-x)**3
def eio(x): x=cl(x); return 3*x*x-2*x**3
def eb(x):
    x=cl(x); c1=1.70158; c3=c1+1; return 1+c3*(x-1)**3+c1*(x-1)**2
_F={}
def font(sz,wt='Bold'):
    k=(sz,wt)
    if k not in _F: _F[k]=glyphs.load(FD+wt+'.ttf',sz)      # stops on characters Poppins cannot draw
    return _F[k]
_T={}
def tl(txt,sz,fill,wt='Bold'):
    k=(txt,sz,fill,wt)
    if k not in _T:
        f=font(sz,wt); w=int(f.getlength(txt))+24; h=int(sz*1.6)
        l=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(l).text((12,8),txt,font=f,fill=fill); _T[k]=l
    return _T[k]
def pa(im,l,x,y,al=1.0):
    x=int(x);y=int(y)
    if al<=0.01: return
    if al<0.99:
        l=l.copy(); l.putalpha(l.getchannel('A').point(lambda v:int(v*al)))
    im.paste(l,(x,y),l)
def T(im,txt,x,y,sz,fill=INK,wt='Bold',al=1.0,dy=0,anc='l'):
    l=tl(txt,sz,fill,wt); 
    if anc=='c': x-=l.width//2
    elif anc=='r': x-=l.width
    pa(im,l,x-12,y+dy-8,al)
def tw(txt,sz,wt='Bold'): return int(font(sz,wt).getlength(txt))
def headline(im,lines,x,y,g,t0,sz=84,anc='l',lh=1.17):
    for i,l in enumerate(lines):
        col=INK
        if isinstance(l,tuple): l,col=l
        e=eo((g-t0-0.12*i)/0.55)
        T(im,l,x,y+int(i*sz*lh),sz,col,'Bold',e,int((1-e)*34),anc)
def sub(im,lines,x,y,g,t0,sz=36,anc='l',col=MUTED):
    for i,l in enumerate(lines):
        e=eo((g-t0-0.1*i)/0.5)
        T(im,l,x,y+int(i*sz*1.4),sz,col,'Medium',e,int((1-e)*20),anc)
_C={}
def chip_layer(txt,col,sz=32):
    k=(txt,col,sz)
    if k not in _C:
        f=font(sz,'Medium'); h=int(sz*2.4); w=int(f.getlength(txt))+int(sz*3.4)
        S=3; l=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); d=ImageDraw.Draw(l)
        d.rounded_rectangle((0,0,w*S-1,h*S-1),radius=h*S//2,fill=(255,255,255,255),outline=col+(255,),width=4*S)
        r=int(sz*0.4); cx=int(sz*1.1)
        d.ellipse(((cx-r)*S,(h//2-r)*S,(cx+r)*S,(h//2+r)*S),fill=col+(255,))
        l=l.resize((w,h),Image.LANCZOS)
        ImageDraw.Draw(l).text((int(sz*1.85),h//2-sz*0.74+2),txt,font=f,fill=INK)
        _C[k]=l
    return _C[k]
def chip(im,txt,x,y,g,t0,col=TEAL):
    p=eb((g-t0)/0.45)
    if g<t0: return
    l=chip_layer(txt,col)
    s=max(p,0.01); w=max(1,int(l.width*s)); h=max(1,int(l.height*s))
    r=l.resize((w,h),Image.BILINEAR) if s<0.99 or s>1.01 else l
    pa(im,r,x,y+(l.height-h)//2,cl(p*1.4))
def chips(im,items,x,y,g,gap=96,cols=(TEAL,GOLD,BROWN,RED)):
    for i,(t0,txt) in enumerate(items): chip(im,txt,x,y+i*gap,g,t0,cols[i%len(cols)])
# sprites
_S={}
def spr(key,h,near=False):
    k=(key,h,near)
    if k not in _S:
        px=AS+'px/'+key+'.png'                   # refined pixel art (sprite_refine.py): always nearest, never blurred
        if os.environ.get('SAMBASKU_PIXEL','0')=='1' and os.path.exists(px):
            s=Image.open(px).convert('RGBA'); w=int(s.width*h/s.height); _S[k]=s.resize((w,h),Image.NEAREST)
        elif os.environ.get('SAMBASKU_HD','1')!='0' and os.path.exists(AS+'hd/'+key+'.png'):
            s=Image.open(AS+'hd/'+key+'.png').convert('RGBA'); w=int(s.width*h/s.height)   # 4x upscale, scaled DOWN: sharp
            _S[k]=s.resize((w,h),Image.LANCZOS)
        else:
            s=Image.open(AS+key+'.png').convert('RGBA'); w=int(s.width*h/s.height)
            _S[k]=s.resize((w,h),Image.NEAREST if near else Image.LANCZOS)
    return _S[k]
def bars(im,x,y,g):
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((x,y,x+118,y+62),radius=31,fill=(255,252,244),outline=TEAL,width=4)
    for i in range(4):
        v=env(g-0.045*i); h=10+int(34*v)
        bx=x+24+i*22; cy=y+31
        d.rounded_rectangle((bx,cy-h//2,bx+10,cy+h//2),radius=5,fill=TEAL if i%2==0 else GOLD)
def character(im,key,cx,bottom,h,g,t0=0,bar=True,near=False,flip=False):
    s=spr(key,h,near)
    if flip: s=s.transpose(Image.FLIP_LEFT_RIGHT)
    e=eo((g-t0)/0.7)
    bob=-env(g)*12-abs(math.sin(g*2.4))*3
    x=cx-s.width//2; y=bottom-s.height+int(bob)+int((1-e)*120)
    pa(im,s,x,y,cl(e*1.5))
    if bar and e>0.9: bars(im,x+s.width//2-30,y-72,g)
# images
SRC={}
def src(k):
    if k not in SRC:
        p=C.find(k)
        if p is None: raise SystemExit("input screenshot '%s' not found in %s (name the file with one of %s)"%(k,C.IN,C.ROLES[k]))
        import privacy; SRC[k]=privacy.apply(Image.open(p).convert('RGB'),os.path.basename(p))   # blur real people (assets_meta.json)
    return SRC[k]
# phone
SW,SH,BZ=476,1034,14; PW,PH=SW+2*BZ,SH+2*BZ
def _mk():
    S=3
    b=Image.new('RGBA',(PW*S,PH*S),(0,0,0,0)); d=ImageDraw.Draw(b)
    d.rounded_rectangle((0,0,PW*S-1,PH*S-1),radius=62*S,fill=(16,18,20,255))
    d.rounded_rectangle((3*S,3*S,PW*S-4*S,PH*S-4*S),radius=59*S,outline=(70,76,80,255),width=2*S)
    base=b.resize((PW,PH),Image.LANCZOS)
    m=Image.new('L',(SW*S,SH*S),0); ImageDraw.Draw(m).rounded_rectangle((0,0,SW*S-1,SH*S-1),radius=48*S,fill=255)
    mask=m.resize((SW,SH),Image.LANCZOS)
    t=Image.new('RGBA',(PW*S,PH*S),(0,0,0,0)); ImageDraw.Draw(t).ellipse(((PW//2-9)*S,(BZ+16)*S,(PW//2+9)*S,(BZ+34)*S),fill=(10,10,12,255))
    top=t.resize((PW,PH),Image.LANCZOS)
    sh=Image.new('RGBA',(PW+160,PH+160),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((80,100,80+PW,100+PH),radius=62,fill=(30,40,40,120))
    sh=sh.filter(ImageFilter.GaussianBlur(26))
    return base,mask,top,sh
PBASE,PMASK,PTOP,PSHADOW=_mk()
def screen(key,view,hls=(),g=0.0):
    cx,cy,z=view; im=src(key); w=589/z; h=1280/z
    x0=cl(cx-w/2,0,589-w); y0=cl(cy-h/2,0,1280-h)
    sc=im.resize((SW,SH),Image.BICUBIC,box=(x0,y0,x0+w,y0+h))
    k=SW/w
    for (ta,tb,rects) in hls:
        s=min(eo((g-ta)/0.3),eo((tb-g)/0.3))
        if s<=0.01: continue
        ov=Image.new('RGBA',(SW,SH),(6,18,20,int(120*s))); d=ImageDraw.Draw(ov)
        pul=3*math.sin(g*6)
        for r in rects:
            rr=((r[0]-x0)*k-pul,(r[1]-y0)*k-pul,(r[2]-x0)*k+pul,(r[3]-y0)*k+pul)
            d.rounded_rectangle(rr,radius=16,fill=(0,0,0,0))
        for r in rects:
            rr=((r[0]-x0)*k-pul,(r[1]-y0)*k-pul,(r[2]-x0)*k+pul,(r[3]-y0)*k+pul)
            d.rounded_rectangle(rr,radius=16,outline=GOLD+(int(255*s),),width=4)
        sc.paste(ov,(0,0),ov)
    return sc
def lerpv(a,b,t): return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
def seg_screen(g,segs):
    # segs: dict(t0,t1,key,v0,v1,hl)
    i=0
    for j,s in enumerate(segs):
        if g>=s['t0']: i=j
    def draw(s,gg):
        p=eio((gg-s['t0'])/(s['t1']-s['t0']))
        return screen(s['key'],lerpv(s['v0'],s['v1'],p),s.get('hl',()),gg)
    s=segs[i]; cur=draw(s,g)
    if i>0 and g<s['t0']+0.45:
        p=eio((g-s['t0'])/0.45); prev=draw(segs[i-1],min(g,segs[i-1]['t1']))
        out=Image.new('RGB',(SW,SH)); off=int(p*SW)
        out.paste(prev,(-off,0)); out.paste(cur,(SW-off,0)); return out
    return cur
def phone_at(im,scr,cx,top,scale=1.0,rot=0,al=1.0):
    p=PBASE.copy(); p.paste(scr,(BZ,BZ),PMASK); p.alpha_composite(PTOP)
    sh=PSHADOW
    if scale!=1.0 or rot:
        nw,nh=int(p.width*scale),int(p.height*scale)
        p=p.resize((nw,nh),Image.LANCZOS); sh=sh.resize((int(sh.width*scale),int(sh.height*scale)),Image.BILINEAR)
        if rot: p=p.rotate(rot,Image.BICUBIC,expand=True); sh=sh.rotate(rot,Image.BILINEAR,expand=True)
    x=int(cx-p.width/2); y=int(top)
    pa(im,sh,x-int(80*scale)+0,y-int(100*scale)+10,al)
    pa(im,p,x,y,al)

# ---------------- portrait specifics ----------------
BGC=CREAM
def mkbg():
    b=Image.new('RGB',(W,H),BGC); d=ImageDraw.Draw(b)
    for x in range(30,W,54):
        for y in range(30,H,54): d.ellipse((x-2,y-2,x+2,y+2),fill=(236,238,244))
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); od=ImageDraw.Draw(ov)
    od.polygon([(W*0.35,0),(W*0.75,0),(W*0.1,H),(-W*0.3,H)],fill=(228,233,245,120))
    od.ellipse((W-520,H-760,W+380,H+140),fill=(246,226,160,120))
    od.ellipse((-420,-300,420,540),fill=(228,234,248,150))
    ov=ov.filter(ImageFilter.GaussianBlur(5)); b.paste(ov,(0,0),ov); return b
BG=mkbg()
def cloud(u=8):
    rows=[(2,6,1),(1,8,2),(0,10,3),(0,11,4),(1,10,5)]
    l=Image.new('RGBA',(13*u,6*u),(0,0,0,0)); d=ImageDraw.Draw(l)
    for (x0,x1,y) in rows: d.rectangle((x0*u,(y-1)*u,(x1+1)*u,y*u+u-1),fill=(200,212,238,120))
    d.rectangle((3*u,0,6*u,u),fill=(200,212,238,120)); return l
CL=cloud()
def bg(g,clouds=True):
    im=BG.copy()
    if clouds:
        for (y,sp,x0) in ((470,14,100),(1020,10,700),(1640,12,300)):
            x=(x0+g*sp)%(W+400)-200; im.paste(CL,(int(x),y),CL)
    return im
# logo
def _logo():
    p=C.find('logo')
    if p:
        im=Image.open(p).convert('RGBA')
        if np.asarray(im)[...,3].min()<200: return im      # user logo only if it already has transparency
    return Image.open(AS+'logo_full_raw.png').convert('RGBA')
LG=_logo()
LOGO=LG.crop(LG.getbbox())
_a=np.asarray(LG)[...,3]>20
_rows=np.where(_a.any(1))[0]
MARK=LG.crop((0,105,800,625)); MARK=MARK.crop(MARK.getbbox())
TXTL=LG.crop((0,645,800,760)); TXTL=TXTL.crop(TXTL.getbbox())
def mk_lockup(h):
    mk=MARK.resize((int(MARK.width*h/MARK.height),h),Image.LANCZOS)
    th=int(h*0.46); tx=TXTL.resize((int(TXTL.width*th/TXTL.height),th),Image.LANCZOS)
    l=Image.new('RGBA',(mk.width+16+tx.width,h),(0,0,0,0)); l.paste(mk,(0,0),mk); l.paste(tx,(mk.width+16,(h-th)//2),tx); return l
LOCK=mk_lockup(66)
def lockup(im,x=60,y=62,al=1.0): pa(im,LOCK,x,y,al)
_LS={}
def logo(im,cx,top,hgt,g,t0,pop=True):
    e=eb((g-t0)/0.8)
    if g<t0: return
    s=max(e,0.02); k=(hgt)
    if k not in _LS: _LS[k]=LOGO.resize((int(LOGO.width*hgt/LOGO.height),hgt),Image.LANCZOS)
    l=_LS[k]; w=max(1,int(l.width*s)); h=max(1,int(l.height*s))
    r=l.resize((w,h),Image.BILINEAR) if abs(s-1)>0.02 else l
    pa(im,r,int(cx-w/2),int(top+(hgt-h)/2),cl(e*2))
# wipe
SLANT=200
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
UU=XX+SLANT*YY/H
def wipe(im,mode,p):
    p=eio(p); e=p*(W+SLANT+80)-40
    a=np.asarray(im).astype(np.float32)
    if mode=='cover':
        al=np.clip(e-UU+0.5,0,1); st=np.clip(1-np.abs(UU-(e+35))/35.0,0,1)*(UU>e)
    else:
        al=np.clip(UU-e+0.5,0,1); st=np.clip(1-np.abs(UU-(e-35))/35.0,0,1)*(UU<e)
    a=a*(1-al[...,None])+np.array(DTEAL,np.float32)*al[...,None]
    a=a*(1-st[...,None])+np.array(GOLD,np.float32)*st[...,None]
    return Image.fromarray(a.astype(np.uint8))
BND_cur=[0,0]
PT=480; PCX=540
def caption(im,items,g,side):
    cur=None
    for i,(t0,txt) in enumerate(items):
        if g>=t0: cur=(i,t0,txt)
    if not cur: return
    i,t0,txt=cur
    l=chip_layer(txt,(TEAL,GOLD,BROWN,RED)[i%4],36)
    p=eb((g-t0)/0.4); s=max(p,0.02)
    w=max(1,int(l.width*s)); h=max(1,int(l.height*s))
    r=l.resize((w,h),Image.BILINEAR) if abs(s-1)>0.02 else l
    x=60 if side=='R' else W-60-w
    pa(im,r,x,1600+(l.height-h)//2,cl(p*1.5))
def pscene(g,side,lines,subl,items,segs,char,hsz=74,csz=300,hy=150):
    ts=BND_cur[0]; im=bg(g)
    pe=eo((g-ts-0.1)/0.8)
    phone_at(im,seg_screen(g,segs),PCX,PT+int((1-pe)*1300),al=1)
    lockup(im)
    headline(im,lines,60,hy,g,ts+0.35,hsz)
    ys=hy+int(len(lines)*hsz*1.17)+12
    sub(im,subl,60,ys,g,ts+0.9,32)
    caption(im,items,g,side)
    character(im,char,900 if side=='R' else 180,1735,csz,g,ts+0.5)
    return im
def row1(c): return (c-66,470,c+66,585)
def row2(c): return (c-66,603,c+66,720)
def S0(g):
    im=bg(g)
    logo(im,540,110,660,g,0.3)
    headline(im,['Mengenal Sambas',('dalam Satu Genggaman',TEAL)],540,800,g,1.2,66,'c')
    e=eo((g-2.1)/0.7); d=ImageDraw.Draw(im); bw=int(e*520); d.rounded_rectangle((540-bw//2,980,540+bw//2,990),radius=5,fill=GOLD)
    if g>2.6:
        l=chip_layer('Inovasi digital untuk Kabupaten Sambas',TEAL,30); p=eb((g-2.6)/0.45); s=max(p,0.02)
        r=l.resize((max(1,int(l.width*s)),max(1,int(l.height*s))),Image.BILINEAR) if abs(s-1)>0.02 else l
        pa(im,r,540-r.width//2,1030+(l.height-r.height)//2,cl(p*1.5))
    e=eo((g-0.8)/0.8)
    pan=Image.open(AS+'panel_full.png').convert('RGB'); ph=540; pw=int(pan.width*ph/pan.height); pan=pan.resize((pw,ph),Image.LANCZOS)
    m=Image.new('L',pan.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,pw-1,ph-1),radius=30,fill=255)
    py=1190+int((1-e)*500)
    sh=Image.new('RGBA',(pw+100,ph+100),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((50,70,50+pw,70+ph),radius=30,fill=(30,40,80,100)); sh=sh.filter(ImageFilter.GaussianBlur(20))
    pa(im,sh,540-pw//2-50,py-50,cl(e*2)); im.paste(pan,(540-pw//2,py),m)
    ImageDraw.Draw(im).rounded_rectangle((540-pw//2,py,540+pw//2,py+ph),radius=30,outline=(255,255,255),width=6)
    if e>0.95: bars(im,540+pw//2-40,py-40,g)
    return im
def icon(kind):
    S=4; l=Image.new('RGBA',(130*S,130*S),(0,0,0,0)); d=ImageDraw.Draw(l)
    d.rounded_rectangle((0,0,130*S-1,130*S-1),radius=30*S,fill=(255,255,255,255),outline=INK+(255,),width=4*S)
    if kind=='search':
        d.ellipse((30*S,28*S,80*S,78*S),outline=DTEAL,width=9*S); d.line((74*S,74*S,100*S,100*S),fill=GOLD,width=12*S)
    elif kind=='chat':
        d.rounded_rectangle((26*S,30*S,104*S,82*S),radius=14*S,fill=GOLD); d.polygon([(44*S,80*S),(44*S,104*S),(68*S,80*S)],fill=GOLD)
        for i in range(3): d.ellipse(((44+i*18)*S,52*S,(54+i*18)*S,62*S),fill=(255,255,255))
    elif kind=='pin':
        d.ellipse((34*S,20*S,96*S,82*S),fill=RED); d.polygon([(38*S,66*S),(92*S,66*S),(65*S,108*S)],fill=RED); d.ellipse((53*S,39*S,77*S,63*S),fill=(255,255,255))
    else:
        for r in (16,32,48): d.arc((65*S-r*S,84*S-r*S,65*S+r*S,84*S+r*S),215,325,fill=TEAL,width=9*S)
        d.ellipse((57*S,76*S,73*S,92*S),fill=TEAL)
    return l.resize((130,130),Image.LANCZOS)
ICONS={k:icon(k) for k in ('search','chat','pin','wifi')}
def S1(g):
    im=bg(g); ts=BND[1]; lockup(im)
    headline(im,['Informasi kini',('jadi kebutuhan',TEAL),'penting'],60,150,g,ts+0.3,80)
    e=eo((g-ts-0.15)/0.7)
    cx,cy=540,900
    d=Image.new('RGBA',(700,700),(0,0,0,0)); ImageDraw.Draw(d).ellipse((8,8,692,692),fill=LTEAL+(255,),outline=TEAL+(255,),width=6)
    pa(im,d,cx-350,cy-350,e)
    ch=spr('chibi_laptop',620,True)
    pa(im,ch,int(cx-ch.width/2),int(cy-300+(1-e)*90+math.sin(g*2)*5),cl(e*2))
    if e>0.95: bars(im,cx-59,cy-418,g)
    for i,(k,x,y,t0) in enumerate((('search',170,590,ts+0.9),('chat',800,560,ts+1.6),('pin',830,1010,ts+2.4),('wifi',130,1030,ts+3.2))):
        p=eb((g-t0)/0.5)
        if g>=t0:
            ic=ICONS[k]; s=max(p,0.01); r=ic.resize((max(1,int(130*s)),max(1,int(130*s))),Image.BILINEAR) if abs(p-1)>0.02 else ic
            yy=y+math.sin(g*2.2+i*1.7)*10; pa(im,r,int(x-r.width/2),int(yy-r.height/2),cl(p*1.5))
    sub(im,['Di tengah perkembangan teknologi yang','semakin pesat, akses informasi menjadi','kebutuhan penting bagi masyarakat.'],540,1330,g,ts+1.2,36,'c')
    return im
def S2(g):
    ts=BND[2]
    segs=[dict(t0=ts,t1=BND[3],key='map',v0=(295,640,1.0),v1=(300,780,1.35),hl=[(ts+7.4,ts+10.2,[(205,735,345,860)])])]
    return pscene(g,'R',['Kabupaten',('Sambas',TEAL)],['Daerah yang kaya dan patut','dikenal serta dikembangkan'],
        [(14.6,'Sejarah'),(15.45,'Budaya'),(16.4,'Keindahan alam'),(17.5,'Potensi ekonomi')],segs,'bust_open')
def S3(g):
    ts=BND[3]
    segs=[dict(t0=ts,t1=BND[4],key='hub',v0=(295,650,1.0),v1=(295,640,1.12),
      hl=[(22.9,24.9,[row1(223)]),(24.9,26.5,[row2(223)]),(26.5,27.6,[row1(364)]),(27.6,30.6,[row1(505)]),(31.0,34.9,[row1(223),row1(364),row1(505),row2(223)])])]
    return pscene(g,'L',['Potensi berharga,',('dikenalkan ke dunia',TEAL)],['Wisata, budaya, kuliner dan','produk unggulan UMKM lokal'],
        [(23.0,'Wisata Temajuk'),(24.9,'Budaya Melayu'),(26.6,'Kuliner khas'),(27.9,'Produk UMKM lokal')],segs,'bust_arms',hsz=70)
def S4(g):
    ts=BND[4]; im=bg(g)
    headline(im,['Kini hadir sebuah gagasan','inovasi digital bernama'],540,150,g,ts+0.25,52,'c')
    k=eio((g-38.1)/0.7); pe=eo((g-ts-0.4)/0.9)
    top=PT+30+k*(1040-PT-30)+int((1-pe)*1400)
    phone_at(im,screen('home',(295,300,1.0),(),g),540,top,1.0-0.4*k)
    if g>38.7:
        logo(im,540,330,560,g,38.7)
        for i,(sx,sy) in enumerate(((140,420),(930,500),(220,820),(860,800))):
            s=cl(math.sin((g-38.7-i*0.12)*5)); 
            if s>0 and g<41: r=int(26*s); dd=ImageDraw.Draw(im); dd.polygon([(sx,sy-r),(sx+r//3,sy-r//3),(sx+r,sy),(sx+r//3,sy+r//3),(sx,sy+r),(sx-r//3,sy+r//3),(sx-r,sy),(sx-r//3,sy-r//3)],fill=GOLD)
        sub(im,['Satu aplikasi untuk mengenal Sambas'],540,910,g,39.3,34,'c')
    character(im,'bust_open',900,1715,300,g,ts+0.6)
    return im
def S5(g):
    ts=BND[5]; im=bg(g); d=ImageDraw.Draw(im)
    lockup(im)
    headline(im,['Menghubungkan masyarakat'],540,150,g,ts+0.3,60,'c')
    sub(im,['dengan informasi dan potensi','Kabupaten Sambas'],540,240,g,ts+0.9,36,'c')
    L=(540,610); C=(540,1090); pills=[(1400,'Informasi',45.8),(1500,'Potensi daerah',46.6),(1600,'Kabupaten Sambas',47.6)]
    def seg(a,b,t0,dur,cnt=3):
        p=eo((g-t0)/dur)
        if p<=0: return
        bx=a[0]+(b[0]-a[0])*p; by=a[1]+(b[1]-a[1])*p
        d.line((a[0],a[1],bx,by),fill=TEAL,width=7)
        if p>0.99:
            for k in range(cnt):
                u=((g*0.5)+k/cnt)%1; x=a[0]+(b[0]-a[0])*u; y=a[1]+(b[1]-a[1])*u; d.ellipse((x-10,y-10,x+10,y+10),fill=GOLD)
    seg((540,845),(540,900),44.4,0.6,1)
    seg((540,1280),(540,1600),45.5,2.2,4)
    ce=eb((g-ts-0.4)/0.7)
    if g>ts+0.4:
        r=int(190*cl(ce,0.01,1.1)); d.ellipse((C[0]-r,C[1]-r,C[0]+r,C[1]+r),fill=(255,255,255),outline=GOLD,width=8)
        if ce>0.8:
            mk=MARK.resize((int(MARK.width*250/MARK.height),250),Image.LANCZOS); pa(im,mk,C[0]-mk.width//2,C[1]-125)
    le=eb((g-44.2)/0.6)
    if g>44.2:
        r=int(150*cl(le,0.01,1.1))
        hd=spr('head_smile',2*r-16); m=Image.new('L',(2*r,2*r),0); ImageDraw.Draw(m).ellipse((0,0,2*r-1,2*r-1),fill=255)
        circ=Image.new('RGB',(2*r,2*r),LTEAL); circ.paste(hd,((2*r-hd.width)//2,2*r-hd.height-4),hd)
        im.paste(circ,(L[0]-r,L[1]-r),m); d.ellipse((L[0]-r,L[1]-r,L[0]+r,L[1]+r),outline=TEAL,width=8)
        if le>0.8: T(im,'Masyarakat',L[0],L[1]+r+14,40,INK,'Bold',anc='c')
    for i,(y,txt,t0) in enumerate(pills):
        if g>=t0:
            l=chip_layer(txt,(TEAL,GOLD,BROWN)[i],36); p=eb((g-t0)/0.45); s=max(p,0.02)
            r=l.resize((max(1,int(l.width*s)),max(1,int(l.height*s))),Image.BILINEAR) if abs(p-1)>0.02 else l
            pa(im,r,540-r.width//2,y-r.height//2,cl(p*1.4))
    return im
def S6(g):
    ts=BND[6]
    segs=[dict(t0=ts,t1=54.1,key='home',v0=(295,330,1.0),v1=(295,260,1.55),hl=[(50.9,54.0,[(10,158,508,272)])]),
          dict(t0=54.1,t1=BND[7],key='hub',v0=(295,640,1.0),v1=(295,640,1.12),
               hl=[(54.9,55.9,[row2(505)]),(56.2,57.8,[row2(82)]),(58.1,59.9,[row1(223)]),(59.9,61.6,[row1(505)])])]
    return pscene(g,'R',['Satu',('aplikasi',TEAL)],['Mengenal daerah, menemukan informasi,','mengikuti kegiatan, menjelajahi potensi'],
        [(49.9,'Satu aplikasi'),(51.6,'Mengenal daerahnya'),(54.3,'Informasi lokal'),(56.1,'Berbagai kegiatan'),(58.2,'Wisata dan usaha')],segs,'bust_point',hsz=92,csz=290)
def S7(g):
    ts=BND[7]
    segs=[dict(t0=ts,t1=BND[8],key='hub',v0=(295,640,1.0),v1=(470,560,2.0),hl=[(64.6,75.0,[(439,470,571,585)])])]
    return pscene(g,'L',['Lebih dari',('sekadar informasi',TEAL)],['Sambasku jadi jembatan bagi','pelaku usaha dan masyarakat'],
        [(64.6,'Ruang promosi pelaku UMKM'),(68.9,'Kenalkan produk lokal'),(71.1,'Peluang ekonomi lebih luas')],segs,'bust_think',hsz=70)
def S8(g):
    ts=BND[8]
    segs=[dict(t0=ts,t1=BND[9],key='enc',v0=(295,420,1.0),v1=(295,700,1.0),hl=[(78.5,81.0,[(505,92,579,158)]),(82.0,85.2,[(15,455,575,720)])])]
    return pscene(g,'R',['Generasi muda',('ikut berkontribusi',TEAL)],['Memperkenalkan identitas dan potensi','daerah lewat teknologi'],
        [(80.4,'Berkontribusi'),(82.4,'Identitas dan potensi daerah'),(84.2,'Lewat teknologi')],segs,'bust_arms',hsz=68)
def S9(g):
    ts=BND[9]
    segs=[dict(t0=ts,t1=BND[10],key='map',v0=(250,900,1.0),v1=(300,600,1.4))]
    return pscene(g,'L',['Kemajuan bukan',('hanya infrastruktur',TEAL)],['Tetapi tentang masyarakat yang mampu','tumbuh bersama teknologi'],
        [(91.9,'Berkembang'),(92.95,'Berinovasi'),(94.3,'Memanfaatkan teknologi')],segs,'bust_think',hsz=70)
def S10(g):
    ts=BND[10]; im=bg(g); lockup(im)
    if g<100.2: headline(im,['Bukan sekadar',('aplikasi',TEAL)],60,170,g,ts+0.3,104)
    else: headline(im,['Sebuah langkah','menuju Sambas yang'],60,150,g,100.3,66)
    for i,(t0,txt,col) in enumerate(((102.8,'lebih terhubung',TEAL),(104.35,'lebih dikenal',BROWN),(105.45,'lebih maju',INK))):
        if g>=t0:
            e=eb((g-t0)/0.5); T(im,txt,60,370+i*125,84,col,'Bold',cl(e*1.5),int((1-cl(e))*40))
    for (key,cx,top,sc,rot,v,dl) in (('home',895,930,0.64,7,(295,330,1.0),0.35),('enc',185,930,0.64,-7,(295,420,1.0),0.2),('hub',540,810,0.82,0,(295,640,1.0),0.05)):
        e=eo((g-ts-dl)/0.9)
        phone_at(im,screen(key,v,(),g),cx,top+int((1-e)*900),sc,rot)
    return im
_MAPBG=[None]
def S11(g):
    ts=BND[11]
    if _MAPBG[0] is None:
        m=src('map').crop((0,120,589,1167)).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(10))
        _MAPBG[0]=Image.blend(m,Image.new('RGB',(W,H),DTEAL),0.74)
    im=_MAPBG[0].copy()
    e1=eb((g-ts-0.25)/0.55); e2=eb((g-ts-0.85)/0.55)
    T(im,'Dari Sambas,',540,700,118,(255,255,255),'Bold',cl(e1*2),int((1-cl(e1))*70),'c')
    T(im,'untuk masyarakat',540,860,92,GOLD,'Bold',cl(e2*2),int((1-cl(e2))*70),'c')
    T(im,'Sambas.',540,980,92,GOLD,'Bold',cl(e2*2),int((1-cl(e2))*70),'c')
    return im
CONF=[(random.Random(i).random(),random.Random(i+99).random(),random.Random(i+7).randint(10,22),random.Random(i+3).choice([GOLD,TEAL,BROWN,RED,(255,255,255)]),random.Random(i+5).uniform(0.12,0.3)) for i in range(60)]
_CTA=[None]
def cta_img():
    if _CTA[0] is None:
        c=Image.open(C.find('cta') or SystemExit('closing/CTA image not found (name it cta*.png)')).convert('RGB')
        bgc=c.resize((W,int(c.height*W/c.width)),Image.LANCZOS)
        y0=(bgc.height-H)//2; bgc=bgc.crop((0,y0,W,y0+H)).filter(ImageFilter.GaussianBlur(24))
        fw=int(c.width*H/c.height); fit=c.resize((fw,H),Image.LANCZOS)
        bgc.paste(fit,((W-fw)//2,0)); _CTA[0]=bgc
    return _CTA[0]
CTA_T=113.3
def S12(g):
    ts=BND[12]; im=bg(g); d=ImageDraw.Draw(im)
    for (rx,ry,sz,col,sp) in CONF:
        if g<110.3: break
        y=((g-110.3)*sp*H*0.9+ry*H*1.3)%(H*1.3)-60; d.rectangle((rx*W,y,rx*W+sz,y+sz),fill=col)
    logo(im,540,110,640,g,ts+0.1)
    for t0,txt,col,y in ((110.75,'Satu Aplikasi,',INK,800),(112.0,'Banyak Manfaat.',(190,140,25),920)):
        e=eo((g-t0)/0.5); T(im,txt,540,y,96,col,'Bold',e,int((1-e)*40),'c')
    e=eo((g-ts)/0.8)
    ch=spr('chibi_cheer',560,True)
    pa(im,ch,int(540-ch.width/2),int(1700-ch.height+(1-e)*300-abs(math.sin(g*3.2))*12),cl(e*2))
    if g>=CTA_T-0.05:
        k=cl((g-CTA_T)/0.6); c=cta_img()
        z=1.0+0.05*cl((g-CTA_T)/(DUR-CTA_T))
        if z>1.001:
            nw,nh=int(W*z),int(H*z); c=c.resize((nw,nh),Image.BILINEAR).crop(((nw-W)//2,(nh-H)//2,(nw-W)//2+W,(nh-H)//2+H))
        off=int((1-eb(k))*500)
        comp=im.copy(); comp.paste(c,(0,off)); im=Image.blend(im,comp,cl(k*2))
    return im
SC=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12]
WD=0.27
def frame(fi):
    g=fi/FPS
    i=max(j for j in range(NS) if g>=BND[j]-1e-6) if g<BND[-1] else NS-1
    BND_cur[0]=BND[i]
    im=SC[i](g)
    if i>0 and g<BND[i]+WD: im=wipe(im,'reveal',(g-BND[i])/WD)
    if i<NS-1 and g>BND[i+1]-WD: im=wipe(im,'cover',1-(BND[i+1]-g)/WD)
    d=ImageDraw.Draw(im); d.rectangle((0,H-8,int(W*g/DUR),H),fill=GOLD)
    return im
BDIR='build2/'
def render_scene(i):
    f0=round(BND[i]*FPS); f1=round(BND[i+1]*FPS)
    tmp=SP+BDIR+f's{i:02d}.tmp.mp4'; fin=SP+BDIR+f's{i:02d}.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),'-g','30',tmp],stdin=subprocess.PIPE)
    for fi in range(f0,f1): p.stdin.write(frame(fi).tobytes())
    p.stdin.close(); rc=p.wait()
    if rc==0: os.replace(tmp,fin)
    return i,rc
if __name__=='__main__':
    os.makedirs(SP+BDIR,exist_ok=True); os.makedirs(SP+'frames2',exist_ok=True)
    if sys.argv[1]=='frames':
        for t in [float(x) for x in sys.argv[2:]]: frame(int(t*FPS)).resize((540,960),Image.LANCZOS).save(SP+f'frames2/f_{t:07.2f}.png')
    elif sys.argv[1]=='all':
        from multiprocessing import Pool
        order=sorted(range(NS),key=lambda i:-(BND[i+1]-BND[i]))
        with Pool(2) as p:
            for r in p.imap_unordered(render_scene,order): print(r,flush=True)
