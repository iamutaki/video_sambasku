"""Episode 16_bejelujor: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/16_bejelujor/:
  python work/scripts/render_video.py frames 3.5 12.0 --guides --marks     stills + safe-zone audit + indicator check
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
# Narration = ONE ElevenLabs take with five voices (input/asli/...mp3, 76.6 s) -> input/ElevenLabs_16_jeda.wav
# (+0.7 s room after INAMA, +0.5 s after KEPROK for the crowd; BETUL already had 1.75 s). speakers.py split it:
# Enggar lines 1, 13, 27; Baim 9; Rino 18; Napi 24. Recording: input/bejelujor.mp4 (384x848, 109 s) -> work/vid/.
BG_GRID='lines'                  # canvas grid on the dark moods (Tuan, 16)
MOOD={0:'maroon',1:'plum',2:'navy',3:'navy',4:'teal',5:'navy',6:'teal',7:'plum',8:'teal',9:'navy',10:'maroon',
      11:'navy',12:'plum',13:'teal'}
# layout codes per scene (audit C): 0 L1 poster, 1 L3, 2 L6, 3 L4, 4 L1, 5 L6, 6 L2, 7 L1, 8 L4, 9 L3, 10 L5, 11 L6,
# 12 L2, 13 L5, 14 L1 (CTA)
# comp_audit (stills, --sparse 1,9): fill stays under 20 % in the recording scenes 2, 3, 5, 11 because the app is in
# dark theme (its UI differs little from the navy grid, DIFF 60), and in 4, 8, 12 at the measured 60 % frame the drawn
# cards are entering; every one of them has a hero (loupe, relation list, tree, file) and passes the eye check on the
# contact sheet. Presenter weight and background families PASS.
CTA_T=72.05                      # iris into the closing card: the pause before "Ayo, catat silsilahmu!"
SUN={14}
PIP={2,3,5,6,8,12}
BETUL_T=51.05                    # the crowd answers in the 1.75 s after "BETUL?"
HOLD=[]
MUSIC_DIP=[(54.95,56.9),(50.9,52.6),(70.5,72.4)]   # INAMA + ooh, BETULLL, KEPROK
SFX_MAX_PM=38
CAP_KEEP=[1.0]                   # the hook line of Enggar keeps its caption (no bubble on the poster frame, audit A2)
DUO=[(-0.5,3.75),(25.9,28.05),(38.2,40.75),(52.5,54.15),(68.1,69.15)]   # Rino/Napi leave for their close-up
READ=[(33.2,35.6),(57.6,59.2)]
CROWD_FRONT=[('baim',0),('rino',1),('santri',0),('napi',1)]
CROWD_BACK=[('arman',0),('enggar',1),('ibnul',1)]
CUES=mk_cues([(0.0,'gufron_arms',1),(3.9,'gufron_point',0),(7.5,'gufron_open',0),(10.9,'gufron_point',0),(14.9,'gufron_point',0),
    (18.9,'gufron_open',0),(23.4,'gufron_point',0),(25.8,'gufron_arms',1),(28.2,'gufron_point',0),(30.9,'gufron_think',0),
    (32.0,'gufron_point',0),(35.7,'gufron_open',0),(38.1,'gufron_arms',1),(40.9,'gufron_point',0),(44.7,'gufron_open',0),
    (47.3,'gufron_point',0),(49.8,'gufron_open',0),(52.4,'gufron_arms',1),(55.3,'gufron_point',0),(59.2,'gufron_open',0),
    (61.9,'gufron_point',0),(65.9,'gufron_open',0),(68.0,'gufron_arms',1),(70.5,'gufron_open',0)])
LCUES=mk_cues([(0.0,'enggar_think',1),(25.8,'baim_point',1),(38.1,'enggar_open',1),(52.4,'rino_think',1),(68.0,'napi_point',1)])
REACT=[(4.1,'laugh'),(9.8,'sparkle'),(28.4,'laugh'),(41.0,'sparkle'),(48.9,'jump'),(55.4,'shock'),(63.0,'sparkle'),
       (69.4,'laugh'),(72.5,'jump')]
LREACT=[(0.3,'shock'),(26.6,'shock'),(38.5,'sparkle'),(53.9,'confused'),(68.9,'laugh')]
PUNCH=[(2.9,0.04),(9.72,0.035),(28.3,0.04),(41.0,0.035),(55.35,0.045),(61.4,0.03),(69.3,0.04)]   # >= 6 s apart
VIDS={'vid':'bejelujor.mp4'}

# ------------------------------------------------------------------ 16: pieces (genealogy cards drawn sharp, the app's own look)
BLUE=(70,120,235); PINK=(226,64,140); CARD=(66,70,88); STRIP=(30,32,40); EDGE=(150,162,200)   # lighter than the app's card so it reads on the grid
def pcard(im,cx,cy,name,sex,s=1.0,al=1.0,sel=False,shades=False):
    """a person card like the Bejelujor canvas: dark card, sex symbol on top, name strip, coloured bottom bar;
    sel = dashed blue outline (selected); shades = sunglasses on the symbol (the kakek buyut joke)"""
    if al<=0.01: return
    w,h=int(150*s),int(186*s); S_=2; L=Image.new('RGBA',(w*S_+8,h*S_+8),(0,0,0,0)); d=ImageDraw.Draw(L); o=4
    col=BLUE if sex=='m' else PINK
    d.rounded_rectangle((o,o,o+w*S_,o+h*S_),radius=14*S_,fill=CARD+(255,),outline=EDGE+(255,),width=2*S_)
    d.rectangle((o,o+int(h*S_*0.66),o+w*S_,o+h*S_-6*S_),fill=STRIP+(255,))
    d.rounded_rectangle((o,o+h*S_-8*S_,o+w*S_,o+h*S_),radius=4*S_,fill=col+(255,))
    icon(d,'male' if sex=='m' else 'female',o+w*S_//2,o+int(h*S_*0.33),int(46*s*S_),col,CARD)
    if shades:
        cy_=o+int(h*S_*0.36); d.rounded_rectangle((o+w*S_//2-60*s*S_,cy_-14*s*S_,o+w*S_//2-6*s*S_,cy_+14*s*S_),radius=int(8*s*S_),fill=(10,10,12,255))
        d.rounded_rectangle((o+w*S_//2+6*s*S_,cy_-14*s*S_,o+w*S_//2+60*s*S_,cy_+14*s*S_),radius=int(8*s*S_),fill=(10,10,12,255))
        d.line((o+w*S_//2-6*s*S_,cy_-6*s*S_,o+w*S_//2+6*s*S_,cy_-6*s*S_),fill=(10,10,12,255),width=int(5*s*S_))
    d.text((o+w*S_//2,o+int(h*S_*0.81)),name,font=font(max(8,int(28*s*S_)),'Bold'),fill=WHITE,anchor='mm')
    if sel:
        for k in range(0,2*(w+h)*S_,22*S_):           # dashed outline
            for j in range(2):
                p_=(k+j*11*S_)%(2*(w+h)*S_)
                if j==1: continue
                def pt(q):
                    q=q%(2*(w+h)*S_)
                    if q<w*S_: return (o+q,o)
                    q-=w*S_
                    if q<h*S_: return (o+w*S_,o+q)
                    q-=h*S_
                    if q<w*S_: return (o+w*S_-q,o+h*S_)
                    return (o,o+h*S_-(q-w*S_))
                d.line([pt(p_),pt(p_+11*S_)],fill=BLUE+(255,),width=4*S_)
    L=L.resize((L.width//S_,L.height//S_),Image.LANCZOS)
    pa(im,L,int(cx-L.width/2),int(cy-L.height/2),al)
TREE=[('cono','m',0,-1),('bono','m',-0.62,0),('bini','f',0.62,0),('beno','m',-1.24,1),('bone','m',0,1),('cinta','f',1.24,1)]
def mini_tree(im,cx,cy,s,g,ts,al=1.0,wob=0.0):
    """the six-person tree of the recording (cono; bono + bini; beno, bone, cinta), drawn sharp; ts = pop time per
    card (list) or one time for all; wob = sway in degrees"""
    ts=ts if isinstance(ts,(list,tuple)) else [ts]*6
    dx,dy=210*s,250*s; P=[(cx+a*dx+wob*math.sin(g*2+i)*2,cy+b*dy+wob*math.cos(g*1.7+i)*2) for i,(_,_,a,b) in enumerate(TREE)]
    d=ImageDraw.Draw(im,'RGBA'); lc=(150,160,190,int(220*al)); lw=max(2,int(5*s))
    def on(i): return g>=ts[i]
    if on(0) and on(1): d.line((P[0][0],P[0][1]+93*s,P[0][0],P[1][1]-120*s),fill=lc,width=lw); d.line((P[0][0],P[1][1]-120*s,P[1][0],P[1][1]-120*s),fill=lc,width=lw); d.line((P[1][0],P[1][1]-120*s,P[1][0],P[1][1]-93*s),fill=lc,width=lw)
    if on(1) and on(2): d.line((P[1][0]+75*s,P[1][1],P[2][0]-75*s,P[2][1]),fill=lc,width=lw)
    for i in (3,4,5):
        if on(1) and on(i):
            m=(P[1][0]+P[2][0])/2; yb=P[3][1]-125*s
            d.line((m,P[1][1],m,yb),fill=lc,width=lw); d.line((m,yb,P[i][0],yb),fill=lc,width=lw); d.line((P[i][0],yb,P[i][0],P[i][1]-93*s),fill=lc,width=lw)
    for i,(nm,sx,a,b) in enumerate(TREE):
        if on(i):
            p=eb((g-ts[i])/0.4); pcard(im,P[i][0],P[i][1]+(1-cl(p))*30*s,nm,sx,s*(0.7+0.3*cl(p,0,1.1)),al*cl(p*2.5))
def cloud_shape(im,cx,cy,w,h,al=1.0,col=(255,255,255),trail=True):
    """a thought cloud (white, dark outline); trail = three small bubbles toward the lower right (the head thinking it)"""
    if al<=0.01: return
    S_=2; L=Image.new('RGBA',(int(w*1.25)*S_,int(h*1.5)*S_),(0,0,0,0)); d=ImageDraw.Draw(L); ox,oy=int(w*0.12)*S_,int(h*0.12)*S_
    bumps=[(0.2,0.35,0.26),(0.42,0.2,0.3),(0.66,0.24,0.28),(0.84,0.42,0.22),(0.7,0.68,0.26),(0.42,0.74,0.28),(0.18,0.62,0.22),(0.5,0.47,0.4)]
    for pass_ in (0,1):
        for bx,by,r in bumps:
            R=r*w*S_*(1.0 if pass_ else 1.04); x=ox+bx*w*S_; y=oy+by*h*S_
            d.ellipse((x-R,y-R*0.85,x+R,y+R*0.85),fill=((24,19,18,255) if pass_==0 else col+(255,)))
    if trail:
        for k,(bx,by,r) in enumerate(((0.9,1.0,0.07),(1.0,1.14,0.05),(1.07,1.26,0.035))):
            R=r*w*S_; x=ox+bx*w*S_; y=oy+by*h*S_; d.ellipse((x-R-4*S_,y-R-4*S_,x+R+4*S_,y+R+4*S_),fill=(24,19,18,255)); d.ellipse((x-R,y-R,x+R,y+R),fill=col+(255,))
    L=L.resize((L.width//S_,L.height//S_),Image.LANCZOS)
    pa_sh(im,L,int(cx-w/2-w*0.12),int(cy-h/2-h*0.12),al)
def fall_cards(im,g,cx,y0,y1,n=7,seed=3,s=0.42,al=1.0,suck=None):
    """name cards slipping out of the cloud and falling (frame 0 already moving); suck=(t, x, y): from t they fly
    into that point and vanish (the match into BEJELUJOR)"""
    rr=random.Random(seed)
    for i in range(n):
        x0=cx+rr.uniform(-230,230); per=rr.uniform(1.6,2.2); ph=rr.uniform(0,per); rot=rr.uniform(-1,1); nm=TREE[i%6][0]; sx=TREE[i%6][1]
        u=((g+ph)%per)/per; x=x0+math.sin(u*5+i)*30; y=y0+(y1-y0)*u**1.6; a=al*cl(u*6)*cl((1-u)*4)
        if suck and g>=suck[0]:
            v=eio3((g-suck[0])/0.6); u0=((suck[0]+ph)%per)/per; xs=x0+math.sin(u0*5+i)*30; ys=y0+(y1-y0)*u0**1.6
            x=xs+(suck[1]-xs)*v; y=ys+(suck[2]-ys)*v; a=al*(1-v)
        if a<=0.02: continue
        L=Image.new('RGBA',(int(170*s)+20,int(210*s)+20),(0,0,0,0)); pcard(L,L.width/2,L.height/2,nm,sx,s,1.0)
        L=L.rotate(rot*40*u+math.sin(g*3+i)*8,expand=True,resample=Image.BICUBIC); pa(im,L,int(x-L.width/2),int(y-L.height/2),a)
def hook_draw(im,g,t0):
    """frame 0 / loop-back: grandma's thought cloud holding the family tree, cards slipping out of it"""
    cloud_shape(im,535,770,700,470,cl((g-t0)/0.3) if t0>0 else 1.0)
    mini_tree(im,535,770,0.6,g,t0-1,wob=1.0)
    fall_cards(im,g,535,960,1200,al=cl((g-t0)/0.3) if t0>0 else 1.0,s=0.5)
def finger_at(im,px,py,g,t,lead=0.5):
    """the shared pointing hand (_finger_sprite, index finger at the left edge) tapping a canvas point at t, plus its
    tap cue; for drawn UI (on the recording the phone draws its own finger)"""
    dt=g-t
    if not (-lead<=dt<0.7): return
    if 0<=dt<0.1: cue(t,'tap')
    f=_finger_sprite(150); off=(1-eoe((dt+lead)/lead))*1.0 if dt<0 else eio3(dt/0.7)
    press=0.92 if 0<=dt<0.15 else 1.0
    if press<1: f=f.resize((int(f.width*press),int(f.height*press)),Image.BILINEAR)
    pa(im,f,int(px+off*110-f.width*FG_TIP),int(py+off*240+4),cl(1-off*1.2+0.2))
def hold_ring(im,cx,cy,g,t0,t1,r=58):
    """press-and-hold indicator: a ring that fills clockwise from t0 to t1 (not a quick tap)"""
    if not (t0<=g<=t1+0.4): return
    u=cl((g-t0)/(t1-t0)); a=1-eoe((g-t1)/0.4) if g>t1 else 1.0; d=ImageDraw.Draw(im,'RGBA')
    d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=(255,255,255,int(90*a)),width=8)
    if u>0.02: d.arc((cx-r,cy-r,cx+r,cy+r),-90,-90+360*u,fill=YEL+(int(255*a),),width=9)
def panel(im,cx,y0,w,h,g,t0,al=1.0,rad=30):
    """glass panel that pops up from below at t0; returns its layer origin for drawing inside (or None)"""
    if g<t0: return None
    p=eb((g-t0)/0.45); L=glass(w,h,rad).copy(); return L,int(cx-w/2),int(y0+(1-cl(p))*80),cl(p*2.5)*al
def rel_list(im,g,t0,hl):
    """the relation list that long-press opens (rows exactly as the app: ARB bejelujorRelation*), redrawn sharp and big;
    hl=[(t,row)] lights the row being said"""
    pp=panel(im,540,560,640,500,g,t0)
    if not pp: return
    L,x,y,a=pp; d=ImageDraw.Draw(L)
    rows=['Istri','Anak laki-laki','Anak perempuan','Saudara laki-laki','Saudara perempuan','Ayah','Ibu']
    cur=[r for t,r in hl if g>=t]
    for i,r in enumerate(rows):
        yy=24+i*66
        if cur and cur[-1]==r: d.rounded_rectangle((16,yy,624,yy+60),radius=14,fill=YEL)
        elif i: d.line((30,yy,610,yy),fill=(96,130,225,120),width=2)
        d.text((44,yy+30),r,font=font(38,'Bold'),fill=INK if (cur and cur[-1]==r) else WHITE,anchor='lm')
    LY.note('card','relasi',(x,y,x+640,y+500),g)
    pa_sh(im,L,x,y,a)
def well(im,cx,cy,g,t0):
    """a stone well (drawn, flat with a dark outline): the HP falls in here"""
    if g<t0: return
    p=eb((g-t0)/0.45); S_=2; w,h=300,250; L=Image.new('RGBA',(w*S_,h*S_),(0,0,0,0)); d=ImageDraw.Draw(L); ol=(24,19,18,255)
    d.rectangle((40*S_,10*S_,52*S_,120*S_),fill=(120,84,52,255),outline=ol,width=3*S_); d.rectangle((248*S_,10*S_,260*S_,120*S_),fill=(120,84,52,255),outline=ol,width=3*S_)
    d.rectangle((30*S_,4*S_,270*S_,22*S_),fill=(150,104,62,255),outline=ol,width=3*S_)
    d.rounded_rectangle((20*S_,110*S_,280*S_,240*S_),radius=16*S_,fill=(132,140,156,255),outline=ol,width=4*S_)
    for r in range(3):
        yy=(140+r*34)*S_; d.line((24*S_,yy,276*S_,yy),fill=ol,width=2*S_)
        for k in range(5): xx=(40+k*56+(r%2)*28)*S_; d.line((xx,yy-34*S_,xx,yy),fill=ol,width=2*S_)
    d.ellipse((26*S_,92*S_,274*S_,140*S_),fill=(12,22,40,255),outline=ol,width=4*S_)
    L=L.resize((w,h),Image.LANCZOS); pa_sh(im,L,int(cx-w/2),int(cy-h/2+(1-cl(p))*60),cl(p*2.5))
def gedfile(im,cx,cy,s,g,t0,al=1.0,rot=0.0):
    """a GEDCOM file: paper sheet with a folded corner, '.ged' band and a little tree drawn on it"""
    if g<t0 or al<=0.01: return
    p=eb((g-t0)/0.45); S_=2; w,h=int(260*s),int(320*s); L=Image.new('RGBA',(w*S_,h*S_),(0,0,0,0)); d=ImageDraw.Draw(L); ol=(24,19,18,255)
    c=int(60*s*S_); d.polygon([(0,0),(w*S_-c,0),(w*S_-1,c),(w*S_-1,h*S_-1),(0,h*S_-1)],fill=(250,248,240,255),outline=ol)
    d.polygon([(w*S_-c,0),(w*S_-c,c),(w*S_-1,c)],fill=(210,206,196,255),outline=ol)
    d.rectangle((0,int(h*S_*0.62),w*S_-1,int(h*S_*0.84)),fill=YEL+(255,))
    d.text((w*S_//2,int(h*S_*0.73)),'.ged',font=font(max(8,int(54*s*S_)),'Bold'),fill=INK,anchor='mm')
    tx,ty,u=w*S_//2,int(h*S_*0.3),int(34*s*S_)
    for a_,b_ in ((0,-1),(-1,0),(1,0),(-1,1),(1,1)):
        d.rounded_rectangle((tx+a_*u*1.4-u*0.45,ty+b_*u*1.2-u*0.4,tx+a_*u*1.4+u*0.45,ty+b_*u*1.2+u*0.4),radius=int(u*0.15),fill=(BLUE if a_<=0 else PINK)+(255,))
    d.line((tx,ty-u*0.8,tx,ty-u*0.4),fill=ol,width=max(2,S_*2)); d.line((tx-u*0.95,ty,tx+u*0.95,ty),fill=ol,width=max(2,S_*2))
    L=L.resize((w,h),Image.LANCZOS)
    if rot: L=L.rotate(rot,expand=True,resample=Image.BICUBIC)
    sc=0.75+0.25*cl(p,0,1.08); L=L.resize((max(1,int(L.width*sc)),max(1,int(L.height*sc))),Image.BILINEAR)
    LY.note('card','gedcom',(cx-L.width//2,cy-L.height//2,cx+L.width//2,cy+L.height//2),g)
    pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2),cl(p*2.5)*al)
def app_card(im,cx,cy,name,g,t0,al=1.0):
    """a generic app card (no logo, Pelajaran A5): rounded tile with a tree glyph and the app's name as text"""
    pp=panel(im,cx,cy-72,248,144,g,t0,al,24)
    if not pp: return
    L,x,y,a=pp; d=ImageDraw.Draw(L)
    d.rounded_rectangle((16,40,76,100),radius=14,fill=YEL); d.line((46,54,46,70),fill=INK,width=5); d.line((30,70,62,70),fill=INK,width=5)
    for xx in (30,62): d.line((xx,70,xx,84),fill=INK,width=5)
    d.text((88,72),name,font=_fit(name,36,148),fill=WHITE,anchor='lm'); pa_sh(im,L,x,y,a)
def sky_cloud(im,cx,cy,w,g,t0,al=1.0):
    if g<t0: return
    p=eb((g-t0)/0.45); cloud_shape(im,cx,cy+(1-cl(p))*40,w,w*0.55,cl(p*2.5)*al,(236,244,255),trail=False)
def ctag(im,txt,cx,cy,g,t0,fill=YEL,tc=INK,sz=30):
    """tagpill() centred on (cx, cy)"""
    w=font(sz,'Bold').getlength(txt)+40; tagpill(im,txt,cx-w/2,cy-sz*0.85,g,t0,fill,tc,sz)

# ------------------------------------------------------------------ S0  0 - 7.3  ENGGAR: silsilah cuma di kepala nenek! / Wah, kepala nenek nggak bisa di-backup.
T_BACKUP=wt('backup',6); T_GAGAL=T_BACKUP+0.45
def S0(g):
    im=bg4(g,'maroon')
    hook_draw(im,g,-1.0)
    kwords(im,[[('SILSILAH',-0.5),('CUMA',wt('cuma'))],[('DI',wt('di',2.3)),('KEPALA',wt('kepala')),('NENEK?',wt('nenek'))]],
           540,330,84,g,keys={'NENEK?'})
    if g>=T_BACKUP-0.3:                          # "nggak bisa di-backup": a backup window that stalls, then fails
        pp=panel(im,700,980,340,150,g,T_BACKUP-0.3)
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((24,36),'Backup nenek',font=font(32,'Bold'),fill=WHITE,anchor='lm')
        fill=min(0.42,eoe((g-T_BACKUP+0.2)/0.5)*0.42)
        d.rounded_rectangle((24,78,316,104),radius=13,fill=(40,52,96)); d.rounded_rectangle((24,78,24+292*fill,104),radius=13,fill=YEL if g<T_GAGAL else RED2)
        if g>=T_GAGAL: d.text((24,128),'Gagal!',font=font(30,'Bold'),fill=RED2,anchor='lm'); icon(d,'cross',300,128,14,RED2,(14,26,72))
        LY.note('card','backup',(x,y,x+340,y+150),g); pa_sh(im,L,x,y,a)
    return im
# ------------------------------------------------------------------ S1  7.3 - 14.85  Muridku sekalian, makanya ada Bejelujor. Artinya menelusuri asal usul, catatan silsilah keluarga.
T_MAKANYA=wt('makanya'); T_BEJ=wt('bejelujor'); T_ARTI=wt('artinya'); T_CATAT=wt('catatan')
def S1(g):
    ts=BND[1]; im=bg4(g,'plum')
    # L3: no headline, the word itself is the hero (comp_audit --sparse 1)
    if g<T_MAKANYA:                              # match: grandma's cloud from the hook shrinks toward the centre ...
        u=eio3((g-ts)/(T_MAKANYA-ts)); fa=1-cl((g-T_MAKANYA+0.3)/0.3)   # fades out as its cards are pulled away
        cloud_shape(im,535,int(770-70*u),int(700-260*u),int(470-175*u),fa)
        mini_tree(im,535,int(770-70*u),0.6-0.25*u,g,-9,al=fa,wob=1.0)
    if g<T_MAKANYA+0.7: fall_cards(im,g,540,880,1120,al=1.0,suck=(T_MAKANYA,540,700))   # ... its cards fly into the word
    if T_MAKANYA-0.1<=g<T_BEJ+0.1:               # one glowing card collects them, then bursts into BEJELUJOR
        p=eb((g-T_MAKANYA+0.1)/0.5); q=1-cl((g-T_BEJ+0.15)/0.25)
        d=ImageDraw.Draw(im,'RGBA'); r=int(170*cl(p,0,1.1)); d.ellipse((540-r,700-r,540+r,700+r),fill=YEL+(int(60*q),))
        if p>0.12: pcard(im,540,700,'?','m',1.2*cl(p,0,1.1),q)   # a card under ~0.15 scale has no room for its strip
    if g>=T_BEJ-0.05:
        kinetic(im,'BEJELUJOR',540,700,124,g,T_BEJ-0.05,YEL,0.05)
        if g<T_BEJ+0.8: burst(im,540,700,g,T_BEJ+0.3,16,320)
    kwords(im,[[('menelusuri',wt('menelusuri')),('asal',wt('asal')),('usul',wt('usul'))]],540,830,54,g)
    if g>=T_CATAT: ychip(im,'catatan silsilah keluarga',472,960,g,T_CATAT,44)
    return im
# ------------------------------------------------------------------ S2  14.85 - 18.9  Buka Eksplorasi, ketuk Bejelujor, lalu Silsilah baru.  (PIP, recording 6.75 -> 9.5)
TAP_BEJ=tap_at('vid@7.6','Bejelujor'); BJ=ui('vid@7.6','Bejelujor'); TILE=(BJ[0]-16,BJ[1]-64,BJ[2]+16,BJ[3]+6)
SB=ui('vid@9.2','Silsilah baru'); TAP_SB=tap_at('vid@9.2','Silsilah baru')
V_EKS=view_on('vid@7.6',TILE,zoom=1.45,frac=0.4,wide=True); V_HUB=view_on('vid@9.2',SB,zoom=1.2,frac=0.7,wide=True)
T_EKS=wt('eksplorasi'); T_KETUK=wt('ketuk',16); T_SB=wt('silsilah',17.5)
def S2(g):
    ts=BND[2]; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Buka Eksplorasi',62),(T_KETUK,'Ketuk Bejelujor',62),(T_SB-0.1,'Silsilah baru',64)],540,HY,g)
    st=6.75+(g-ts) if g<16.75 else 8.65+(g-16.75)*0.4          # recording second shown (tap Bejelujor 8.1, Silsilah baru 9.1)
    view=vk(g,[(ts,V_EKS),(16.45,V_EKS),(16.95,V_HUB),(18.9,V_HUB)])
    mphone(im,g,ts,screen4(vframe(st),view,(),[(ts+8.1-6.75,TAP_BEJ),(16.75+(9.1-8.65)/0.4,TAP_SB)],g))
    if g<16.3: mark(im,g,T_EKS+0.1,16.1,TILE,'box')
    loupe(im,vframe(7.6),TILE,g,T_EKS+0.35,16.15,560,930,scale=4.0,src='phone')
    if g>=16.9: mark(im,g,17.3,18.7,SB,'box')
    return im
# ------------------------------------------------------------------ S3  18.9 - 25.87  Langsung ditanya: simpan di mana? Mode Lokal, cuma di HP-mu. Mode Cloud, bisa dibuka di HP lain.
SMN=ui('vid@11.6','Simpan silsilah di mana?'); V_SHEET=view_on('vid@11.6',SMN,zoom=1.2,frac=0.25,wide=True)
T_LOKAL=wt('mode',21); T_CLOUD=wt('mode',23.3); T_SPLIT=T_LOKAL-0.25
def mode_panel(im,cx,g,t0,active,kind,title,desc):
    pp=panel(im,cx,580,370,390,g,t0,1.0 if active else 0.45)
    if not pp: return
    L,x,y,a=pp; d=ImageDraw.Draw(L)
    if kind=='lokal':                            # one phone with a padlock
        d.rounded_rectangle((130,18,240,180),radius=18,outline=WHITE,width=8); d.ellipse((176,158,194,172),fill=WHITE)
        L.alpha_composite(PR.get('padlock',96),(196,92))
    else:                                        # a cloud between two phones
        for xx in (66,304): d.rounded_rectangle((xx-38,70,xx+38,184),radius=12,outline=WHITE,width=7)
        for xx in (104,266): d.line((xx,124,185,84),fill=YEL,width=5)
        cloud_shape(L,185,62,200,108,1.0,(236,244,255),trail=False)
    d.text((185,226),title,font=font(42,'Bold'),fill=YEL if active else WHITE,anchor='mm')
    for i,ln in enumerate(_wrap(desc,font(30,'Bold'),320)): d.text((185,278+i*40),ln,font=font(30,'Bold'),fill=WHITE,anchor='mm')
    s=1.0+0.03*active; L=L.resize((int(370*s),int(390*s)),Image.BILINEAR)
    LY.note('card',title,(x,y,x+L.width,y+L.height),g); pa_sh(im,L,int(cx-L.width/2),y,a)
def S3(g):
    ts=BND[3]; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Simpan di mana?',64),(T_LOKAL,'Mode Lokal',66),(T_CLOUD,'Mode Cloud',66)],540,HY,g)
    if g<T_SPLIT+0.3:
        st=11.6                                  # the sheet as it stays open (recording 10.6 - 21.8)
        mphone(im,g,ts,screen4(vframe(st),V_SHEET,(),(),g),slide=False)
        loupe(im,vframe(11.6),SMN,g,ts+0.25,T_SPLIT,560,720,scale=2.6,src='phone')
        if g>T_SPLIT: im=Image.blend(im,bg4(g,'navy'),cl((g-T_SPLIT)/0.3))   # the sheet splits into the two modes
    mode_panel(im,262,g,T_SPLIT,g<T_CLOUD,'lokal','Mode Lokal','Hanya tersimpan di perangkat ini.')
    mode_panel(im,678,g,T_SPLIT+0.12,g>=T_CLOUD,'cloud','Mode Cloud','Bisa dibuka dan diubah dari akun ini di HP lain.')
    if g>=wt('lain',25): ctag(im,'perlu login',678,1010,g,wt('lain',25),YEL,INK,30)
    return im
# ------------------------------------------------------------------ S4  25.87 - 30.82  BAIM: Kalau HP-ku kecemplung sumur, Ketua? / Pakai Cloud, tetap aman!
T_CEMP=wt('kecemplung'); T_PAKAI=wt('pakai'); T_AMAN=wt('aman',29.5)
def S4(g):
    ts=BND[4]; im=bg4(g,'teal')
    hswap(im,[(ts+0.1,'HP kecemplung?',64),(T_PAKAI,'Pakai Cloud',66),(T_AMAN-0.1,'Tetap aman!',68)],540,HY,g)
    well(im,700,960,g,ts-0.15)
    if g<T_CEMP+0.55:                            # the phone tumbles into the well
        u=eio3((g-T_CEMP+0.25)/0.7); L=PR.get('smartphone',170).rotate(u*300,expand=True,resample=Image.BICUBIC)
        pa(im,L,int(700-L.width/2+(1-u)*-60),int(600+u*330-L.height/2),1-cl((u-0.85)*7))
    if T_CEMP+0.45<=g<T_CEMP+1.2:                # splash
        d=ImageDraw.Draw(im,'RGBA'); v=(g-T_CEMP-0.45)/0.75
        for k in range(9):
            a_=math.pi*(0.15+0.7*k/8); r_=40+190*v; x=700+math.cos(a_)*r_*-1; y=870-math.sin(a_)*r_*1.2+v*v*260
            d.ellipse((x-12,y-12,x+12,y+12),fill=(150,210,255,int(255*(1-v))))
        if g<T_CEMP+0.6: cue(T_CEMP+0.45,'boing',-3)
    sky_cloud(im,520,690,440,g,T_PAKAI)
    if g>=T_PAKAI+0.5:                           # a new phone floats down from the cloud, the tree whole on it
        u=eoe((g-T_PAKAI-0.5)/0.9); y=700+u*160
        L=PR.get('smartphone',200); pa_sh(im,L,int(440-L.width/2),int(y+40-L.height/2),cl(u*3))
        mini_tree(im,440,y+32,0.23,g,T_PAKAI+1.0)
    say(im,'Kalau HP-ku kecemplung sumur, Ketua?',g,26.02,27.92,w=460)
    return im
# ------------------------------------------------------------------ S5  30.82 - 35.63  Tambah keluarga? Tahan kartu, pilih istri, anak, ayah, atau ibu.  (PIP, recording 30.4 -> 33.8)
CARD_B=ui('vid@31.4','bono'); CARD_R=(CARD_B[0]-8,CARD_B[1]-112,CARD_B[2]+8,CARD_B[3]+6)   # whole card: OCR name strip + the symbol above
V_CARD=view_on('vid@31.4',CARD_R,zoom=1.8,frac=0.3,wide=True)
T_TAHAN=wt('tahan'); T_PILIH=wt('pilih')
def S5(g):
    ts=BND[5]; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Tambah keluarga?',62),(T_TAHAN,'Tahan kartunya',62),(T_PILIH,'Pilih relasinya',62)],540,HY,g)
    st=min(30.4+(g-ts),33.8)
    mphone(im,g,ts,screen4(vframe(st),V_CARD,(),(),g),slide=False)
    cx,cy=phone_pt((CARD_B[0]+CARD_B[2])/2,(CARD_B[1]+CARD_B[3])/2)
    if g<T_TAHAN+0.9: finger_at(im,cx,cy,g,T_TAHAN-0.1) if g<T_TAHAN+0.1 else None
    hold_ring(im,cx,cy,g,T_TAHAN-0.1,T_TAHAN+0.5,70)
    loupe(im,vframe(31.4),CARD_R,g,ts-0.05,T_TAHAN-0.15,640,880,scale=2.4,src='phone')
    if T_TAHAN<=g<T_PILIH+0.3: sticker(im,'tahan',cx+150,cy-90,g,T_TAHAN+0.1,-8,YEL,INK,44,t_out=T_PILIH)
    rel_list(im,g,T_PILIH-0.2,[(wt('istri'),'Istri'),(wt('anak',33.5),'Anak laki-laki'),(wt('ayah'),'Ayah'),(wt('ibu',35),'Ibu')])
    return im
# ------------------------------------------------------------------ S6  35.63 - 38.15  Atau ketuk kartu, lalu tombol tambah.  (drawn tree, L2)
T_KETUK2=wt('ketuk',35.9); T_TOMBOL=wt('tombol'); T_TAMBAH=wt('tambah',37.4)
def S6(g):
    ts=BND[6]; im=bg4(g,'teal')
    hswap(im,[(ts+0.1,'Atau ketuk kartu',62),(T_TOMBOL-0.15,'Lalu tombol tambah',60)],540,HY,g)
    sel=g>=T_KETUK2
    pcard(im,330,690,'bono','m',1.65,cl((g-ts)/0.3),sel); pcard(im,650,690,'bini','f',1.65,cl((g-ts-0.08)/0.3))
    d=ImageDraw.Draw(im,'RGBA'); d.line((455,690,525,690),fill=(150,160,190,230),width=7)
    finger_at(im,330,660,g,T_KETUK2)
    if g>=T_KETUK2+0.2:                          # the action dock slides up: + edit menu delete (as in the app)
        p=eoe((g-T_KETUK2-0.2)/0.4); L=glass(380,100,50).copy(); dd=ImageDraw.Draw(L)
        hl=g>=T_TAMBAH-0.1
        if hl: dd.ellipse((22,8,106,92),fill=YEL)
        icon(dd,'plus',64,50,26,INK if hl else WHITE,(14,26,72)); icon(dd,'pencil',156,50,26,WHITE,(14,26,72))
        for k in (-1,0,1): dd.ellipse((240+k*16-5,45,240+k*16+5,55),fill=WHITE)
        dd.rounded_rectangle((308,30,340,74),radius=6,outline=RED2,width=6); dd.line((300,30,348,30),fill=RED2,width=6)
        LY.note('card','dok',(470,900,850,1000),g); pa_sh(im,L,470,int(900+(1-p)*120),cl(p*2.5))
        finger_at(im,534,950,g,T_TAMBAH)
    if g>=T_TAMBAH+0.15:                         # a child card appears, linked under the couple
        d.line((490,690,490,880),fill=(150,160,190,230),width=7); d.line((310,880,490,880),fill=(150,160,190,230),width=7); d.line((310,880,310,930),fill=(150,160,190,230),width=7)
        p=eb((g-T_TAMBAH-0.15)/0.4); pcard(im,310,1030-(1-cl(p))*40,'beno','m',1.0,cl(p*2.5))
        if g<T_TAMBAH+0.3: cue(T_TAMBAH+0.15,'success',-6)
    return im
# ------------------------------------------------------------------ S7  38.15 - 44.65  ENGGAR: Sepupuku di Pontianak mau ikut ngisi, Ketua! / Bisa! Di Mode Cloud, undang lewat username atau tautan.
T_BISA=wt('bisa',40.9); T_UNDANG=wt('undang'); T_USER=wt('username'); T_TAUT=wt('tautan')
def S7(g):
    ts=BND[7]; im=bg4(g,'plum')
    hswap(im,[(ts+0.1,'Sepupu ikut ngisi?',60),(T_BISA,'Bisa! Mode Cloud',62),(T_UNDANG-0.1,'Undang keluarga',62)],540,HY,g)
    if g<T_UNDANG:                               # Sambas -> Pontianak, one tree shared over the cloud
        a=1-cl((g-T_UNDANG+0.3)/0.3)
        for (x,y,nm,t) in ((250,700,'Sambas',ts-0.15),(720,830,'Pontianak',ts+0.25)):
            if g>=t:
                L=PR.get('smartphone',170); pa_sh(im,L,int(x-L.width/2),int(y-L.height/2),a*cl((g-t)/0.3))
                mini_tree(im,x,y-10,0.19,g,t+0.2,al=a); label(im,nm,x,y+150,g,t+0.15,'c',34,YEL,INK) if a>0.5 else None
        if g>=T_BISA-0.2:
            sky_cloud(im,485,600,230,g,T_BISA-0.2,a); dotted(im,(330,640),(430,580),g,T_BISA,0.5); dotted(im,(560,600),(660,760),g,T_BISA+0.2,0.5)
    else:                                        # the invite card, ARB text exact (bejelujorMembers*)
        pp=panel(im,450,560,680,420,g,T_UNDANG-0.1)
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((34,48),'Undang keluarga',font=font(42,'Bold'),fill=WHITE,anchor='lm')
        on=g>=T_USER-0.1; d.rounded_rectangle((20,92,660,236),radius=18,outline=(YEL if on else (96,130,225)),width=5 if on else 2)
        icon(d,'person',70,136,22,YEL,(14,26,72)); d.text((110,136),'Undang lewat username',font=font(34,'Bold'),fill=WHITE,anchor='lm')
        d.rounded_rectangle((40,170,640,222),radius=12,fill=(8,14,40)); d.text((60,196),'Username SambasKu (tanpa @)',font=font(28,'Medium'),fill=(170,180,210),anchor='lm')
        on2=g>=T_TAUT-0.1; d.rounded_rectangle((20,266,660,390),radius=18,outline=(YEL if on2 else (96,130,225)),width=5 if on2 else 2)
        icon(d,'link',74,328,24,YEL,(14,26,72)); d.text((120,328),'Atau bagikan tautan',font=font(34,'Bold'),fill=WHITE,anchor='lm')
        LY.note('card','undang',(x,y,x+680,y+420),g); pa_sh(im,L,x,y,a)
    say(im,'Sepupuku di Pontianak mau ikut ngisi, Ketua!',g,38.33,40.63,w=470)
    return im
# ------------------------------------------------------------------ S8  44.65 - 49.7  Editor bisa ubah, Pembaca cuma lihat. Satu silsilah, digarap ramai-ramai.
T_EDITOR=wt('editor'); T_PEMBACA=wt('pembaca'); T_SATU=wt('satu',47); T_DIGARAP=wt('digarap')
def role_card(im,cx,g,t0,al,kind,title,hint):
    pp=panel(im,cx,580,380,300,g,t0,al)
    if not pp: return
    L,x,y,a=pp; d=ImageDraw.Draw(L)
    d.ellipse((150,24,230,104),fill=YEL); icon(d,kind,190,64,24,INK,YEL)
    d.text((190,146),title,font=font(46,'Bold'),fill=YEL,anchor='mm')
    for i,ln in enumerate(_wrap(hint,font(30,'Bold'),330)): d.text((190,204+i*40),ln,font=font(30,'Bold'),fill=WHITE,anchor='mm')
    LY.note('card',title,(x,y,x+380,y+300),g); pa_sh(im,L,x,y,a)
def S8(g):
    ts=BND[8]; im=bg4(g,'teal')
    hswap(im,[(ts+0.1,'Editor bisa ubah',62),(T_PEMBACA,'Pembaca cuma lihat',60),(T_SATU,'Digarap ramai-ramai',58)],540,HY,g)
    if g<T_SATU+0.3:
        a=1-cl((g-T_SATU)/0.3)
        role_card(im,265,g,ts-0.15,a,'pencil','Editor','Dapat melihat dan mengubah data.')
        role_card(im,685,g,T_PEMBACA,a,'eye','Pembaca','Hanya dapat melihat data.')
    else:                                        # our cast crowds around one tree, each adding a card
        mini_tree(im,540,780,0.82,g,[T_SATU-0.1,T_SATU,T_SATU+0.1,T_DIGARAP+0.2,48.7,49.1])
        for k,(c,x,y,t) in enumerate((('baim',170,620,T_DIGARAP),('santri',880,640,48.6),('rino',170,860,49.0))):   # clear of the PIP circle
            if g>=t:
                p=eb((g-t)/0.4); L=_head(c,'smile' if g<t+0.5 else 'laugh',180,x>500,1.0); pa(im,L,int(x-L.width/2),int(y-L.height/2+(1-cl(p))*50),cl(p*2.5))
                if g<t+0.1: cue(t,'pop',-4)
    return im
# ------------------------------------------------------------------ S9  49.7 - 52.45  BETUL APA BETUL? -> BETULLL!
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    betul(im,g,wt('betul',49.8),BETUL_T)
    return im
# ------------------------------------------------------------------ S10 52.45 - 55.17  RINO: Kalau pindah aplikasi, datanya hilang dong?
T_HILANG=wt('hilang')
def locked_app(im,g,t0,al=1.0,lock=True):
    """the tree locked inside one app: a phone with the tree, a padlock and a chain across"""
    if g<t0: return
    p=eb((g-t0)/0.45); L=PR.get('smartphone',260); x,y=560,810+(1-cl(p))*60
    pa_sh(im,L,int(x-L.width/2),int(y-L.height/2),cl(p*2.5)*al)
    mini_tree(im,x,y-20,0.36,g,t0+0.2,al=al)
    if lock:
        d=ImageDraw.Draw(im,'RGBA'); d.line((x-200,y+90,x+200,y-60),fill=(150,158,180,int(255*al)),width=14)
        prop(im,'padlock',x,y+20,150,g,t0+0.3,sfx='thump')
def S10(g):
    ts=BND[10]; im=bg4(g,'maroon')
    hswap(im,[(ts+0.1,'Pindah aplikasi?',62),(T_HILANG-0.1,'Datanya hilang?',64)],540,HY,g)
    locked_app(im,g,ts-0.15)
    if g>=T_HILANG-0.1: closeup(im,'rino','shock',g,T_HILANG-0.1,DUR,472,820,600)
    say(im,'Kalau pindah aplikasi, datanya hilang dong?',g,52.65,T_HILANG-0.15,w=470)
    return im
# ------------------------------------------------------------------ S11 55.17 - 59.22  INAMA SYUDUDU! (ooh) / Export aja ke GEDCOM.  (recording menu at 100 s)
T_INAMA=55.33; T_EXP=wt('export'); EXP=ui('vid@100','Export GEDCOM'); V_MENU=view_on('vid@100',EXP,zoom=1.0,frac=0.5)
def S11(g):
    ts=BND[11]; im=bg4(g,'navy')
    if g<T_EXP-0.3:
        L=PR.get('smartphone',260); pa_sh(im,L,int(560-L.width/2),int(810-L.height/2),1.0); mini_tree(im,560,790,0.36,g,-9)
        bigchip(im,'INAMA SYUDUDU!',HY+10,g,T_INAMA,78)
        v=eio3((g-T_INAMA-0.1)/0.6)              # the padlock snaps open and flies off, the chain drops
        Lp=PR.get('padlock',150,open_=True).rotate(v*-160,expand=True,resample=Image.BICUBIC)
        pa(im,Lp,int(560-Lp.width/2+v*420),int(830-Lp.height/2-v*380+v*v*200),1-cl(v*1.2-0.2))
        crowd(im,g,[56.6],1000)
    else:
        hswap(im,[(T_EXP-0.3,'Export ke GEDCOM',62)],540,HY,g)
        mphone(im,g,T_EXP-0.35,screen4(vframe(100.0),V_MENU,(),[(T_EXP+0.9,tap_at('vid@100','Export GEDCOM'))],g))
        mark(im,g,T_EXP+0.1,DUR,EXP,'box')
        loupe(im,vframe(100.0),EXP,g,T_EXP+0.25,DUR,540,760,scale=3.0,src='phone')
    return im
# ------------------------------------------------------------------ S12 59.22 - 68.05  GEDCOM itu format standar silsilah sedunia. MyHeritage, Ancestry, Gramps. File GEDCOM lama? Tinggal impor.  (L2, PIP)
T_STD=wt('standar'); T_BISA2=wt('bisa',61.8); T_MH=wt('myheritage'); T_AN=wt('ancestry'); T_GR=wt('gramps'); T_FILE=wt('file',65.5); T_IMPOR=wt('impor',67)
def S12(g):
    ts=BND[12]; im=bg4(g,'plum')
    hswap(im,[(ts+0.1,'Format standar silsilah',56),(T_BISA2,'Dibuka di aplikasi lain',54),(T_FILE-0.1,'File lama? Impor!',60)],540,HY,g)
    if g<T_BISA2:                                # match: the Export row of S11 becomes the file (grows from the loupe spot)
        u=eoe((g-ts)/0.5); gedfile(im,540,int(760-u*40),0.9+0.3*u,g,ts-0.5)
        if g>=T_STD: htxt(im,'Genealogical Data Communication',540,935,36,g,T_STD,YEL)
        if g>=T_STD+0.6: ctag(im,'sejak 1984',540,1040,g,T_STD+0.6,WHITE,INK,34)
    elif g<T_FILE:                               # one file, three apps (names only, no logos)
        gedfile(im,540,660,0.85,g,-9)
        for k,(nm,t,x) in enumerate((('MyHeritage',T_MH,220),('Ancestry',T_AN,472),('Gramps',T_GR,724))):
            if g>=t-0.45:
                u=eio3((g-t+0.45)/0.45); fx=540+(x-540)*u; fy=700+(860-700)*u
                if u<1: gedfile(im,int(fx),int(fy),0.22,g,-9,1.0)
                if 0<=g-t+0.45<0.1: cue(t-0.45,'whoosh',-8)
                app_card(im,x,920,nm,g,t)
    else:                                        # an old file slides into the phone: Impor GEDCOM
        L=PR.get('smartphone',260); pa_sh(im,L,int(640-L.width/2),int(820-L.height/2),cl((g-T_FILE)/0.3))
        u=eio3((g-T_FILE-0.2)/0.8); gedfile(im,int(300+340*u),int(760+40*u),0.7-0.45*u,g,T_FILE,1-cl((u-0.9)*10),rot=(1-u)*12)
        if g>=T_FILE+1.0: mini_tree(im,640,800,0.33,g,[T_FILE+1.0+k*0.12 for k in range(6)])
        if g>=T_IMPOR-0.1: ychip(im,'Impor GEDCOM',600,1060,g,T_IMPOR-0.1,46)
        if g>=T_FILE+0.6: ctag(im,'GEDCOM 5.5.1 dan 7.0',300,600,g,T_FILE+0.6,WHITE,INK,32)
    return im
# ------------------------------------------------------------------ S13 68.05 - 70.49  NAPI: Kakek buyutku go internasional!
T_INTER=wt('internasional')
def S13(g):
    ts=BND[13]; im=bg4(g,'teal')
    hswap(im,[(ts+0.1,'Kakek buyut go global',58)],540,HY,g)
    prop(im,'globe',540,780,380,g,ts-0.15)
    a=(g-ts)*2.4                                 # the kakek card rides a paper plane around the globe
    x=540+math.cos(a)*300; y=760+math.sin(a)*120
    d=ImageDraw.Draw(im,'RGBA'); d.polygon([(x-90,y+40),(x+90,y+10),(x-40,y+70)],fill=(250,250,250,255),outline=(24,19,18,255))
    pcard(im,x,y-50,'kakek','m',0.85,cl((g-ts)/0.3),shades=True)
    if g>=T_INTER-0.1: closeup(im,'napi','laugh',g,T_INTER-0.1,DUR,472,820,600)
    say(im,'Kakek buyutku go internasional!',g,68.21,T_INTER-0.15,w=440)
    return im
# ------------------------------------------------------------------ S14 70.49 - end  KEPROK ATUH! -> CTA (Eksplorasi > Bejelujor) + adu pilihan; loops to the hook cloud
CTA=dict(screen=lambda: screen4(vframe(95.5),(192,150,1.0)),confetti_t=wt('keprok',70.5),title='Catat silsilahmu',
         title_t=wt('catat',72.3),chip='Eksplorasi > Bejelujor',chip_t=wt('silsilahmu',73),
         comment=(wt('lebih',74),wt('tulis',76),'Lebih hafal keluarga','ayah atau ibu?'),loop=dict(draw=hook_draw))
def S14(g): return keprok(g,BND[14],wt('keprok',70.5))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14]

TRANS={1:'match',2:'sweep',3:'stack',4:'whip',5:'match',6:'zoom',7:'cut',8:'sweep',9:'cut',10:'whip',11:'cut',12:'match',13:'zoom',14:'cut'}
SFX=[
    [wt('nenek')+0.05,'impact',-8],                        # hook keyword lands
    [T_GAGAL,'scratch',-3],                                # backup gagal (joke)
    [T_BEJ,'chime',0],                                     # BEJELUJOR
    [T_AMAN,'success',-2],                                 # tetap aman
    [T_TAHAN-0.1,'tick',-6],
    [T_BISA,'chime',-4],                                   # "Bisa!"
    [T_DIGARAP,'crowd_laugh',-10],                         # ramai-ramai
    [BETUL_T,'crowd_betul',0],                             # penonton: BETULLL!
    [T_HILANG,'boing',-4],                                 # Rino shocked (joke)
    [T_INAMA,'chime',0],                                   # INAMA SYUDUDU!
    [56.6,'crowd_ooh',0],                                  # penonton: Ooooh!
    [T_IMPOR,'success',-3],
    [T_INTER,'flutter',-3],                                # kakek go internasional (joke)
    [wt('keprok',70.5)-0.05,'claps',0],                    # KEPROK ATUH!
    [wt('keprok',70.5)+0.2,'crowd_cheer',0],
    [CTA_T+0.35,'swell',0],
]
COVER=dict(title=['Silsilah cuma di','kepala nenek?'],chip='catat di Bejelujor',bg='maroon',
           screen=lambda: screen4(vframe(95.5),(192,150,1.0)),pose='gufron_point',t=9.9)

kit(globals(), 'scene_main')
