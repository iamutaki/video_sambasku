"""Episode 17_tujuman: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/17_tujuman/:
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
# Narration = ONE ElevenLabs take with five voices (input/asli/...mp3, 78.6 s) -> input/ElevenLabs_17_jeda.wav
# (+0.8 s after Arman's punchline for the laugh, +0.7 s after INAMA, +0.5 s after KEPROK; BETUL already had 1.76 s).
# speakers.py: Santri lines 1, 29; Arman 7, 12; Baim 15; Napi 24 (three short pauses added by hand in pauses.json at
# 2.97, 31.25, 33.82: the takes run into each other there). Screens: three screenshots (work/roles.json), no recording:
# the flow taps, how-to colours, win card, streak and share targets are drawn with the app's ARB text and tile colours.
BG_GRID='lines'
MOOD={0:'maroon',1:'plum',2:'navy',3:'navy',4:'teal',5:'maroon',6:'navy',7:'maroon',8:'maroon',9:'navy',10:'teal',
      11:'navy',12:'plum',13:'maroon'}
# layout codes per scene (audit C; 6, 8, 10 drop the headline for variety): 0 L1 poster, 1 L3, 2 L6, 3 L6, 4 L2, 5 L5,
# 6 L4, 7 L1, 8 L4, 9 L2, 10 L3, 11 L3,
# 12 L6, 13 L5 then L1, 14 L1 (CTA)
CTA_T=75.0                       # iris into the closing card: the pause before "Ayo, tebak kata hari ini!"
SUN={14}
PIP={2,3,12}
BETUL_T=60.45                    # the crowd answers in the 1.76 s after "BETUL?"
HOLD=[]
MUSIC_DIP=[(36.55,37.4),(44.55,46.6),(60.3,62.2),(73.7,75.4)]   # laugh, INAMA + ooh, BETULLL, KEPROK
SFX_MAX_PM=38
CAP_KEEP=[1.0,35.0]              # the hook line keeps its caption (poster), and Arman's punchline (it plays under his close-up)
DUO=[(-0.5,3.1),(19.9,22.45),(33.75,35.3),(42.2,44.55),(66.0,67.8)]   # Arman / Napi leave for their close-up
READ=[(40.4,42.3),(51.0,54.0)]
CROWD_FRONT=[('baim',0),('napi',1),('santri',0),('arman',1)]
CROWD_BACK=[('rino',0),('enggar',1),('ibnul',1)]
CUES=mk_cues([(0.0,'gufron_arms',1),(3.3,'gufron_open',0),(7.3,'gufron_point',0),(10.7,'gufron_open',0),(13.7,'gufron_point',0),
    (17.3,'gufron_open',0),(20.1,'gufron_arms',1),(22.5,'gufron_point',0),(25.7,'gufron_open',0),(28.7,'gufron_point',0),
    (31.8,'gufron_think',0),(33.0,'gufron_point',0),(33.8,'gufron_arms',1),(37.4,'gufron_open',0),(39.3,'gufron_point',0),
    (42.3,'gufron_arms',1),(44.55,'gufron_point',0),(46.8,'gufron_open',0),(49.0,'gufron_point',0),(50.9,'gufron_open',0),
    (54.1,'gufron_point',0),(56.3,'gufron_open',0),(59.2,'gufron_point',0),(62.2,'gufron_open',0),(66.1,'gufron_arms',1),
    (68.8,'gufron_open',0),(71.1,'gufron_point',0),(73.7,'gufron_open',0)])
LCUES=mk_cues([(0.0,'santri_think',1),(19.9,'arman_point',1),(33.7,'arman_open',1),(42.2,'baim_point',1),(66.0,'napi_think',1)])
REACT=[(3.4,'laugh'),(9.8,'sparkle'),(22.6,'jump'),(33.1,'sparkle'),(36.7,'laugh'),(41.6,'sparkle'),(44.7,'jump'),
       (50.95,'sparkle'),(55.4,'jump'),(63.0,'sparkle'),(68.9,'laugh'),(72.4,'jump')]
LREACT=[(0.3,'confused'),(21.9,'sparkle'),(34.3,'laugh'),(42.8,'sparkle'),(67.0,'shock')]
PUNCH=[(2.5,0.04),(9.76,0.035),(22.55,0.035),(33.04,0.045),(41.56,0.03),(48.38,0.035),(55.32,0.04),(63.64,0.03),(70.34,0.035)]   # >= 6 s apart

# ------------------------------------------------------------------ 17: pieces (tiles in the app's own colours, tujuman_tile_row.dart)
TG=(106,170,100); TY=(201,180,88); TX=(78,80,86); TE=(16,18,28)   # correct / present / absent (lifted from #3A3A3C so it reads on the grid) / empty
def tile(im,cx,cy,s,ch='',st='e',p=1.0,al=1.0):
    """one Tujuman tile, s px; st = e(mpty) t(yped) g(reen) y(ellow) x (grey); p = flip progress (the colour shows
    after the half turn, like the app)"""
    if al<=0.01: return
    p=cl(p); cur=st if p>=0.5 else ('t' if ch else 'e')
    fill={'g':TG,'y':TY,'x':TX,'t':TE,'e':TE}[cur]; out={'t':(205,210,225),'e':(126,138,172)}.get(cur,fill)
    S_=2; n=s*S_; L=Image.new('RGBA',(n+8,n+8),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((4,4,4+n,4+n),radius=int(n*0.1),fill=fill+(255,),outline=out+(255,),width=max(2,int(n*0.035)))
    if ch: d.text((4+n/2,4+n/2),ch,font=font(max(8,int(n*0.56)),'Bold'),fill=WHITE,anchor='mm')
    L=L.resize((s+4,s+4),Image.LANCZOS); sy=abs(math.cos(math.pi*p)) if p<1 else 1.0
    if sy<0.999: L=L.resize((L.width,max(1,int(L.height*sy))),Image.BILINEAR)
    pa(im,L,int(cx-L.width/2),int(cy-L.height/2),al)
def trow(im,word,states,cx,cy,s,g,gap=None,ttype=None,tflip=None,al=1.0,shake=None,bob=0.0):
    """a row of tiles: word letters (' ' = empty), states per tile; ttype = time the letters are typed (staggered),
    tflip = flip time (one value staggered, or a list per tile); shake = time the row shakes (wrong)"""
    gap=int(s*0.1) if gap is None else gap; n=len(word); x0=cx-(n*s+(n-1)*gap)/2+s/2; dx=0
    if shake is not None and shake<=g<shake+0.45: dx=math.sin((g-shake)*60)*14*(1-(g-shake)/0.45)
    for i,ch in enumerate(word):
        c=ch.strip() if (ttype is None or g>=ttype+i*0.08) else ''
        if tflip is None: st,p=('t' if c else 'e'),1.0
        else: st,p=states[i],cl((g-(tflip[i] if isinstance(tflip,(list,tuple)) else tflip+i*0.14))/0.3)
        yy=cy+(math.sin(g*2.2+i*0.7)*bob)
        tile(im,x0+i*(s+gap)+dx,yy,s,c,st,p,al)
    LY.note('card','petak',(int(x0-s/2),int(cy-s/2),int(x0+(n-1)*(s+gap)+s/2),int(cy+s/2)),g)
def hearts(im,cx,cy,n,alive,u,g,t0=-9,step=0.12,cols=6,gap=None):
    """n heart icons (cols per row), the first `alive` red, the rest grey; each pops in at t0 + k*step"""
    gap=gap or int(u*2.6); rows=(n+cols-1)//cols; S_=2
    for k in range(n):
        if g<t0+k*step: continue
        p=eb((g-t0-k*step)/0.35); r,c_=divmod(k,cols); m=min(cols,n-r*cols)
        x=cx-(m-1)*gap/2+c_*gap; y=cy+r*gap*0.95
        L=Image.new('RGBA',(int(u*3)*S_,int(u*3)*S_),(0,0,0,0)); d=ImageDraw.Draw(L)
        icon(d,'heart',L.width//2,L.height//2,int(u*S_),(232,72,86) if k<alive else (96,100,112),(0,0,0))
        bt=(1+0.09*math.sin(g*6.5+k*0.9)) if (k<alive and p>=1) else 1.0   # the living hearts beat (anti-diam)
        L=L.resize((int(u*3*(0.6+0.4*cl(p,0,1.1))*bt),)*2,Image.LANCZOS); pa(im,L,int(x-L.width/2),int(y-L.height/2),cl(p*2.5))
def finger_at(im,px,py,g,t,lead=0.5):
    """the shared pointing hand (index finger at the left edge) tapping a canvas point at t, plus its tap cue"""
    dt=g-t
    if not (-lead<=dt<0.7): return
    if 0<=dt<0.1: cue(t,'tap')
    f=_finger_sprite(150); off=(1-eoe((dt+lead)/lead))*1.0 if dt<0 else eio3(dt/0.7)
    press=0.92 if 0<=dt<0.15 else 1.0
    if press<1: f=f.resize((int(f.width*press),int(f.height*press)),Image.BILINEAR)
    pa(im,f,int(px+off*110-f.width*FG_TIP),int(py+off*240+4),cl(1-off*1.2+0.2))
def panel(im,cx,y0,w,h,g,t0,al=1.0,rad=30):
    """glass panel that pops up from below at t0; returns (layer, x, y, alpha) for drawing inside, or None"""
    if g<t0: return None
    p=eb((g-t0)/0.45); L=glass(w,h,rad).copy(); return L,int(cx-w/2),int(y0+(1-cl(p))*80),cl(p*2.5)*al
def ctag(im,txt,cx,cy,g,t0,fill=YEL,tc=INK,sz=30):
    """tagpill() centred on (cx, cy)"""
    w=font(sz,'Bold').getlength(txt)+40; tagpill(im,txt,cx-w/2,cy-sz*0.85,g,t0,fill,tc,sz)
def flame(im,cx,cy,s,g,al=1.0,lit=True):
    """a small streak flame (drawn): orange outer, yellow inner, flickering; lit=False = grey ember"""
    if al<=0.01: return
    d=ImageDraw.Draw(im,'RGBA'); f=1+0.06*math.sin(g*19+cx)
    def drop(sc,col):
        h=s*sc*f; w=s*sc*0.62
        d.polygon([(cx,cy-h*0.62),(cx+w*0.5,cy+h*0.05),(cx+w*0.42,cy+h*0.28),(cx,cy+h*0.4),(cx-w*0.42,cy+h*0.28),(cx-w*0.5,cy+h*0.05)],fill=col+(int(255*al),))
    if lit: drop(1.0,(240,120,40)); drop(0.62,(255,214,80))
    else: drop(0.7,(96,100,112))
def hook_draw(im,g,t0):
    """frame 0 / loop-back: a four-tile row typing wrong guesses that flip grey and shake, a heart lost each time"""
    u=g if t0<=0 else g-t0; a=1.0 if t0<=0 else cl((g-t0)/0.3)
    G=[('KAKI','xyxx'),('SAPU','xxyx'),('MATA','yxxx'),('LAMA','xxxy'),('RAMU','xyxx'),('BUKU','xxxx')]
    k=min(int(u/0.9),5) if t0<=0 else int(u/0.9)%6; v=u-int(u/0.9)*0.9; w,stt=G[k]
    hearts(im,472,610,6,max(1,6-k) if t0<=0 else 6-k,34,g,-9,cols=6,gap=104)
    trow(im,w,stt,472,820,180,g,18,ttype=g-v,tflip=g-v+0.32,al=a,shake=g-v+0.62)
def win_card(im,g,t0,al=1.0):
    """the result card as the app shows it (ARB tujumanWinTitle / tujumanWinSubtitle), answer row from the share
    screenshot (NYAMAN, 1 guess), footer Pelajari / Bagikan / Latihan"""
    pp=panel(im,472,560,720,500,g,t0,al)
    if not pp: return None
    L,x,y,a=pp; d=ImageDraw.Draw(L)
    d.text((360,62),'Pas. Kata hari ini kebuka.',font=font(42,'Bold'),fill=WHITE,anchor='mm')
    for i,ch in enumerate('NYAMAN'):
        tile(L,360-(5*108)/2+i*108,186,98,ch,'g',cl((g-t0-0.15-i*0.08)/0.3))
    d.text((360,282),'Terbuka dalam 1 tebakan',font=font(32,'Bold'),fill=(190,200,225),anchor='mm')
    for k,(lab,kind) in enumerate((('Pelajari','book'),('Bagikan','share'),('Latihan','plus'))):
        bx=130+k*230; iy=372
        if kind=='share':
            for (p1,p2) in (((bx-16,iy),(bx+16,iy-16)),((bx-16,iy),(bx+16,iy+16))): d.line(p1+p2,fill=WHITE,width=5)
            for (qx,qy) in ((bx-16,iy),(bx+16,iy-16),(bx+16,iy+16)): d.ellipse((qx-8,qy-8,qx+8,qy+8),fill=WHITE)
        else: icon(d,kind,bx,iy,22,WHITE,(14,26,72))
        d.text((bx,432),lab,font=font(30,'Bold'),fill=WHITE,anchor='mm')
    LY.note('card','menang',(x,y,x+720,y+500),g); pa_sh(im,L,x,y,a)
    return x,y
def share_card(im,cx,cy,name,kind,g,t0,al=1.0):
    """a generic share target (no logos): wide glass row with a one-colour glyph and the target's name"""
    pp=panel(im,cx,cy-50,560,100,g,t0,al,24)
    if not pp: return
    L,x,y,a=pp; d=ImageDraw.Draw(L)
    d.rounded_rectangle((22,18,86,82),radius=16,fill=YEL); icon(d,kind,54,50,18,INK,YEL)
    d.text((110,50),name,font=_fit(name,40,420),fill=WHITE,anchor='lm'); LY.note('card','bagikan',(x,y,x+560,y+100),g); pa_sh(im,L,x,y,a)
def emoji_grid(im,cx,cy,s,g,al=1.0):
    """the shared result as the emoji text shows it (green, yellow, white squares): two rows of small squares"""
    if al<=0.01: return
    d=ImageDraw.Draw(im,'RGBA'); rows=['xyxgxg','gggggg']
    for r,row in enumerate(rows):
        for i,c in enumerate(row):
            x=cx-(6*s*1.15)/2+i*s*1.15; y=cy-s*0.6+r*s*1.15; col={'g':TG,'y':TY,'x':(232,232,236)}[c]
            d.rounded_rectangle((x,y,x+s,y+s),radius=max(2,int(s*0.15)),fill=col+(int(255*al),))

# ------------------------------------------------------------------ S0  0 - 7.1  SANTRI: kalah sama kata empat huruf! / Empat huruf aja kalah? Itu pasti Tujuman.
T_TUJ0=wt('tujuman')
def S0(g):
    im=bg4(g,'maroon')
    hook_draw(im,g,-1.0)
    kwords(im,[[('KALAH',-0.5),('SAMA',wt('sama'))],[('KATA',wt('kata')),('EMPAT',wt('empat')),('HURUF?',wt('huruf'))]],
           540,330,84,g,keys={'EMPAT','HURUF?'})
    if g>=T_TUJ0-0.05: ychip(im,'Tujuman',472,1010,g,T_TUJ0-0.05,60)
    return im
# ------------------------------------------------------------------ S1  7.1 - 13.55  Muridku sekalian, tujum itu artinya tebak. Tujuman, tebak kata Melayu Sambas tiap hari.
T_TUJUM=wt('tujum'); T_TEBAK=wt('tebak'); T_TUJ1=wt('tujuman',10); T_HARI=wt('hari',13)
def S1(g):
    ts=BND[1]; im=bg4(g,'plum')
    # L3: no headline, the word itself is the hero (comp_audit --sparse 1)
    if g<T_TUJ1-0.15:                            # match: the hook row grows to five tiles and spells TUJUM
        a=1-cl((g-T_TUJ1+0.4)/0.25)
        trow(im,'TUJUM','ggggg',472,700,150,g,14,ttype=T_TUJUM-0.1,tflip=T_TUJUM+0.3,al=a)
        if g>=T_TEBAK-0.05: kinetic(im,'= TEBAK',472,880,110,g,T_TEBAK-0.05,YEL,0.05)
    else:
        trow(im,'TUJUMAN','ggggggg',472,700,104,g,10,ttype=T_TUJ1-0.15,tflip=T_TUJ1+0.1)
        kwords(im,[[('tebak',wt('tebak',11)),('kata',wt('kata',11.5))],[('Melayu',wt('melayu')),('Sambas',wt('sambas'))]],472,830,66,g,
               keys={'Sambas'})
        if g>=T_HARI-0.1: ychip(im,'tiap hari',472,1040,g,T_HARI-0.1,52)
    return im
# ------------------------------------------------------------------ S2  13.55 - 17.13  Buka Eksplorasi, ketuk Permainan, lalu Tujuman.  (PIP, home_permainan.jpg)
HERO=ui('permainan','Permainan'); ROW=span(ui('permainan','Tujuman'),ui('permainan','Tebak kata Melayu Sambas hari ini'),(36,497,94,551),pad=4)
V_PERM=view_on('permainan',(294,470),zoom=1.1,frac=0.45,wide=True)
T_KETUK=wt('ketuk',14.5); T_PERM=wt('permainan'); T_TUJ2=wt('tujuman',16)
def S2(g):
    ts=BND[2]; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Buka Eksplorasi',62),(T_KETUK,'Ketuk Permainan',62),(T_TUJ2-0.2,'Lalu Tujuman',64)],540,HY,g)
    mphone(im,g,ts,sshot('permainan',V_PERM,(),[(T_TUJ2+0.15,tap_at('permainan','Tujuman'))],g))
    if g<T_TUJ2-0.1: mark(im,g,T_PERM,T_TUJ2-0.2,HERO,'box')
    else: mark(im,g,T_TUJ2,DUR,ROW,'box')
    loupe(im,'permainan',ROW,g,T_TUJ2+0.3,DUR,530,950,scale=1.9,maxw=660,src='phone')
    return im
# ------------------------------------------------------------------ S3  17.13 - 20.03  Baca petunjuk, isi petak, kirim tebakan.  (PIP, played.jpg)
DEF=ui('played','Definisi'); GRID=(18,386,572,516); KIRIM=ui('played','Kirim tebakan')
V_DEF=view_on('played',DEF,zoom=1.05,frac=0.2,wide=True); V_GRID=view_on('played',GRID,zoom=1.05,frac=0.4,wide=True)
V_PAD=view_on('played',KIRIM,zoom=1.05,frac=0.85,wide=True)
T_PET=wt('petunjuk'); T_ISI=wt('isi'); T_KIRIM=wt('kirim')
def S3(g):
    ts=BND[3]; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Baca petunjuk',62),(T_ISI-0.1,'Isi petak',64),(T_KIRIM-0.1,'Kirim tebakan',62)],540,HY,g)
    view=vk(g,[(ts,V_DEF),(T_ISI-0.35,V_DEF),(T_ISI,V_GRID),(T_KIRIM-0.35,V_GRID),(T_KIRIM,V_PAD),(DUR,V_PAD)])
    mphone(im,g,ts,sshot('played',view,(),[(T_KIRIM+0.35,LOC.centre(KIRIM))],g),slide=False)
    if g<T_ISI-0.2: mark(im,g,T_PET,T_ISI-0.2,DEF,'box')
    elif g<T_KIRIM-0.2: mark(im,g,T_ISI+0.05,T_KIRIM-0.2,GRID,'box')
    else: mark(im,g,T_KIRIM+0.05,DUR,KIRIM,'box')
    loupe(im,'played',DEF,g,T_PET+0.15,T_ISI-0.2,530,900,scale=1.5,maxw=660,src='phone')
    return im
# ------------------------------------------------------------------ S4  20.03 - 31.4  ARMAN: Gampang, Ketua! Pasti BUKA! / B hijau ... U dan A kuning ... K abu, nggak ada sama sekali.
T_BUKA=wt('buka',21); T_B=wt('b'); T_U=wt('u'); T_A=wt('a',25.9); T_K=wt('k'); T_ABU=wt('abu'); T_NGGAK=wt('nggak')
FLIP4=[T_B,T_U,T_K,T_A]
def S4(g):
    ts=BND[4]; im=bg4(g,'teal')
    hswap(im,[(ts+0.1,'Pasti BUKA?',64),(T_B,'Hijau: pas',66),(T_U,'Kuning: ada',66),(T_K,'Abu: nggak ada',64)],540,HY,g)
    trow(im,'BUKA','gyxy',472,720,180,g,18,ttype=T_BUKA-0.1,tflip=FLIP4,shake=T_NGGAK,bob=7)
    xs=[472-(3*198)/2+i*198 for i in range(4)]
    for i,(txt,fill,t) in enumerate((('pas',TG,T_B+0.3),('ada',TY,T_U+0.3),('nggak ada',(120,124,134),T_K+0.3),('ada',TY,T_A+0.3))):
        if g>=t: ctag(im,txt,xs[i],875,g,t,fill,WHITE if i!=1 and i!=3 else INK,32)
    d=ImageDraw.Draw(im,'RGBA')
    for t in FLIP4:                              # a soft glow under the tile that just turned
        if t<=g<t+0.6:
            i=FLIP4.index(t); r=int(120+60*(g-t)); a_=int(70*(1-(g-t)/0.6))
            d.ellipse((xs[i]-r,720-r,xs[i]+r,720+r),outline=YEL+(a_,),width=6)
    if wt('gampang')<=g<T_B:                     # Arman's guess: a spotlight sweeps over the typed row (anti-diam)
        sx=472+math.sin((g-wt('gampang'))*2.4)*300; d.rounded_rectangle((sx-100,620,sx+100,820),radius=24,outline=YEL+(150,),width=6)
    done=[t for t in FLIP4 if g>=t]
    if done and g<T_NGGAK:                       # the tile being explained keeps a breathing frame
        i=FLIP4.index(max(done)); w_=100+8*math.sin(g*6); d.rounded_rectangle((xs[i]-w_,720-w_,xs[i]+w_,720+w_),radius=22,outline=WHITE+(200,),width=5)
    if g>=T_NGGAK:                               # K is not in the word at all: a red cross is stamped on it
        q=eb((g-T_NGGAK)/0.3); r=int(70*cl(q,0,1.2)); kx=xs[2]
        for sg in (-1,1): d.line((kx-r,720-r*sg,kx+r,720+r*sg),fill=RED2+(235,),width=16)
    if g>=wt('sekali'): sticker(im,'zonk!',kx+110,575,g,wt('sekali'),10,RED2,WHITE,46,sfx=False)
    say(im,'Gampang, Ketua! Pasti BUKA!',g,wt('gampang'),T_BUKA+0.4,w=440)
    return im
# ------------------------------------------------------------------ S5  31.4 - 37.2  Jawabannya ternyata BATU. / ARMAN: Batu? Kepalaku yang batu!
T_JAW=wt('jawabannya'); T_BATU=wt('batu'); T_KEP=wt('kepala')
def S5(g):
    ts=BND[5]; im=bg4(g,'maroon')
    hswap(im,[(ts+0.1,'Jawabannya...',64),(T_BATU,'BATU!',76)],540,HY,g)
    ra=1-cl((g-T_KEP+0.1)/0.2)+cl((g-36.45)/0.3)   # the rows step aside while Arman's head fills the frame
    trow(im,'BUKA','gyxy',472,600,96,g,10,al=min(1,ra))       # match: Arman's guess shrinks up, the answer lands below
    trow(im,'BATU','gggg',472,800,170,g,18,ttype=T_JAW+0.3,tflip=T_BATU,al=min(1,ra),bob=7)
    if T_BATU+0.3<=g<T_KEP and ra>0.5: burst(im,472,800,g,T_BATU+0.3,14,330)
    if g>=T_KEP-0.05:
        closeup(im,'arman','laugh',g,T_KEP-0.05,36.55,472,820,600)
        if g<36.55:                              # a cartoon pebble bounces on his own head (the joke is on himself)
            v=(g-T_KEP)*3.2; y=548-abs(math.sin(v*math.pi))*40; d=ImageDraw.Draw(im,'RGBA')
            d.polygon([(548,y-22),(582,y-30),(606,y-6),(596,y+20),(560,y+24),(540,y+4)],fill=(150,150,156,255),outline=(24,19,18,255))
    return im
# ------------------------------------------------------------------ S6  37.2 - 42.33  Kamu punya enam nyawa. Salah ketik jadi kata di luar kamus? Nyawa aman.
T_KAMU=wt('kamu',37); T_ENAM=wt('enam'); T_SALAH=wt('salah'); T_KAMUS=wt('kamus'); T_AMAN=wt('aman')
def S6(g):
    ts=BND[6]; im=bg4(g,'navy')
    # no headline (layout variety): each panel carries its own title
    pp=panel(im,264,560,400,460,g,ts-0.15)       # left: six lives, a real wrong guess costs one
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L); d.text((200,54),'Enam nyawa',font=font(40,'Bold'),fill=WHITE,anchor='mm'); pa_sh(im,L,x,y,a)
        hearts(im,264,y+180,6,6 if g<T_ENAM+0.9 else 5,40,g,T_KAMU,0.13,cols=3,gap=118)
        if g>=T_ENAM+0.9: label(im,'tebakan salah: -1',264,y+400,g,T_ENAM+0.9,'c',30,(232,72,86),WHITE)
    pp=panel(im,680,560,400,460,g,T_SALAH-0.2)   # right: a typo outside the dictionary costs nothing
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L); d.text((200,54),'Salah ketik?',font=font(40,'Bold'),fill=WHITE,anchor='mm')
        if g>=T_KAMUS-0.05:
            for i,ln in enumerate(('Kata belum ada','di kamus')): d.text((200,232+i*40),ln,font=font(30,'Bold'),fill=(200,208,230),anchor='mm')
        pa_sh(im,L,x,y,a)
        trow(im,'BTAU','tttt',680,y+148,80,g,8,ttype=T_SALAH,shake=T_KAMUS-0.05)
        if g>=T_AMAN-0.1:
            L2=Image.new('RGBA',(240,200),(0,0,0,0)); d2=ImageDraw.Draw(L2)
            icon(d2,'heart',96,100,48,(232,72,86),(0,0,0)); icon(d2,'shield',168,122,30,YEL,(0,0,0))
            p=eb((g-T_AMAN+0.1)/0.35); pa(im,L2,int(680-120),int(y+372-100+(1-cl(p))*30),cl(p*2.5))
    if g>=T_AMAN-0.05: ychip(im,'Nyawa aman!',472,1046,g,T_AMAN-0.05,44)
    return im
# ------------------------------------------------------------------ S7  42.33 - 46.5  BAIM: Nyontek jawaban Napi aja, Ketua! / INAMA SYUDUDU! (ooh)
T_NYON=wt('nyontek'); T_INAMA=wt('inama'); T_OOH=45.85
def S7(g):
    ts=BND[7]; im=bg4(g,'maroon')
    if g<T_INAMA: hswap(im,[(ts+0.1,'Nyontek?',66)],540,HY,g)
    else: bigchip(im,'INAMA SYUDUDU!',HY+10,g,T_INAMA,78)
    turn=eio3((g-T_INAMA-0.15)/0.45)             # Napi's phone turns away on INAMA
    L=PR.get('smartphone',230); sx=max(0.04,abs(math.cos(turn*math.pi*0.5)))
    L2=L.resize((max(2,int(L.width*sx)),L.height),Image.BILINEAR); cx,cy=700,740
    pa_sh(im,L2,int(cx-L2.width/2),int(cy-L2.height/2+(1-cl((g-ts+0.15)/0.4))*60),cl((g-ts+0.15)/0.3))
    if turn<0.5: trow(im,'??????','eeeeee',cx,cy-40,int(28*sx) if sx>0.3 else 2,g,4,al=cl((g-ts)/0.3)*(1 if sx>0.3 else 0))
    label(im,'HP Napi',cx,cy+260,g,ts+0.1,'c',30,WHITE,INK)
    if T_NYON<=g<T_INAMA: dotted(im,(330,930),(600,760),g,T_NYON+0.2,0.4)
    if T_NYON+0.4<=g<T_INAMA+0.2: sticker(im,'ngintip',430,640,g,T_NYON+0.5,-8,YEL,INK,46,t_out=T_INAMA)
    if g>=T_INAMA: crowd(im,g,[T_OOH],1000)
    say(im,'Nyontek jawaban Napi aja, Ketua!',g,T_NYON,wt('ketua',43.5,end=True),w=440)
    return im
# ------------------------------------------------------------------ S8  46.5 - 50.8  Kata harian tiap orang bisa beda. Contekanmu belum tentu cocok!
T_BEDA=wt('beda'); T_CONT=wt('contekanmu'); T_COCOK=wt('cocok')
def S8(g):
    ts=BND[8]; im=bg4(g,'maroon')
    # no headline (layout variety): the two phones and the toast tell it
    for (cx,nm,n,s_,gp,t) in ((264,'HP Baim',5,44,5,ts-0.15),(680,'HP Napi',7,31,4,ts)):
        if g<t: continue
        p=eb((g-t)/0.45); L=PR.get('smartphone',300); cy=790+(1-cl(p))*60+math.sin(g*2.6+cx*0.01)*10   # floating (anti-diam)
        pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2),cl(p*2.5))
        label(im,nm,cx,cy-190,g,t+0.1,'c',32,YEL,INK)
        if nm=='HP Napi' or g<T_CONT+0.5:
            trow(im,' '*n,'e'*n,cx,cy-60,s_,g,gp)
        else:                                    # the copied seven letters do not fit Baim's five tiles
            trow(im,'NYONT','ttttt',cx,cy-60,s_,g,gp,shake=T_COCOK-0.1)
            if g>=T_COCOK-0.1:
                d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle((cx-128,cy-90,cx+128,cy-30),radius=8,outline=RED2+(255,),width=5)
        if g>=T_BEDA-0.3: ctag(im,'%d huruf'%n,cx,cy+50,g,T_BEDA-0.3+(0 if n==5 else 0.15),WHITE,INK,34)
    if g>=wt('beda')-0.05 and g<T_CONT: ychip(im,'beda!',472,1046,g,wt('beda')-0.05,44)
    if T_CONT<=g<T_CONT+0.6:                     # letters fly from Napi's phone to Baim's
        v=eio3((g-T_CONT)/0.6)
        for i in range(7): tile(im,680-105+i*35+(264-680)*v,730-math.sin(v*math.pi)*140,31,'?','t',1.0,1-cl((v-0.85)*6))
    if g>=T_COCOK-0.1:
        pp=panel(im,472,1040,560,90,g,T_COCOK-0.1)
        L,x,y,a=pp; d=ImageDraw.Draw(L); icon(d,'cross',46,45,15,RED2,(14,26,72))
        d.text((296,45),'Panjang huruf tidak cocok',font=font(34,'Bold'),fill=WHITE,anchor='mm'); LY.note('card','toast',(x,y,x+560,y+90),g); pa_sh(im,L,x,y,a)
    return im
# ------------------------------------------------------------------ S9  50.8 - 54.08  Kebuka? Ketuk Pelajari, artinya langsung muncul.
T_KEB=wt('kebuka'); T_PEL=wt('pelajari'); T_MUN=wt('artinya',52)
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Kebuka!',68),(T_PEL-0.2,'Ketuk Pelajari',62),(T_MUN,'Artinya muncul',62)],540,HY,g)
    sl=eio3((g-T_PEL-0.35)/0.45)                 # after the tap the result card slides out, the word page slides in
    if sl<1:
        r=win_card(im,g,ts-0.1,1.0)
        if r and sl>0: im.paste(bg4(g,'navy').crop((0,540,1080,1140)),(0,540),Image.new('L',(1080,600),int(255*sl)))
        if g<T_PEL+0.4: finger_at(im,472-230,560+372,g,T_PEL+0.1)
    if sl>0:
        pp=panel(im,472,560,720,500,g,T_PEL+0.35)
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        icon(d,'book',60,62,22,YEL,(14,26,72)); d.text((104,62),'Kamus',font=font(30,'Bold'),fill=(190,200,225),anchor='lm')
        d.text((40,150),'nyaman',font=font(76,'Bold'),fill=WHITE,anchor='lm')
        d.text((40,236),'Arti',font=font(30,'Bold'),fill=YEL,anchor='lm')
        for k,wd in enumerate((560,600,420,520)):  # the meaning lines fill in (no made-up text: shape only)
            u=cl((g-T_MUN-k*0.18)/0.4); yy=290+k*54
            d.rounded_rectangle((40,yy,40+int(wd*u),yy+34),radius=17,fill=(130,145,190) if k<3 else (90,104,150))
        LY.note('card','kata',(x,y,x+720,y+500),g); pa_sh(im,L,x,y,a)
    return im
# ------------------------------------------------------------------ S10 54.08 - 59.18  Menang tiap hari, streak-mu naik. Sehari satu kata, lama-lama makin fasih.
T_MEN=wt('menang'); T_STR=wt('streakmu'); T_SEH=wt('sehari'); T_FAS=wt('fasih')
def S10(g):
    ts=BND[10]; im=bg4(g,'teal')
    # no headline (layout variety): the streak counter is the title
    days=['Sen','Sel','Rab','Kam','Jum','Sab','Min']; lit=0; d=ImageDraw.Draw(im,'RGBA')
    for k,dn in enumerate(days):
        x=472-(6*112)/2+k*112; t=T_MEN+k*0.24
        if g<ts-0.1+k*0.05: continue
        on=g>=t; d.ellipse((x-50,745-50,x+50,745+50),fill=((60,46,40,235) if on else (18,30,60,220)),outline=((240,150,60,255) if on else (82,96,140,255)),width=5)
        if on: flame(im,x,753,72,g); lit+=1
        d.text((x,825),dn,font=font(28,'Bold'),fill=WHITE,anchor='mm')
    htxt(im,'Streak: %d hari'%max(1,lit),472,566,66,g,ts-0.05,YEL if g>=T_STR else WHITE)
    if g>=T_SEH-0.1:                             # one word a day goes into the book
        prop(im,'calendar',300,945,170,g,T_SEH-0.1,bob=False)
        L=Image.new('RGBA',(260,260),(0,0,0,0)); dd=ImageDraw.Draw(L); icon(dd,'book',130,130,74,YEL,(0,0,0))
        p=eb((g-T_SEH)/0.4); pa(im,L,int(650-130),int(945-130+(1-cl(p))*40),cl(p*2.5))
        for k in range(6):
            t=T_SEH+0.3+k*0.38; v=eio3((g-t)/0.5)
            if 0<v<1: tile(im,300+(650-300)*v,915-math.sin(v*math.pi)*45,52,'ABCKMS'[k],'g',1.0,1-cl((v-0.85)*6))
    if g>=wt('lama')-0.05: ychip(im,'makin fasih',472,1046,g,wt('lama')-0.05,44)
    return im
# ------------------------------------------------------------------ S11 59.18 - 62.2  BETUL APA BETUL? -> BETULLL!
def S11(g):
    ts=BND[11]; im=bg4(g,'navy')
    betul(im,g,wt('betul',59),BETUL_T)
    return im
# ------------------------------------------------------------------ S12 62.2 - 66.13  Pamerkan kotak hijaumu ke Linimasa, Jinye, atau grup keluarga.  (PIP, win.jpg, names blurred)
POST=ui('win','Menyelesaikan Tujuman harian dalam',nth=0); GRIDW=(150,606,438,662)
V_POST=view_on('win',(294,470),zoom=1.0,frac=0.5,wide=True)
T_PAM=wt('pamerkan'); T_LINI=wt('linimasa'); T_JIN=wt('jinye'); T_GRUP=wt('grup')
def S12(g):
    ts=BND[12]; im=bg4(g,'plum')
    hswap(im,[(ts+0.1,'Pamerkan kotak hijaumu',56),(T_LINI-0.3,'Bagikan kemenanganmu',56)],540,HY,g)
    a=1-cl((g-T_LINI+0.25)/0.3)
    if a>0:
        mphone(im,g,ts,sshot('win',V_POST,(),(),g),slide=False)
        if a<1: im.paste(bg4(g,'plum').crop((0,540,1080,1140)),(0,540),Image.new('L',(1080,600),int(255*(1-a))))
        else:
            mark(im,g,T_PAM+0.1,wt('kotak')-0.05,POST,'box')    # 'Pamerkan': the post line (OCR-checked)
            # 'kotak hijaumu': the answer grid, enlarged; tiles are white on green, OCR cannot read them, so no leader
            # line (src=None keeps it out of the marker check); rect confirmed by eye on win.jpg: x 159-429, y 615-653
            loupe(im,'win',GRIDW,g,wt('kotak'),T_LINI-0.3,510,1010,scale=2.2,maxw=660)
    if g>=T_LINI-0.25:                           # the emoji result flies to three generic targets (no logos)
        emoji_grid(im,500,630,58,g,cl((g-T_LINI+0.25)/0.3))
        for (nm,kind,t,y) in (('Linimasa','house',T_LINI,800),('Jinye','chat',T_JIN,920),('grup keluarga','person',T_GRUP,1040)):
            if g>=t-0.35:
                v=eio3((g-t+0.35)/0.35)
                if v<1: emoji_grid(im,int(472+(300-472)*v),int(650+(y-650)*v),16,g)
                share_card(im,500,y,nm,kind,g,t)
    return im
# ------------------------------------------------------------------ S13 66.13 - 73.65  NAPI: Kalah sekali, streak-ku balik nol! / Tenang, besok ada kata baru. Masih penasaran? Main Latihan sepuasnya.
T_NOL=wt('nol'); T_TEN=wt('tenang'); T_BESOK=wt('besok'); T_BARU=wt('baru',70); T_MASIH=wt('masih'); T_LAT=wt('latihan',72)
def S13(g):
    ts=BND[13]; im=bg4(g,'maroon')
    hswap(im,[(ts+0.1,'Kalah sekali?',64),(T_NOL-0.1,'Streak balik nol',62),(T_TEN,'Besok kata baru',62),(T_MASIH-0.05,'Latihan sepuasnya',60)],540,HY,g)
    if g<T_TEN:                                  # the streak flame of seven days goes out
        lit=g<T_NOL; flame(im,700,720,150,g,1.0,lit)
        d=ImageDraw.Draw(im,'RGBA'); d.text((700,850),'7' if lit else '0',font=font(110,'Bold'),fill=(YEL if lit else (170,176,190))+(255,),anchor='mm')
        if not lit:
            for k in range(4):                   # smoke puffs
                v=(g-T_NOL)*0.9+k*0.25; v=v%1.0; d.ellipse((700-24+k*8,640-v*180-24,700+24+k*8,640-v*180+24),fill=(200,204,214,int(150*(1-v))))
        if g>=T_NOL-0.05: closeup(im,'napi','shock',g,T_NOL-0.05,T_TEN-0.1,430,820,600)
        say(im,'Kalah sekali, streak-ku balik nol!',g,wt('kalah',66),T_NOL-0.1,w=440)
    elif g<T_MASIH-0.1:                          # tomorrow: a fresh puzzle
        prop(im,'calendar',472,700,260,g,T_TEN,bob=True)
        if g>=T_BESOK: ctag(im,'besok',472,870,g,T_BESOK,YEL,INK,40)
        trow(im,'     ','eeeee',472,990,96,g,12,al=cl((g-T_BESOK-0.2)/0.3))
        if g>=T_BARU: burst(im,472,990,g,T_BARU,14,260)
    else:                                        # practice: random words, no limit, the streak untouched
        ychip(im,'Latihan',472,640,g,T_MASIH,70)
        d=ImageDraw.Draw(im,'RGBA')
        for sgn in (-1,1): d.ellipse((472+sgn*70-66,790-46,472+sgn*70+66,790+46),outline=YEL+(255,),width=14)
        rr=random.Random(int(g*3)); w=''.join(rr.choice('ABDEGIKLMNRSTU') for _ in range(5))
        trow(im,w,''.join(rr.choice('gyx') for _ in range(5)),472,990,96,g,12,tflip=int(g*3)/3.0,al=cl((g-T_LAT+0.3)/0.3))
    return im
# ------------------------------------------------------------------ S14 73.65 - end  KEPROK ATUH! -> CTA (Permainan > Tujuman) + adu angka tebakan; loops to the hook row
CTA=dict(screen=lambda: sshot('played',(294,150,1.0)),confetti_t=wt('keprok'),title='Tebak kata hari ini',
         title_t=wt('tebak',75.5),chip='Permainan > Tujuman',chip_t=wt('hari',76.3),
         comment=(wt('kamu',77),wt('tulis',79),'Kebuka di tebakan','ke berapa?'),loop=dict(draw=hook_draw))
def S14(g): return keprok(g,BND[14],wt('keprok'))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14]

TRANS={1:'match',2:'sweep',3:'stack',4:'whip',5:'zoom',6:'cut',7:'sweep',8:'match',9:'glitch',10:'whip',11:'cut',12:'match',13:'zoom',14:'cut'}
SFX=[
    [wt('huruf')+0.05,'impact',-8],                        # hook keyword lands
    [3.35,'boing',-4],                                     # "Empat huruf aja kalah?" (joke)
    [T_TUJUM+0.3,'chime',-2],                              # TUJUM
    [T_TEBAK,'pop',-4],
    [T_B,'pop',-6],[T_U,'pop',-6],[T_A,'pop',-7],[T_K,'scratch',-6],   # the tiles turn
    [T_BATU,'success',-3],                                 # BATU
    [T_KEP+0.25,'boing',-3],                               # pebble on Arman's head (joke)
    [36.65,'crowd_laugh',-6],                              # penonton tertawa
    [T_ENAM+0.9,'blip',-8],                                # a life lost
    [T_AMAN,'chime',-6],                                   # nyawa aman
    [T_INAMA,'chime',0],                                   # INAMA SYUDUDU!
    [T_OOH,'crowd_ooh',0],                                 # penonton: Ooooh!
    [T_COCOK-0.1,'scratch',-4],                            # contekan nggak cocok (joke)
    [T_KEB,'success',-2],                                  # kebuka
    [T_STR,'sparkle',-6],
    [BETUL_T,'crowd_betul',0],                             # penonton: BETULLL!
    [T_LINI-0.4,'whoosh',-6],
    [T_NOL,'boing',-3],                                    # streak nol (joke)
    [T_BARU,'sparkle',-6],
    [wt('keprok')-0.05,'claps',0],                         # KEPROK ATUH!
    [wt('keprok')+0.2,'crowd_cheer',0],
    [CTA_T+0.35,'swell',0],
]
COVER=dict(title=['Kalah sama kata','empat huruf?'],chip='main Tujuman',bg='maroon',
           screen=lambda: sshot('played',(294,150,1.0)),pose='gufron_point',t=9.9)

kit(globals(), 'scene_main')
