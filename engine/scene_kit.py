"""Shared scene kit for every episode render_video.py (engine from episode 12 on).

NOT imported: the episode runs it inside its own namespace (boot.kit(globals(), 'scene_kit')), exactly as if these
lines were pasted at the top of render_video.py. That keeps the old copy-paste semantics: helpers read the episode's
knobs (PIP, DUO, READ, CUES, CTA, ...) at call time, and an episode overrides any helper by defining it again after
the kit line. Defaults for every knob are at the bottom; the episode sets its own after loading the kit.
Order in an episode file: kit(globals(),'scene_kit') -> knobs + scenes -> kit(globals(),'scene_main').
"""
import sys, os, math, subprocess, json, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from kit_motion import *
import kit_base as V2
import config as C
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
# colour script (SKILL "Audit motion designer sosmed"): dark moods with the navy dot grid and about the same luminance,
# so white text, chips and the caption pill keep their contrast. navy = default/explaining, teal = solution or hope,
# plum = story or facts, maroon = problem or tension, sun = closing (warm).
_MOOD_STOPS={'navy':[(0,(8,15,44)),(0.5,(15,27,72)),(1,(9,16,46))],
             'teal':[(0,(5,26,38)),(0.5,(9,52,66)),(1,(5,28,40))],
             'plum':[(0,(22,12,46)),(0.5,(48,24,86)),(1,(24,13,50))],
             'maroon':[(0,(38,8,22)),(0.5,(78,18,40)),(1,(40,9,24))]}
MOOD_BG={'navy':NAVY_BG}
MOOD_BG.update({k:_grad(v)+_dots[...,None]*9 for k,v in _MOOD_STOPS.items() if k!='navy'})
# canvas grid, version B (Tuan, 16; knob BG_GRID='lines'): the 3 px dots vanish after the platforms' re-encode
# (~3 Mbps), 2 px lines survive. Minor lines every 54 px, major every 216 px, centred on the focal point (540,845);
# line colour follows the mood; edges a little darker so the eye goes to the middle. Low contrast on purpose: text,
# chips and screenshots stay the loudest thing. Built once per mood on first use. The sunset closing has no grid.
GRID_AMP=13                      # line brightness (levels); higher costs bitrate and competes with content
_GRID={}
def _grid_layer():
    if 'L' not in _GRID:
        l=np.zeros((H,W),np.float32); fx,fy=LY.FOCUS
        for x in range(fx%54,W,54): l[:,x-1:x+1]=0.55
        for y in range(fy%54,H,54): l[y-1:y+1,:]=0.55
        for x in range(fx%216,W,216): l[:,max(0,x-1):x+2]=1.0
        for y in range(fy%216,H,216): l[max(0,y-1):y+2,:]=1.0
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); r=np.sqrt(((xx-fx)/620)**2+((yy-fy)/900)**2)
        _GRID['L']=l; _GRID['V']=np.clip(1-0.32*np.clip(r-0.55,0,1.5),0.55,1)[...,None]
    return _GRID['L'],_GRID['V']
def grid_bg(mode):
    if mode not in _GRID:
        l,v=_grid_layer(); st=_MOOD_STOPS[mode]; mid=np.array(st[1][1],np.float32)
        tint=mid/mid.max()*1.1+0.4                      # navy: about (0.63,0.81,1.5), a cool blue line
        _GRID[mode]=(_grad(st)+l[...,None]*GRID_AMP*tint)*v
    return _GRID[mode]
def bg4(g,mode):
    if mode in _MOOD_STOPS and globals().get('BG_GRID','dots')=='lines': base=grid_bg(mode)
    else: base=MOOD_BG.get(mode,SUN_BG)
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
    if kind=='calendar' and 'day' not in kw:
        # Advance the highlight twice, then hold. day= pins a specific cell.
        kw['day']=8+min(2,int((g-t0)/0.85))
    l=PR.get(kind,w,**kw); s_=cl(p,0.05,1.12)*q
    r=l.resize((max(1,int(l.width*s_)),max(1,int(l.height*s_))),Image.BILINEAR) if abs(s_-1)>0.01 else l
    by=3*math.sin((g-t0)*2.4) if bob else 0.0
    LY.note('prop',kind,(cx-l.width/2,cy-l.height/2,cx+l.width/2,cy+l.height/2),g)
    pa_sh(im,r,int(cx-r.width/2),int(cy-r.height/2+by+(1-q)*120),cl(p*3)*q,dy=10,blur=10,op=0.35)
_CHIBI={}
def chibi(im,c,kind,cx,yb,h,g,t0,t1=None,flip=False,bob=True,sfx='pop',al=1.0):
    """a character's chibi sprite (assets/hd/<c>/chibi_<kind>.png: laptop, cheer, walk, run; Ibnul: assets/hd/chibi_*)
    pops in at t0 with overshoot, idles with a small bob, drops away at t1. Pixel art is not resampled per frame: the
    sprite is scaled once to height h (cached), the pop only fades/raises it. (15: Rino with his laptop)"""
    if g<t0 or (t1 is not None and g>t1+0.3): return
    if sfx: cue(t0,sfx,-4)
    k=(c,kind,h,flip)
    if k not in _CHIBI:
        f=char4.AS+('hd/chibi_%s.png'%kind if c=='ibnul' else 'hd/%s/chibi_%s.png'%(c,kind))
        if not os.path.isfile(f):
            library=os.environ.get('SAMBASKU_LIBRARY') or os.path.join(os.path.dirname(C.ENGINE),'asset_library')
            f=os.path.join(library,'sprites_hd',c,'chibi','chibi_'+kind+'.png')
        sp=Image.open(f).convert('RGBA'); sp=sp.crop(sp.getbbox()); sp=sp.resize((max(1,round(sp.width*h/sp.height)),h),Image.LANCZOS)
        if flip: sp=sp.transpose(Image.FLIP_LEFT_RIGHT)
        _CHIBI[k]=sp
    sp=_CHIBI[k]; p=eb((g-t0)/0.45); q=1.0 if t1 is None or g<t1 else 1-eoe((g-t1)/0.3)
    by=(5*math.sin((g-t0)*2.6+cx*0.01) if bob else 0.0)+(1-cl(p))*90+(1-q)*120
    LY.note('prop','chibi_'+c,(cx-sp.width/2,yb-sp.height,cx+sp.width/2,yb),g)
    pa_sh(im,sp,int(cx-sp.width/2),int(yb-sp.height+by),cl(p*2.5)*q*al,dy=8,blur=10,op=0.3)
def picwin(im,src,g,ks,box,t0,al=1.0,rad=34):
    """a window onto a picture (screenshot, cover, mockup): ks=[(t,(cx,cy,zoom))] source-centre camera keys (vk easing),
    box = canvas rect; pops in at t0. (from 14, shared since 15)"""
    if g<t0: return
    cx,cy,z=vk(g,ks); x0,y0,x1,y1=box; bw,bh=x1-x0,y1-y0
    sw,sh=bw/z,bh/z; L=src.crop((int(cx-sw/2),int(cy-sh/2),int(cx+sw/2),int(cy+sh/2))).resize((bw,bh),Image.BICUBIC).convert('RGBA')
    m=Image.new('L',(bw,bh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,bw-1,bh-1),radius=rad,fill=255); L.putalpha(m)
    p=eb((g-t0)/0.55); s_=max(0.05,0.85+0.15*cl(p))
    if s_<0.999: L=L.resize((int(bw*s_),int(bh*s_)),Image.BILINEAR)
    LY.note('card','pic',box,g)
    pa_sh(im,L,int((x0+x1)/2-L.width/2),int((y0+y1)/2-L.height/2+(1-cl(p))*60),cl(p*2)*al)
def pic_pt(src_pt,ks,box,g):
    """canvas point of a SOURCE pixel shown in picwin(src,ks,box) at time g (for marks/highlights on a picture)"""
    cx,cy,z=vk(g,ks); x0,y0,x1,y1=box
    return (x0+(x1-x0)/2+(src_pt[0]-cx)*z, y0+(y1-y0)/2+(src_pt[1]-cy)*z)
def hlpic(im,rect,ks,box,g,t0,t1=None,col=YEL,src=None,grow=True):
    """gold box on a picwin(src,ks,box) picture around a SOURCE rect (from ui(): OCR, never eyeballed); pops at t0,
    leaves at t1, always cut to the window (never floats over the canvas when the camera moves on). src = the source
    image: frames --marks then reads the text under rect. Silent. (15 hlpic + 20 picbox, shared since 20)"""
    if g<t0 or (t1 is not None and g>t1+0.25): return
    p=eb((g-t0)/0.35); q=1.0 if t1 is None or g<t1 else 1-eoe((g-t1)/0.25); e=(1-cl(p))*30 if grow else 0
    (ax,ay),(bx,by)=pic_pt(rect[:2],ks,box,g),pic_pt(rect[2:],ks,box,g)
    x0,y0,x1,y1=max(ax-8-e,box[0]+4),max(ay-6-e,box[1]+4),min(bx+8+e,box[2]-4),min(by+6+e,box[3]-4)
    if x1<=x0+6 or y1<=y0+6: return                 # the rect is outside the window at this frame
    ImageDraw.Draw(im,'RGBA').rounded_rectangle((x0,y0,x1,y1),radius=12,outline=col+(int(255*cl(p*2)*q),),width=6)
    if src is not None: MARK_LOG.append(('hl-pic',tuple(rect),src if isinstance(src,Image.Image) else V2.src(src)))
_KEC=None
def kec(kid):
    """kecamatan of Kabupaten Sambas from work/geo/kecamatan_sambas.json|geojson (SambasKu data repo, CC BY-SA 4.0):
    dict(name, lat, lng, rings=[[(lng,lat),...],...])"""
    global _KEC
    if _KEC is None:
        js=json.load(open(C.geo_file('kecamatan_sambas.json')))['kecamatan']; gf=C.geo_file('kecamatan_sambas.geojson')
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
def bt(t,tol=0.12):
    """the music beat nearest to t when it is within tol s (work/beats.json, engine/beats.py), else t itself: for a big
    pop or a title that no spoken word ties down"""
    b=min(BEATS,key=lambda v:abs(v-t),default=t); return b if abs(b-t)<=tol else t
def scene_at(g): return max(j for j in range(NS) if g>=BND[j]-1e-6) if g<BND[-1] else NS-1
def _env_of(path,cache,fallback):
    """mouth envelope of one voice (speakers.py splits a two-voice narration); one voice: the whole narration (ENV)
    for the presenter, silence for the lawan"""
    if not os.path.exists(cache) and not os.path.exists(path): return fallback
    if not os.path.exists(cache):
        raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
        a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
        n=len(a)//160; r=np.sqrt((a[:n*160].reshape(n,160)**2).mean(1)); r=np.convolve(r,np.ones(5)/5,'same')
        act=r[r>0.004]; r=np.clip(r/(np.percentile(act,95) if len(act) else 1.0),0,1); np.save(cache,r)
    return np.load(cache)
_EM=_env_of(SP+'voice_main.wav',SP+'env_main.npy',ENV); _EL=_env_of(SP+'voice_lawan.wav',SP+'env_lawan.npy',ENV*0)
def ENV_M(g): return float(_EM[min(max(int(g*100),0),len(_EM)-1)])
def ENV_L(g): return float(_EL[min(max(int(g*100),0),len(_EL)-1)])
# dialog windows: the lawan bicara of that moment slides in from the left, the presenter steps right
DUO_DX=170; LAW_X=300            # presenter eye moves +DUO_DX; the lawan's eye sits at x LAW_X
def duo_mix(g,ramp=0.4):
    m=0.0
    for a,b in DUO:
        if ACTING and a<=0: a=-ramp              # a dialog that opens the video: both are there on frame 0 (the hook)
        if a-0.05<=g<=b+ramp: m=max(m,min(eio3((g-a+0.05)/ramp),1-eio3((g-b)/ramp) if g>b else 1.0))
    return m
def presenter(im,g,cues):
    if g>=CTA_T: return
    fade=1.0 if g<CTA_T-0.35 else max(0.0,(CTA_T-g)/0.35)
    sun=scene_at(g) in SUN; m=pip_mix(g); d=duo_mix(g)
    ex,ey=LY.PRES_EYE; ex=int(ex+DUO_DX*d); gs=int(1180*LY.PRES_K/2.4)
    if d>0.001 and m<0.999:                      # lawan bicara, flipped to face the presenter
        lx=int(-320+(LAW_X+320)*d)
        ll,x_,y_=char4.render_presenter(g,LCUES,ENV_L,lx,ey+16,rise_t=-9,react=LREACT,seed=8,partner=(ENV_M,1,d) if ACTING else None,gaze=LGAZE)
        glow=blob(int(gs*0.8),(120,200,255) if not sun else (255,220,140),0.45)
        pa(im,glow,lx-glow.width//2,int(ey+100*LY.PRES_K/2.4)-glow.height//2,fade*d)
        pa(im,depth_char(fade_bottom(ll,y_),sun),x_,y_,fade*cl(d*1.6))
    layer,x,y=char4.render_presenter(g,cues,ENV_M,ex,ey,rise_t=-9,partner=(ENV_L,-1,d*(1-m)) if ACTING and d*(1-m)>0.001 else None,gaze=GAZE)
    if m<0.999:
        dy=int(eio3(m)*520); a_=fade*(1-m)
        glow=blob(gs,(255,214,120) if sun else (110,150,255),0.60 if sun else 0.55)
        pa(im,glow,ex-glow.width//2,int(ey+100*LY.PRES_K/2.4)-glow.height//2+dy,a_)
        pa(im,depth_char(fade_bottom(layer,y),sun),x,y+dy,a_)
    if m>0.001: pip(im,layer,m,fade*cl(m*2.5),sun,g)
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
    bump=max([math.sin(math.pi*(g-t)/0.6) for t,*_ in char4.REACT if 0<=g-t<0.6]+[0.0])   # the circle bounces on a reaction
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
# ------------------------------------------------------------------ screen helpers (from 07)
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
    if SMOOTH_MOTION:
        # Keep the same fractional origin and scale as rr()/phone_pt(), even at the source's bottom.
        sw=min(SW,int((iw-x0)*k+1e-6)); sh=min(SH,int((ih-y0)*k+1e-6))
        if sw>0 and sh>0:
            box=(x0,y0,min(iw,x0+sw/k),min(ih,y0+sh/k))
            sc.paste(img.resize((sw,sh),Image.BICUBIC,box=box),(0,0))
    else:
        vis=img.crop((int(x0),int(y0),int(x0+w),int(min(ih,y0+h))))
        if vis.height>0: sc.paste(vis.resize((SW,max(1,int(vis.height*k))),Image.BICUBIC),(0,0))
    def rr(r,pul=0): return ((r[0]-x0)*k-pul,(r[1]-y0)*k-pul,(r[2]-x0)*k+pul,(r[3]-y0)*k+pul)
    for (ta,tb,rects) in hls:
        a=min(eoe((g-ta)/0.35),eoe((tb-g)/0.3))
        if a<=0.01: continue
        for r in rects: MARK_LOG.append(('hl',tuple(r),img))
        ov=Image.new('RGBA',(SW,SH),(6,18,40,int(120*a))); d=ImageDraw.Draw(ov); pul=3*math.sin(g*6)
        for r in rects: d.rounded_rectangle(rr(r,pul),radius=16,fill=(0,0,0,0))
        for r in rects: d.rounded_rectangle(rr(r,pul),radius=16,outline=GOLD+(int(255*a),),width=4)
        sc.paste(ov,(0,0),ov)
    for (t0,(sx,sy)) in taps:
        if g>=t0: cue(t0,'tap')
        dt=g-t0
        if -0.55<=dt<0.3: MARK_LOG.append(('tap',(sx,sy),img))     # the touch itself (the ripple after it is clipped to the screen)
        px=(sx-x0)*k; py=(sy-y0)*k
        if 0<=dt<0.48:
            # A small hollow pulse behind the glove keeps the icon readable.
            r=round(15+44*eoe(dt/0.48)); a=round(255*(1-dt/0.48))
            pulse=Image.new('RGBA',(2*r+1,2*r+1))
            ImageDraw.Draw(pulse).ellipse((0,0,2*r,2*r),outline=YEL+(a,),width=4)
            pa(sc,pulse,round(px)-r,round(py)-r)
        if FINGER: finger(sc,px,py,dt)
    sc.info['src_map']=(x0,y0,k,img)   # phone_pt(): source px of img -> canvas, once phone_crop has drawn this screen
    return sc
FINGER=True
_FG={}
FG_TIP=25/108                    # normalised x at the top of the index finger
def _finger_sprite(h=128):
    """Glove cursor. The fingertip, rather than the centre of the sprite, anchors the tap."""
    if h in _FG: return _FG[h]
    # Cubic contours in a 108 x 128 view box. Render once at high resolution per size.
    S=5; w=round(h*108/128)
    im=Image.new('RGBA',(108*S,128*S))
    d=ImageDraw.Draw(im)
    ink=(13,24,52); shade=(183,207,238)
    def path(start,*segments,fill=None,stroke=ink,width=4):
        pts=[start]
        for seg in segments:
            if len(seg)==2:
                pts.append(seg)
                continue
            x,y=pts[-1]; x1,y1,x2,y2,x3,y3=seg
            for i in range(1,13):
                t=i/12; u=1-t
                pts.append((u**3*x+3*u*u*t*x1+3*u*t*t*x2+t**3*x3,
                            u**3*y+3*u*u*t*y1+3*u*t*t*y2+t**3*y3))
        xy=[(round(x*S),round(y*S)) for x,y in pts]
        if fill: d.polygon(xy,fill)
        if stroke: d.line(xy,stroke,width=width*S,joint='curve')
    # Long index on the left, three progressively shorter fingers, thumb across the palm.
    hand=((31,70),(15,18),(11,3,31,-3,36,11),(46,39),
          (49,32,61,31,65,40),(70,34,81,37,84,45),(90,41,98,46,100,55),
          (107,77,96,86,96,99),(50,107),(37,96,18,85,7,73),
          (-1,63,11,53,21,62),(31,70))
    path(*hand,fill=WHITE,stroke=None)
    path((96,49),(103,69,85,88,76,90),(62,96,40,86,29,79),
         (40,91,46,99,50,106),(96,99),(97,83,109,71,96,49),fill=shade,stroke=None)
    path(*hand,width=5)
    for x,y,dx,dy in [(46,39,5,15),(65,40,4,13),(84,45,3,10)]:
        path((x,y),(x+dx,y+dy))
        d.ellipse(((x+dx-2)*S,(y+dy-2)*S,(x+dx+2)*S,(y+dy+2)*S),ink)
    path((31,70),(37,70,46,75,49,82))
    path((49,101),(93,93),(98,92,101,94,102,99),(104,109),
         (105,114,102,116,98,117),(55,125),(51,126,48,124,47,120),
         (45,109),(44,105,45,102,49,101),fill=YEL,width=5)
    d.ellipse((86*S,101*S,95*S,110*S),ink)
    _FG[h]=im.resize((w,h),Image.LANCZOS)
    return _FG[h]

def _tap_hand(im,px,py,dt,h,lead,bottom):
    # Approach from the wrist side, compress at contact and lift away. Keep the
    # fingertip fixed during the press, including on controls at the right edge.
    if not -lead<=dt<0.46: return
    entry=1-eio3((dt+lead)/lead) if dt<0 else 0
    exit_=eio3((dt-0.13)/0.33)
    off=entry+exit_
    if off>=0.999: return
    press=1-eio3(abs(dt)/0.13)
    f=_finger_sprite(h)
    scale=1-0.09*press
    if scale<0.999: f=f.resize((round(f.width*scale),round(h*scale)),Image.LANCZOS)
    # Turn inwards at the sides. Low buttons need a sideways approach
    # so that the wrist stays above the phone fade or caption strip.
    right=cl((0.72*h-(im.width-px))/(0.65*h))
    left=cl((0.24*h-px)/(0.24*h))
    low=cl((1.18*h-(bottom-py))/(0.87*h))
    degrees=78*right-36*left
    if low:
        side=160 if px>=im.width/2 else -116
        degrees+=(side-degrees)*low
    angle=math.radians(degrees)
    c,s=math.cos(angle),math.sin(angle)
    dx=f.width*(0.5-FG_TIP)+off*h*0.34
    dy=f.height*0.5+off*h*0.7
    if degrees: f=f.rotate(-degrees,Image.BICUBIC,expand=True)
    x=px+c*dx-s*dy-f.width/2
    y=py+s*dx+c*dy-f.height/2
    pa(im,f,round(x),round(y),1-off)

def finger(sc,px,py,dt):
    """Tap at screen pixel (px,py), dt seconds from contact."""
    # screen4 runs before the episode chooses a phone size. Fit either viewport.
    bottom=min((LY.PHONE_FADE[0]-LY.PHONE_TOP)/LY.PHONE_S,
               (LY.PHONE_FADE_WIDE[0]-LY.PHONE_TOP)/LY.PHONE_S_WIDE)-BZ
    _tap_hand(sc,px,py,dt,128,0.55,min(bottom,sc.height))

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
_PH=None                         # transform of the last phone drawn (phone_crop), for phone_pt()
def phone_crop(im,scr,cx,top=None,s=None,ry=0.0,rx=0.0,rz=0.0,al=1.0,fade=None):
    """large phone mockup, top edge at `top`, its lower part faded out over canvas rows `fade` (layout.PHONE_*)"""
    top=LY.PHONE_TOP if top is None else top; s=LY.PHONE_S if s is None else s; f0,f1=fade or LY.PHONE_FADE
    if al<=0.01 or top>=f1: return
    L_=phone_layer(scr); w0,h0=L_.size; dst=[]
    g_=max(1.0,s)*1.15; w,h=int(w0*g_),int(h0*g_)
    cy=top+PH*s/2; ox,oy=int(cx-w/2),int(cy-h/2)
    # Carry the fractional placement into the perspective warp, including the marker transform.
    mx,my=(cx-ox,cy-oy) if SMOOTH_MOTION else (w/2,h/2)
    for x,y in ((-w0/2,-h0/2),(w0/2,-h0/2),(w0/2,h0/2),(-w0/2,h0/2)):
        x1=x*math.cos(ry); z1=-x*math.sin(ry)
        y2=y*math.cos(rx)-z1*math.sin(rx); z2=y*math.sin(rx)+z1*math.cos(rx)
        k_=FOV/(FOV+z2); X=x1*k_; Y=y2*k_
        dst.append((mx+(X*math.cos(rz)-Y*math.sin(rz))*s, my+(X*math.sin(rz)+Y*math.cos(rz))*s))
    out=L_.transform((w,h),Image.PERSPECTIVE,coeffs(dst,[(0,0),(w0,0),(w0,h0),(0,h0)]),Image.BICUBIC)
    rows=np.arange(h,dtype=np.float32)+oy; m=np.clip((f1-rows)/max(1.0,f1-f0),0,1)**1.3*al
    a=np.asarray(out).copy(); a[...,3]=(a[...,3]*m[:,None]).astype(np.uint8)
    pa_sh(im,Image.fromarray(a),ox,oy,dy=18,blur=26,op=0.45)
    global _PH
    m=scr.info.get('src_map')
    _PH=dict(coef=coeffs([(0,0),(w0,0),(w0,h0),(0,h0)],dst),ox=ox,oy=oy,m=m,fade=(f0,f1)) if m else None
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
    elif kind in ('note','notes'):    # music note (single / beamed pair): draw it, never type '\u266a' (no glyph)
        hx=[cx-u*0.15] if kind=='note' else [cx-u*0.55,cx+u*0.45]; top=cy-u*0.85
        for x in hx:
            d.ellipse((x-u*0.42,cy+u*0.38,x+u*0.18,cy+u*0.82),fill=col)
            d.rectangle((x+u*0.06,top,x+u*0.06+w_,cy+u*0.62),fill=col)
        if kind=='note':
            x=hx[0]+u*0.06; d.polygon([(x,top),(x+u*0.55,top+u*0.35),(x+u*0.55,top+u*0.62),(x,top+u*0.3)],fill=col)
        else:
            x0,x1=hx[0]+u*0.06,hx[1]+u*0.06+w_; d.polygon([(x0,top),(x1,top-u*0.12),(x1,top+u*0.2),(x0,top+u*0.32)],fill=col)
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
    k=max([min(eio3((g-a_+0.25)/0.25),eio3((b_+0.25-g)/0.25)) for a_,b_ in READ if a_-0.25<=g<=b_+0.25]+[0.0])
    ir,irx,iy=ir*(1-k),irx*(1-k),iy*(1-k)        # holds still while the viewer reads (READ)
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
CROWD_BACK=[('napi',0),('enggar',0),('rino',1)]
def _cast(row):
    """a crowd row as given. Where only some characters are installed (the web skill ZIP ships Gufron and Arman), a missing
    one is played by an installed one, never by the presenter unless he is alone"""
    ok=lambda c: os.path.isfile(char4.AS+('hd/head_smile.png' if c=='ibnul' else 'hd/%s/head_smile.png'%c))
    if all(ok(c) for c,_ in row): return row
    have=[c for c in char4.CHARS if ok(c)]; pool=[c for c in have if c!='gufron'] or have
    return [(c if ok(c) else pool[i%len(pool)],fl) for i,(c,fl) in enumerate(row)]
_heads={}
def _head(c,kind,h,flip,shade):
    k=(c,kind,h,flip,shade)
    if k not in _heads:
        f=char4.AS+('hd/head_%s.png'%kind if c=='ibnul' else 'hd/%s/head_%s.png'%(c,kind))
        s=char4.smooth_hd(Image.open(f).convert('RGBA'),c)
        s=s.resize((max(1,round(s.width*h/s.height)),h),Image.LANCZOS)
        if flip: s=s.transpose(Image.FLIP_LEFT_RIGHT)
        a=np.asarray(s).astype(np.float32)
        if shade<1: a[...,:3]*=shade
        fh=int(h*0.24); a[-fh:,:,3]*=np.linspace(1,0,fh)[:,None]**1.4     # shoulders fade out: no straight cut line
        s=Image.fromarray(a.astype(np.uint8)); _heads[k]=s
    return _heads[k]
# Cuffs match the character sheets. Keep the same shade multiplier as the heads.
_CUFF={'baim':(112,111,58),'ibnul':(72,62,61),'gufron':(31,73,59),'santri':(18,137,149),
       'napi':(242,208,179),'enggar':(54,55,62),'arman':(249,239,205),'rino':(48,42,53)}
_hands={}
def _hand(skin,sleeve,h,step):
    """Left forearm, cuff and articulated palm. Mirror the finished layer for the other hand."""
    k=(skin,sleeve,h,step)
    if k in _hands: return _hands[k]
    # Local coordinates are for a 180px head. The wrist follows a short arc
    # from the shoulder to the centre; only the finger pads meet on contact.
    S=4
    layer=Image.new('RGBA',(144*S,76*S))
    d=ImageDraw.Draw(layer)
    ink=(43,28,35)
    spread=step/10
    wx,wy=72-19-18*spread,49+4*spread
    tilt=math.radians(17-28*spread)
    ca,sa=math.cos(tilt),math.sin(tilt)
    def point(x,y):
        return (round(S*(wx+x*ca-y*sa)),round(S*(wy+x*sa+y*ca)))
    def stroke(a,b,w,col):
        r=w*S/2
        d.line((a,b),col,width=round(w*S))
        for x,y in (a,b): d.ellipse((x-r,y-r,x+r,y+r),col)
    elbow=(24*S,60*S)
    wrist=point(0,-1)
    for w,col in ((24,ink),(20,sleeve)):
        stroke(elbow,wrist,w,col)
    # Overlap the four finger roots with the palm, keeping separate rounded tips.
    fingers=[(-8,-25),(-3,-32),(2,-35),(7,-32)]
    for weight,col in ((9,ink),(5.6,skin)):
        for x,y in fingers: stroke(point(x*0.84,-14),point(x,y),weight,col)
        stroke(point(-0.5,-14),point(0,-5),weight+13,col)
        stroke(point(6,-10),point(11,-20),weight+1,col)
    crease=tuple(int(v*.66) for v in skin)
    for x in (-5.5,-0.5,4.5):
        stroke(point(x,-24),point(x,-18),1.1,crease)
    stroke(point(9,-18),point(5,-13),1.3,crease)
    for w,col in ((8,ink),(4,sleeve)):
        stroke(point(-9,0),point(8,0),w,col)
    hand=layer.resize((round(144*h/225),round(76*h/225)),Image.LANCZOS)
    _hands[k]=(hand,hand.transpose(Image.FLIP_LEFT_RIGHT))
    return _hands[k]

CLAP_HZ=4.5
def claps_at(im,g,x,yb,h,skin,t0,t1,phase=0.0,sleeve=(69,81,106)):
    """Clapping pair, anchored below the chin and clear of the caption strip."""
    if not t0<=g<t1+0.15: return
    u=g-t0; sc=min(1.0,u/0.15)*cl((t1+0.15-g)/0.15)
    if sc<=0.02: return
    # Short contact hold lets the impact read even at 30 fps.
    gap=cl((math.cos(2*math.pi*CLAP_HZ*u+phase)+0.80)/1.8)
    step=round(10*gap)
    bottom=min(yb-0.01*h,LY.CAPTION_BAND[0]-2)
    for hand in _hand(skin,sleeve,h,step):
        if sc<1: hand=hand.resize((max(1,round(hand.width*sc)),max(1,round(hand.height*sc))),Image.LANCZOS)
        pa(im,hand,round(x-hand.width/2),round(bottom-hand.height),sc)
    if step==0 and g<t1:
        d=ImageDraw.Draw(im,'RGBA')
        for angle in (-152,-28):
            a=math.radians(angle)
            d.line([(x+math.cos(a)*h*r,bottom-h*sc*(0.26-math.sin(a)*r)) for r in (0.072,0.12)],
                   fill=(255,255,255,230),width=max(2,round(h*0.017)))
def _stadium(im,g,hops,y,claps,t_in):
    """crowd() with CROWD='stadium': heads half as big again, and each hop runs through the audience as a wave (left to
    right, the next one back). They duck just before the first hop and stretch in the air"""
    rows=[(_cast(CROWD_BACK),[262,472,682],214,y-6,0.74),(_cast(CROWD_FRONT),[158,367,577,786],262,y+148,1.0)]
    for cast,xs,h,bottom,shade in rows:
        for i,((c,fl),x) in enumerate(zip(cast,xs)):
            lift=0.0; sq=0.0; laugh=False; w=(x-64)/816
            for k,t in enumerate(hops):
                dt=0.30*(w if k%2==0 else 1-w)+(0.05 if shade<1 else 0.0); u=g-t-dt
                if k==0 and -0.24<=g-t<dt: sq=min(sq,-0.10*eio3((g-t+0.24)/0.2))          # duck before the shout
                if 0<=u<0.44: lift=max(lift,math.sin(math.pi*u/0.44)*(64 if shade==1 else 52)); sq=max(sq,0.07*math.sin(math.pi*u/0.44))
                elif 0.44<=u<0.62: sq=min(sq,-0.07*math.sin(math.pi*(u-0.44)/0.18))       # landing
                if -0.02<=u<1.05: laugh=True
            pop=1.0 if t_in is None else eb((g-t_in-0.35*w-(0.0 if shade==1 else 0.12))/0.4)
            if pop<=0.05: continue
            sway=math.sin(g*2.1+i*1.7)*5; hh=int(h*min(pop,1.08)*(1+sq))
            hd=_head(c,'laugh' if laugh else 'smile',h,fl,shade)
            if hh!=h: hd=hd.resize((max(1,int(hd.width*min(pop,1.08)*(1-sq*0.6))),max(1,hh)),Image.BILINEAR)
            pa(im,hd,int(x-hd.width/2+sway),int(bottom-hd.height-lift),cl(pop*2))
            if claps:
                sk=char4.base(c+'_point',0)['skin']; sk=tuple(int(v*shade) for v in sk)
                claps_at(im,g,x+sway,bottom-lift,h,sk,*claps,phase=1.3*i+(0.7 if shade<1 else 0.0),sleeve=tuple(round(v*shade) for v in _CUFF[c]))
def crowd(im,g,hops,y=1000,n=None,col=None,claps=None,t_in=None):
    """the audience along the bottom of the content zone (y = old silhouette top, heads end above the caption band);
    they laugh and jump at each hop time; claps=(t0,t1): everyone claps in that window (claps_at); t_in = they pop
    in one after another from there (CROWD='stadium' only)"""
    if CROWD=='stadium': return _stadium(im,g,hops,y,claps,t_in)
    rows=[(_cast(CROWD_BACK),[260,480,700],140,y+112,0.72,0.06),(_cast(CROWD_FRONT),[150,370,590,810],180,y+152,1.0,0.0)]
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
                sleeve=tuple(round(v*shade) for v in _CUFF[c])
                claps_at(im,g,x+sway,bottom-lift,h,sk,*claps,phase=1.3*i+(0.7 if shade<1 else 0.0),sleeve=sleeve)
def icon(d,kind,cx,cy,u,col,bg=(14,26,72)):
    """09 icons (flat, one colour): suitcase, board, cross, camera, ring, house, lock/unlock, shield, eye, person, code; 15: mail, wrench"""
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
    elif kind=='mail':                                    # 15: envelope (email)
        d.rounded_rectangle((cx-u*0.95,cy-u*0.62,cx+u*0.95,cy+u*0.62),radius=int(u*0.14),fill=col)
        d.line((cx-u*0.82,cy-u*0.5,cx,cy+u*0.12,cx+u*0.82,cy-u*0.5),fill=bg,width=max(2,w_//1))
    elif kind=='wrench':                                  # 15: wrench (repair / improve)
        d.line((cx-u*0.62,cy+u*0.62,cx+u*0.28,cy-u*0.28),fill=col,width=int(w_*1.5))
        d.ellipse((cx+u*0.05,cy-u*0.95,cx+u*0.95,cy-u*0.05),fill=col)
        d.polygon([(cx+u*0.42,cy-u*1.0),(cx+u*0.98,cy-u*0.44),(cx+u*0.66,cy-u*0.34),(cx+u*0.52,cy-u*0.48),(cx+u*0.56,cy-u*0.68)],fill=bg)
        d.ellipse((cx-u*0.78,cy+u*0.48,cx-u*0.48,cy+u*0.78),fill=col)
    elif kind in ('male','female'):                       # 16: sex symbols (Poppins has no glyph for them), ring + arrow / cross
        r=u*0.5; ox,oy=(cx-u*0.18,cy+u*0.18) if kind=='male' else (cx,cy-u*0.22)
        d.ellipse((ox-r,oy-r,ox+r,oy+r),outline=col,width=w_)
        if kind=='male':
            a=r*0.71; tx,ty=cx+u*0.82,cy-u*0.82; d.line((ox+a,oy-a,tx,ty),fill=col,width=w_)
            d.line((tx-u*0.42,ty,tx+w_*0.3,ty),fill=col,width=w_); d.line((tx,ty-w_*0.3,tx,ty+u*0.42),fill=col,width=w_)
        else:
            d.line((ox,oy+r,ox,oy+r+u*0.62),fill=col,width=w_); d.line((ox-u*0.3,oy+r+u*0.32,ox+u*0.3,oy+r+u*0.32),fill=col,width=w_)
    elif kind=='pencil':                                  # 16: edit / Editor role
        d.polygon([(cx-u*0.75,cy+u*0.45),(cx+u*0.45,cy-u*0.75),(cx+u*0.75,cy-u*0.45),(cx-u*0.45,cy+u*0.75)],fill=col)
        d.polygon([(cx-u*0.75,cy+u*0.45),(cx-u*0.45,cy+u*0.75),(cx-u*0.9,cy+u*0.9)],fill=col)
    elif kind=='link':                                    # 16: share link (two chain rings)
        for s_ in (-1,1):
            d.rounded_rectangle((cx+s_*u*0.32-u*0.55,cy-u*0.3,cx+s_*u*0.32+u*0.55,cy+u*0.3),radius=int(u*0.3),outline=col,width=w_)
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
# ------------------------------------------------------------------ 16: kinetic hook words, close-up, title swap (audit A2, C L5, E9)
def kwords(im,rows,cx,y,sz,g,keys=(),col=WHITE,kcol=YEL,lh=1.18,pop=0.12):
    """kinetic hook text (audit A2): rows=[[('CUMA',t),('DI',t),...],...], each word pops in at its own time (from wt(),
    so it is in sync with the voice), centred per row; words in `keys` are yellow and 10 percent bigger"""
    d=ImageDraw.Draw(im)
    for r,row in enumerate(rows):
        fs=[font(int(sz*1.1) if w in keys else sz,'Bold') for w,_ in row]; sp=sz*0.28
        tw=sum(f.getlength(w) for f,(w,_) in zip(fs,row))+sp*(len(row)-1); x=cx-tw/2; yy=y+r*sz*lh
        if any(g>=t for _,t in row): LY.note('text',' '.join(w for w,_ in row),(cx-tw/2,yy-sz*0.6,cx+tw/2,yy+sz*0.6),g)
        for f,(w,t) in zip(fs,row):
            ww=f.getlength(w); u=eb((g-t)/(pop*3))
            if g>=t:
                s=0.55+0.45*cl(u,0,1.15); ff=font(max(8,int(f.size*s)),'Bold')
                d.text((x+ww/2,yy+(1-cl(u))*18),w,font=ff,fill=kcol if w in keys else col,anchor='mm')
            x+=ww+sp
def _mood_head(c,kind,u,h,flip):
    """the smile head acting out a mood (it was already there when the close-up cuts in); shoulders fade like _head()"""
    L=char4.moods.head_image(c,kind,min(0.12+u,char4.moods.MOODS[kind]/2),h,flip)
    a=np.asarray(L).astype(np.float32); fh=int(h*0.24); a[-fh:,:,3]*=np.linspace(1,0,fh)[:,None]**1.4
    return Image.fromarray(a.astype(np.uint8))
def closeup(im,c,kind,g,t0,t1,cx=472,cy=800,h=620,flip=False,glow=YEL):
    """L5 close-up: a character's head big in the content zone (punch-in from 85 percent with overshoot, slow sway),
    a soft glow disc behind it, out at t1 (0.25 s); c/kind as _head() (heads: calm, smile, laugh, shock) or a mood
    (moods.py: worried, proud, sheepish, cheeky, relieved), which eases in and holds"""
    if not (t0<=g<=t1+0.25): return
    p=eb((g-t0)/0.4); q=1-eio3((g-t1)/0.25) if g>t1 else 1.0
    s=0.85+0.15*cl(p,0,1.06); hh=max(8,int(h*s)); L=_mood_head(c,kind,g-t0,hh,flip) if kind in char4.moods.MOODS else _head(c,kind,hh,flip,1.0)
    gl=Image.new('RGBA',(W,H),(0,0,0,0)); dg=ImageDraw.Draw(gl); r=int(h*0.55*s)
    dg.ellipse((cx-r,cy-r,cx+r,cy+r),fill=glow+(int(70*cl(p*2)*q),)); gl=gl.filter(ImageFilter.GaussianBlur(40))
    im.paste(gl,(0,0),gl)
    sw=math.sin((g-t0)*2.2)*1.5; L=L.rotate(sw,resample=Image.BICUBIC,expand=True)
    LY.note('card','closeup',(cx-L.width//2,cy-L.height//2,cx+L.width//2,cy+L.height//2),g)
    pa(im,L,int(cx-L.width/2),int(cy-L.height/2),cl(p*3)*q)
def hswap(im,items,cx,y,g,col=WHITE,dur=0.25):
    """title that SWAPS instead of blinking (audit E9): items=[(t,txt,sz),...] sorted by t; the old title slides up and
    fades while the new one rises from below over `dur`; the first one enters like htxt()"""
    cur=[it for it in items if g>=it[0]]
    if not cur: return
    t,txt,sz=cur[-1]
    if len(cur)==1: htxt(im,txt,cx,y,sz,g,t,col); return
    u=eio3((g-t)/dur); pt,ptxt,psz=cur[-2]
    if u<1:
        L=tl(ptxt,psz,col,'Bold'); pa(im,L,int(cx-L.width/2),int(y-8-u*psz*0.9),1-u)
    L=tl(txt,sz,col,'Bold'); f=font(sz,'Bold'); bb=f.getbbox(txt); w=f.getlength(txt)
    LY.note('text',txt,(cx-w/2,y+bb[1],cx+w/2,y+bb[3]),g)
    pa(im,L,int(cx-L.width/2),int(y-8+(1-u)*sz*0.9),cl(u*1.6))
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
    if src=='phone':                  # the rect as it sits on the phone drawn this frame (needs mphone/wide first)
        src=phone_pt((rect[0]+rect[2])/2,(rect[1]+rect[3])/2)
        if src:
            MARK_LOG.append(('loupe',tuple(rect),_PH['m'][3]))
            # QA (since 20): the loupe HALF hides its own target on the phone = MARK! (fully on top of it = an
            # in-place magnifier, fine; clear of it = a callout with a leader line, fine)
            cs=[phone_pt(x_,y_) for x_ in (rect[0],rect[2]) for y_ in (rect[1],rect[3])]
            if all(cs):
                tx0,ty0=min(c[0] for c in cs),min(c[1] for c in cs); tx1,ty1=max(c[0] for c in cs),max(c[1] for c in cs)
                lx0,ly0,lx1,ly1=cx-w/2,cy-h/2,cx+w/2,cy+h/2
                ov=max(0,min(tx1,lx1)-max(tx0,lx0))*max(0,min(ty1,ly1)-max(ty0,ly0))/max(1,(tx1-tx0)*(ty1-ty0))
                if 0.15<ov<0.9: MARK_LOG.append(('loupe-covers',tuple(rect),_PH['m'][3]))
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
# line clock (since 34): scene times tied to the dialogue lines of speakers.json instead of typed seconds, so the same script
# runs on an estimated preview clock and, unchanged, on the real take (new speakers.json + targets.json = everything moves)
_LC=[]
def line(i):
    """entry i of speakers.json: dict(text, role, char, t0, t1)"""
    if not _LC: _LC.extend(json.load(open(SP+'speakers.json',encoding='utf-8')))
    return _LC[i]
def lt(i,f=0.0,d=0.0):
    """time at fraction f of line i (0 = its start, 1 = its end) plus d seconds"""
    l=line(i); return l['t0']+f*(l['t1']-l['t0'])+d
def lw(i,word,d=0.0):
    """time line i says `word`, plus d seconds: wt() inside that line when asr.json exists, else estimated from its place"""
    n=lambda w:''.join(ch for ch in w.lower() if ch.isalnum()); ws=[n(w) for w in line(i)['text'].split()]
    if n(word) not in ws: raise SystemExit('lw: %r is not in line %d: %s'%(word,i,line(i)['text']))
    try:
        t=wt(word,lt(i,0,-0.15))
        if t<=lt(i,1,0.1): return t+d
    except KeyError: pass
    return lt(i,ws.index(n(word))/len(ws),d)
def betul(im,g,t_ask,t_ans,y_ans=None):
    """BETUL APA BETUL? (chip + question bubble) -> the crowd answers BETULLL! at t_ans (crowd_betul in SFX)"""
    big=CROWD=='stadium'; y_ans=y_ans or (575 if big else 790)       # the bigger audience starts higher
    if g>=t_ask: ychip(im,'BETUL APA BETUL?',540,CY,g,t_ask,62,WHITE,INK)
    if t_ask+0.25<=g<t_ans: qbubble(im,930,600,g,t_ask+0.25,46)
    crowd(im,g,[t_ans,t_ans+0.55 if big else t_ans+0.45],1000,t_in=t_ask-0.25)
    if g>=t_ans:
        bigchip(im,'BETULLL!',y_ans,g,t_ans,100 if big else 96); confetti(im,g,t_ans,1.4)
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
    if lp.get('draw'): lp['draw'](im,g,t0+0.1)     # any hook element: draw(im, g, t_in), e.g. the frame-0 card (13)
def vnav(g,t,A,B,kind='push',dur=0.3,sheet_y=None):
    """in-app navigation between two screen images (callables A before t, B after): push = B slides in from the
    right over A moving 30 percent left (new page); sheet = B uncovers upward from the bottom (bottom sheet opens);
    unsheet = the reverse; fade = quick cross-fade. sheet_y: source row of the sheet edge, if the underlying
    page is still visible above it. Omit for a view cropped to the panel."""
    if g<t: return A()
    if dur<=0: return B()
    if SMOOTH_MOTION or sheet_y is not None:
        if g==t: return A()
        if g>=t+dur: return B()
    u=eio3((g-t)/dur)
    if u>=1: return B()
    a=A(); b=B()
    if kind in ('sheet','unsheet') and (SMOOTH_MOTION or sheet_y is not None):
        # Most of the phone is below the fade. Spend more frames near the visible end.
        p=(g-t)/dur
        base,panel,v=(a,b,eo(p)) if kind=='sheet' else (b,a,eo(1-p))
        edge=0
        if sheet_y is not None:
            if 'src_map' not in panel.info: raise ValueError('sheet_y needs a screen4 source map')
            _,y0,k,_=panel.info['src_map']
            edge=round(max(0,(sheet_y-y0)*k))
            if edge>=SH: raise ValueError('sheet_y is below the screen')
        # Slide the panel as one piece. Only the uncovered page fades into its dimmed state.
        o=base.copy()
        if edge:
            box=(0,0,SW,edge)
            o.paste(Image.blend(base.crop(box),panel.crop(box),v),(0,0))
        top=edge+round((SH-edge)*(1-v))
        o.paste(panel.crop((0,edge,SW,edge+SH-top)),(0,top))
        o.info.pop('src_map',None)  # two pages in motion have no single coordinate system
    elif kind=='push':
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

# ------------------------------------------------------------------ drawn-UI helpers (born in 16, reused in 17 and 18)
def finger_at(im,px,py,g,t,lead=0.5):
    """the shared pointing hand (_finger_sprite, index finger at the left edge) tapping a CANVAS point at t, plus its
    tap cue; for drawn UI (on a recording or screenshot the phone draws its own finger from `taps`)"""
    dt=g-t
    if 0<=dt<0.1: cue(t,'tap')
    _tap_hand(im,px,py,dt,150,lead,min(im.height,LY.CAPTION_BAND[0]))
def panel(im,cx,y0,w,h,g,t0,al=1.0,rad=30,fill=None,line=None):
    """glass panel that pops up from below at t0; returns (layer, x, y, alpha) for drawing inside, then
    pa_sh(im,layer,x,y,alpha); None before t0. fill / line: glass() colours (None = its defaults); a slightly
    lighter fill reads as content on the grid (comp_audit, note 16)"""
    if g<t0: return None
    kw={k:v for k,v in (('fill',fill),('line',line)) if v is not None}
    p=eb((g-t0)/0.45); L=glass(w,h,rad,**kw).copy(); return L,int(cx-w/2),int(y0+(1-cl(p))*80),cl(p*2.5)*al
def ctag(im,txt,cx,cy,g,t0,fill=YEL,tc=INK,sz=30):
    """tagpill() centred on (cx, cy)"""
    w=font(sz,'Bold').getlength(txt)+40; tagpill(im,txt,cx-w/2,cy-sz*0.85,g,t0,fill,tc,sz)
def flame(im,cx,cy,s,g,al=1.0,lit=True):
    """a small streak flame (drawn): orange outer, yellow inner, flickering; lit=False = grey ember (from 17, shared since 20)"""
    if al<=0.01: return
    d=ImageDraw.Draw(im,'RGBA'); f=1+0.06*math.sin(g*19+cx)
    def drop(sc,col):
        h=s*sc*f; w=s*sc*0.62
        d.polygon([(cx,cy-h*0.62),(cx+w*0.5,cy+h*0.05),(cx+w*0.42,cy+h*0.28),(cx,cy+h*0.4),(cx-w*0.42,cy+h*0.28),(cx-w*0.5,cy+h*0.05)],fill=col+(int(255*al),))
    if lit: drop(1.0,(240,120,40)); drop(0.62,(255,214,80))
    else: drop(0.7,(96,100,112))
def share_card(im,cx,cy,name,kind,g,t0,al=1.0):
    """a generic share target (no logos): wide glass row with a one-colour icon() glyph and the target's name
    (from 17, shared since 20)"""
    pp=panel(im,cx,cy-50,560,100,g,t0,al,24)
    if not pp: return
    L,x,y,a=pp; d=ImageDraw.Draw(L)
    d.rounded_rectangle((22,18,86,82),radius=16,fill=YEL); icon(d,kind,54,50,18,INK,YEL)
    d.text((110,50),name,font=_fit(name,40,420),fill=WHITE,anchor='lm'); LY.note('card','bagikan',(x,y,x+560,y+100),g); pa_sh(im,L,x,y,a)

# ------------------------------------------------------------------ episode knobs: defaults (the episode overrides them)
CTA_T=DUR+1                      # iris reveal time of the closing card (CTA scene); past the end = no CTA card
SUN=set()                        # sunset scenes; everything else is navy
PIP=set()                        # recording / screenshot scenes: big phone, the presenter becomes the circle
HOLD=[]                          # still beats (qa.py skips them)
MUSIC_DIP=[]                     # music ducks
CALM=[]                          # serious windows: no bokeh, no jokes
DUO=[]                           # windows with the lawan bicara on screen
GAZE=[]; LGAZE=[]                # (start, end, screen x, screen y), direction from -1 to 1
POPOUT=[]                        # the presenter steps out of the PIP circle
CUES=[]; LCUES=[]; REACT=[]; LREACT=[]; PUNCH=[]
VIDS={}                          # recording key -> file in input/ (vidmap.py extracts it to work/<key>/)
READ=[]                          # the phone holds still while the viewer reads
CTA={}; SFX=[]; TRANS={}; SC4=[]
MORPH={}                         # {cut: (object A, object B)} for TRANS kind 'morph': canvas rects (x0,y0,x1,y1)
COVER=dict(title=['SambasKu'],chip='',bg='navy',screen=None,pose=None)
BG_GRID='dots'                   # background texture of the dark moods: 'dots' (03 to 15) or 'lines' (canvas grid, 16 on)
DRIFT=0.015                      # Ken Burns per scene (anti-diam)
SMOOTH_MOTION=False              # legacy episodes keep their original framing and transitions
ACTING=False                     # True: a dialog at t 0 has both characters on frame 0, and the silent one listens (char4.listen)
CROWD='rows'                     # 'rows' (03 to 26) or 'stadium': bigger audience, hops run through it as a wave
MBLUR=3; SHUTTER=0.5             # motion blur on transitions (Tuan, after 11): 3 samples over half a frame
# per-episode look: grain = luma noise sigma (0..255; 2 = fine film grain, 0 = off), sat = saturation x, warm = shift
# toward orange (+) or blue (-) in levels. Applied to the finished frame, captions (capt.py) stay clean on top.
GRADE=dict(grain=2.0,sat=1.04,warm=0.0)
CHUNK=2.0                        # seconds per render task: short chunks keep every core busy until the end

# ------------------------------------------------------------------ indicators on exact coordinates (locate.py)
# Every indicator points at SOURCE px of the screenshot / recording frame on the phone. Never type numbers read off a
# picture: text targets come from OCR here, non-text targets from `locate.py grid` + `locate.py check`.
import locate as LOC
MARK_LOG=[]                      # (kind, source rect or point, source image) of the indicators drawn this frame (QA)
_UI={}
def ui(spec,text,mode='box',pad=6,nth=None):
    """(x0,y0,x1,y1) source px of the element showing `text` on spec ('vid@48.6' = vframe(48.6), an input role or a
    file). mode: box = field/button/chip around the text, below = the field under this label, row = full width,
    text = the text itself. Stops the render when the text is not on that screen."""
    k=(spec,text,mode,pad,nth)
    if k not in _UI: _UI[k]=LOC.find(spec,text,mode,pad,nth)
    return _UI[k]
def tap_at(spec,text,mode='box',nth=None):
    """(x,y) source px: the centre of ui(spec,text,mode) = where the finger taps"""
    return LOC.centre(ui(spec,text,mode,6,nth))
def span(*rects,pad=0):
    """one source rect around several (e.g. a list card = its title + its status line from ui()); pad grows it"""
    return (min(r[0] for r in rects)-pad,min(r[1] for r in rects)-pad,max(r[2] for r in rects)+pad,max(r[3] for r in rects)+pad)
def phone_pt(sx,sy):
    """canvas (x,y) of source px (sx,sy) on the phone drawn LAST this frame (mphone / wide / phone_crop), with its
    real scale, sway and perspective; None when that screen has no source map (a vnav transition, a plain image)"""
    if _PH is None: return None
    x0,y0,k,_=_PH['m']; px=(sx-x0)*k+80+BZ; py=(sy-y0)*k+80+BZ
    a,b,c,d,e,f,g_,h=_PH['coef']; den=g_*px+h*py+1
    return (_PH['ox']+(a*px+b*py+c)/den,_PH['oy']+(d*px+e*py+f)/den)
def view_on(spec,at,zoom=1.0,frac=0.45,wide=False):
    """phone view (cx, top, zoom) that puts `at` (source point or rect on spec) at `frac` of the VISIBLE part of the
    screen (the phone fades out low on the canvas: a target down there is invisible). wide=True in PIP scenes."""
    _,img=LOC.resolve(spec); iw,ih=img.size; k=SW/(iw/zoom)
    s=LY.PHONE_S_WIDE if wide else LY.PHONE_S; f0=(LY.PHONE_FADE_WIDE if wide else LY.PHONE_FADE)[0]
    vis=min(SH,(f0-LY.PHONE_TOP)/s-BZ)/k                       # source rows that show before the fade
    cy=(at[1]+at[3])/2 if len(at)==4 else at[1]; cx=(at[0]+at[2])/2 if len(at)==4 else at[0]
    w=iw/zoom; return (min(max(cx,w/2),iw-w/2) if zoom>1 else iw/2,max(0.0,cy-frac*vis),zoom)
def mark(im,g,t0,t1,at,kind='ring',side='right',col=YEL,label=None):
    """canvas indicator glued to the phone: at = source point (x,y) or rect (x0,y0,x1,y1) of the screen on the phone,
    e.g. at=tap_at('vid@48.6','Kirim usulan'). Call it AFTER the phone is drawn. kind: ring (pulsing circle), box
    (outline that follows the perspective), arrow (from `side`: left/right/up/down, tip on the target edge).
    Pops in at t0, out at t1; silent (SKILL 'Hierarki suara').
    label = a name for the safe-zone audit only, NOT drawn (21: 'BARU' never showed); draw a visible tag with ctag()."""
    if not (t0<=g<=t1+0.25) or _PH is None: return
    p=eb((g-t0)/0.4); q=1-eoe((g-t1)/0.25) if g>t1 else 1.0; a=cl(p*2)*q
    if a<=0.01: return
    MARK_LOG.append(('mark-'+kind,tuple(at),_PH['m'][3]))
    rect=at if len(at)==4 else (at[0],at[1],at[0],at[1])
    cs=[phone_pt(x,y) for x,y in ((rect[0],rect[1]),(rect[2],rect[1]),(rect[2],rect[3]),(rect[0],rect[3]))]
    cx=sum(c[0] for c in cs)/4; cy=sum(c[1] for c in cs)/4
    hw=max(abs(cs[1][0]-cs[0][0]),abs(cs[2][0]-cs[3][0]))/2; hh=max(abs(cs[3][1]-cs[0][1]),abs(cs[2][1]-cs[1][1]))/2
    if len(at)==2: hw=hh=24              # a point (a tap): keep the tip clear of the word it points at
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov); A=int(255*a); pul=math.sin((g-t0)*6)
    if kind=='box':
        e=6+2*pul; ex=[(c[0]+(e if c[0]>cx else -e),c[1]+(e if c[1]>cy else -e)) for c in cs]
        d.line(ex+[ex[0]],fill=col+(A,),width=6,joint='curve')
    elif kind=='ring':
        r=max(34,hw+14,hh+14)*(0.75+0.25*cl(p,0,1.1))+3*pul
        d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=col+(A,),width=7)
    else:
        ux,uy={'right':(1,0),'left':(-1,0),'up':(0,-1),'down':(0,1)}[side]
        gap=(hw if ux else hh)+10+6*(1+pul); tx,ty=cx+ux*gap,cy+uy*gap; L_=110; hd=34
        bx,by=tx+ux*L_,ty+uy*L_; nx,ny=-uy,ux
        d.line((bx,by,tx+ux*hd*0.8,ty+uy*hd*0.8),fill=col+(A,),width=14)
        d.polygon([(tx,ty),(tx+ux*hd+nx*hd*0.7,ty+uy*hd+ny*hd*0.7),(tx+ux*hd-nx*hd*0.7,ty+uy*hd-ny*hd*0.7)],fill=col+(A,))
    if label: LY.note('label',label,(cx-hw,cy-hh,cx+hw,cy+hh),g)
    im.paste(ov,(0,0),ov)
