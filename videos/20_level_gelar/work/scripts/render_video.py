"""Episode 20_level_gelar: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/20_level_gelar/:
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
# Narration = ONE ElevenLabs take with four voices (input/asli/...mp3, 77.8 s) -> input/ElevenLabs_20_jeda.wav
# (+0.8 s after "pensiun duluan" for the laugh, +0.3 s before and +0.7 s after MAQOLI INA, +0.5 s after KEPROK; BETUL
# already had 2.1 s). tighten.py skipped (it would only cut those pauses). asr.json: Whisper digits spelled out as the
# script says them, "Makoliina" -> MAQOLI INA!, "strikmu" -> streak-mu (asr_whisper.json = Whisper as it was).
# speakers.py: Napi lines 1, 3, 26; Arman 7; Baim 15. Screens: four screenshots (work/roles.json), no recording; photo,
# names and the other user's name are burned blurred (privacy.py burn). Drawn pieces use the app's ARB text.
BG_GRID='lines'
# mood per scene: 0 plum, 1 maroon, 2 navy, 3 teal, 4 maroon, 5 teal, 6 plum, 7 navy, 8 maroon, 9 teal, 10 navy,
# 11 teal, 12 plum, 13 sun.  layout: 0 L1 poster, 1 L5 (close-up) on L3, 2 L6, 3 L3, 4 L4, 5 L2, 6 L1, 7 L6, 8 L4,
# 9 L2, 10 L3, 11 L6, 12 L4, 13 L1 (CTA). 3, 4, 5, 9, 12 have no headline (layout variety, audit C).
CTA_T=72.6                       # iris into the closing card: the pause before "Ayo, naikkan gelarmu"
SUN={13}
PIP={2,5,11}
BETUL_T=61.0                     # the crowd answers in the 2.1 s after "BETUL?"
HOLD=[]
MUSIC_DIP=[(11.25,12.35),(35.3,37.9),(60.8,62.6),(72.15,72.9)]   # laugh, MAQOLI + wow, BETULLL, KEPROK
SFX_MAX_PM=38
CAP_KEEP=[1.0,10.5]              # Napi's hook line (poster) and his punchline under the close-up keep their caption
DUO=[(-0.5,4.6),(8.3,10.0),(23.4,26.0),(44.6,46.5)]   # Napi, Napi (leaves for his close-up), Arman, Baim
READ=[(16.95,17.7),(18.5,19.8),(66.0,67.4)]
CROWD_FRONT=[('baim',0),('napi',1),('santri',0),('arman',1)]
CROWD_BACK=[('rino',0),('enggar',1),('ibnul',1)]
CUES=mk_cues([(0.0,'gufron_arms',1),(4.7,'gufron_open',0),(6.6,'gufron_point',0),(8.3,'gufron_arms',1),(10.1,'gufron_arms',0),
    (12.5,'gufron_open',0),(14.7,'gufron_point',0),(16.2,'gufron_open',0),(17.7,'gufron_point',0),(20.0,'gufron_open',0),
    (21.6,'gufron_point',0),(23.4,'gufron_arms',1),(26.1,'gufron_open',0),(27.9,'gufron_point',0),(30.8,'gufron_open',0),
    (32.7,'gufron_point',0),(35.7,'gufron_open',0),(38.0,'gufron_point',0),(40.2,'gufron_open',0),(42.0,'gufron_point',0),
    (44.6,'gufron_arms',1),(46.6,'gufron_open',0),(49.3,'gufron_point',0),(51.4,'gufron_think',0),(53.0,'gufron_open',0),
    (54.9,'gufron_point',0),(57.8,'gufron_open',0),(59.6,'gufron_point',0),(62.8,'gufron_open',0),(65.9,'gufron_point',0),
    (68.2,'gufron_open',0),(70.1,'gufron_point',0)])
LCUES=mk_cues([(0.0,'napi_think',1),(8.3,'napi_open',1),(23.4,'arman_point',1),(44.6,'baim_think',1)])
REACT=[(5.4,'laugh'),(11.4,'laugh'),(26.2,'laugh'),(29.8,'sparkle'),(35.85,'jump'),(41.2,'sparkle'),(47.3,'sparkle'),
       (54.1,'laugh'),(57.0,'sparkle'),(63.9,'sparkle'),(68.6,'jump'),(71.2,'jump')]
LREACT=[(0.3,'confused'),(3.8,'shock'),(8.7,'shock'),(24.2,'sparkle'),(45.0,'shock')]
PUNCH=[(6.7,0.04),(14.8,0.03),(26.2,0.035),(35.8,0.045),(42.0,0.03),(54.04,0.04),(60.2,0.035),(66.3,0.03)]   # >= 6 s apart

# ------------------------------------------------------------------ 20: pieces
TITLES=['Peninjau','Pencatat','Penyumbang','Pengumpul','Penggiat','Penjaga Jejak','Penghubung','Pewaris','Penjaga Warisan',
        'Sesepuh','Tetua','Pengayom','Pelestari','Empu','Legenda']   # leveling.ts TITLE_CODES / ARB levelingTitle*
LIFT=(36,58,128,236)             # drawn panels a touch lighter than the app so comp_audit reads them as content (note 16)
SX0,SY0,SX1,SY1=100,1110,880,650 # the staircase of 15 levels (hook, loop-back)
def stairs(im,g,t0,al=1.0,glow_t=None):
    """15 steps rising from bottom-left to top-right, each popping up at t0 + k*0.05 (frame 0 is mid-build); a light
    runs up the steps again and again (anti-diam); the top step is gold (Legenda)"""
    if al<=0.01: return
    sw=(SX1-SX0)/15; sh=(SY0-SY1)/15; d=ImageDraw.Draw(im,'RGBA'); run=((g-t0)*0.9)%1.4
    for k in range(15):
        p=eb((g-t0-k*0.05)/0.35)
        if p<=0: continue
        top=SY0-(k+1)*sh*cl(p,0,1.08); x=SX0+k*sw; v=k/14
        col=(int(70+(214-70)*v**2),int(52+(168-52)*v**2),int(120+(46-120)*v**2))
        lit=max(0.0,1-abs(run*15-k)/1.6)
        col=tuple(min(255,int(c+(255-c)*0.45*lit)) for c in col)
        d.rectangle((x,top,x+sw-3,SY0),fill=col+(int(235*al),))
        d.rectangle((x,top,x+sw-3,top+7),fill=(255,236,170,int(230*al)) if k==14 else (190,180,240,int(200*al)))
    LY.note('card','tangga',(SX0,SY1,SX1,SY0),g)
def hook_draw(im,g,t0):
    """frame 0 / loop-back: the staircase, a 'you' disc on step 1 (Peninjau), a glowing star over the top (Legenda)"""
    stairs(im,g,t0)
    sw=(SX1-SX0)/15; sh=(SY0-SY1)/15
    disc(im,int(SX0+sw/2),int(SY0-sh-46),40,g,t0+0.1,'person',bob=True)
    if g>=t0+0.4:
        L=Image.new('RGBA',(180,180),(0,0,0,0)); icon(ImageDraw.Draw(L),'star',90,90,46,YEL,(0,0,0))
        s=1+0.08*math.sin(g*5); L=L.resize((int(180*s),)*2,Image.LANCZOS)
        pa(im,L,int(SX1-sw/2-L.width/2),int(SY1-58-L.height/2),cl((g-t0-0.4)/0.3))
def numtxt(im,txt,cx,cy,sz,g,t0,col=YEL,shake=None):
    """a big number that drops in with overshoot; shake = time it trembles (shock)"""
    if g<t0: return
    p=eb((g-t0)/0.45); dx=0
    if shake is not None and g>=shake: dx=math.sin((g-shake)*48)*10*max(0.25,1-(g-shake)/0.8)
    f=font(max(8,int(sz*(0.6+0.4*cl(p,0,1.1)))),'Bold'); d=ImageDraw.Draw(im)
    d.text((cx+dx,cy-(1-cl(p))*60),txt,font=f,fill=col,anchor='mm')
    w=f.getlength(txt); LY.note('text',txt,(cx-w/2,cy-sz*0.6,cx+w/2,cy+sz*0.6),g)
def picbox(im,rect,ks,box,g,t0,t1):
    """highlight on a picwin() picture (source rect from ui(), mapped with pic_pt), cut to the window, out at t1"""
    if not (t0<=g<=t1+0.2): return
    a=cl((g-t0)/0.2)*(1-cl((g-t1)/0.2)); (x0,y0),(x1,y1)=pic_pt(rect[:2],ks,box,g),pic_pt(rect[2:],ks,box,g)
    x0,y0,x1,y1=max(x0-8,box[0]+4),max(y0-6,box[1]+4),min(x1+8,box[2]-4),min(y1+6,box[3]-4)
    if x1>x0 and y1>y0: ImageDraw.Draw(im,'RGBA').rounded_rectangle((x0,y0,x1,y1),radius=12,outline=YEL+(int(255*a),),width=6)
def pcard(im,cy,kind,lab,pts,g,t0,t_pts,glow=0.0):
    """a points card (S5): icon disc, label, '+N' that pops in on its spoken number with a coin jumping off it"""
    if g<t0: return
    p=eoe((g-t0)/0.4); L=glass(660,160,28,LIFT).copy(); d=ImageDraw.Draw(L)
    if glow>0: d.rounded_rectangle((3,3,656,156),radius=28,outline=YEL+(int(255*glow),),width=6)
    d.ellipse((24,24,136,136),fill=YEL); icon(d,kind,80,80,30,INK,YEL)
    d.text((166,80),lab,font=font(50,'Bold'),fill=WHITE,anchor='lm')
    if g>=t_pts:
        q=eb((g-t_pts)/0.45); f=font(max(8,int(80*(0.5+0.5*cl(q,0,1.12)))),'Bold')
        d.text((630,80),pts,font=f,fill=YEL,anchor='rm')
    x=int(550-330+(1-p)*420); pa_sh(im,L,x,int(cy-80),cl(p*2.5)); LY.note('card',lab,(550-330,cy-80,550+330,cy+80),g)
    if t_pts<=g<t_pts+0.7:                       # the coin flies up off the number
        u=(g-t_pts)/0.7; dd=ImageDraw.Draw(im,'RGBA'); cx=550+250; yy=cy-30-u*150
        dd.ellipse((cx-22,yy-22,cx+22,yy+22),fill=(255,214,70,int(255*(1-u))),outline=(160,110,10,int(255*(1-u))),width=4)
def medal(d,cx,cy,r):
    """a drawn medal: two ribbon tails and a gold disc with a star"""
    d.polygon([(cx-r*0.55,cy-r*1.9),(cx-r*0.05,cy-r*1.9),(cx+r*0.25,cy-r*0.6),(cx-r*0.25,cy-r*0.6)],fill=(66,120,220))
    d.polygon([(cx+r*0.55,cy-r*1.9),(cx+r*0.05,cy-r*1.9),(cx-r*0.25,cy-r*0.6),(cx+r*0.25,cy-r*0.6)],fill=(220,70,62))
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(232,180,50),outline=(140,96,16),width=max(2,int(r*0.1)))
    icon(d,'star',cx,cy,int(r*0.55),(255,236,160),(232,180,50))

# ------------------------------------------------------------------ S0  0 - 8.45  NAPI: Ketua, gelarku masih Peninjau. Kapan jadi Legenda? / Legenda? Sembilan puluh ribu poin, Napi.
T_LEG=wt('legenda'); T_90=wt('sembilan')
def S0(g):
    im=bg4(g,'plum')
    hook_draw(im,g,-0.45)
    kwords(im,[[('MASIH',-0.5),('PENINJAU',wt('peninjau'))],[('KAPAN',wt('kapan')),('LEGENDA?',T_LEG)]],540,330,84,g,
           keys={'PENINJAU','LEGENDA?'})
    if g>=wt('peninjau')-0.1: ctag(im,'Peninjau',190,945,g,wt('peninjau')-0.1,WHITE,INK,32)
    if g>=T_LEG: ctag(im,'Legenda',690,612,g,T_LEG,YEL,INK,34); burst(im,int(SX1-26),int(SY1-58),g,T_LEG,12,180)
    numtxt(im,'90.000',330,690,124,g,T_90-0.05)
    if g>=wt('poin')-0.05: htxt(im,'poin',330,790,48,g,wt('poin')-0.05,WHITE)
    return im
# ------------------------------------------------------------------ S1  8.45 - 12.4  NAPI: Sembilan puluh ribu? Aku pensiun duluan!  (laugh)
T_AKU=wt('aku'); T_DUL=wt('duluan'); T_LAUGH=11.35
def S1(g):
    ts=BND[1]; im=bg4(g,'maroon')
    # L3 hero number, then L5 close-up (1.2 s); match: the hook's 90.000 grows into the centre
    v=eio3((g-ts)/0.35); a=1-cl((g-T_AKU+0.15)/0.2)
    if a>0:
        sz=int(124+(170-124)*v); cx=330+(472-330)*v; cy=690+(720-690)*v
        im2=im.copy(); numtxt(im2,'90.000',cx,cy,sz,g,-9,YEL,shake=wt('sembilan',8.5)); im=Image.blend(im,im2,a)
        if g>=wt('ribu',9)+0.1: sticker(im,'?!',800,600,g,wt('ribu',9)+0.1,10,WHITE,INK,64,t_out=T_AKU-0.1)
        if g>=wt('sembilan',8.5): htxt(im,'poin?!',472,850,56,g,wt('sembilan',8.5),WHITE)
    if g>=T_AKU-0.05: closeup(im,'napi','shock',g,T_AKU-0.05,T_AKU+1.15,472,820,600)
    if g>=T_DUL-0.05: sticker(im,'pensiun duluan!',472,600,g,T_DUL-0.05,-6,YEL,INK,56)
    if g>=T_LAUGH-0.1: crowd(im,g,[T_LAUGH,T_LAUGH+0.5],1000)
    return im
# ------------------------------------------------------------------ S2  12.4 - 19.85  Buka Profil, ketuk foto profilmu. Di sampul ada Level, ketuk untuk lihat gelar dan poinmu.  (PIP)
SELF_TAP=(294,452)               # the (blurred) photo: no text, proven with locate.py check self --tap 294,452 (sheet)
BAND=ui('public','Level')        # the cover's glass band: Level badge, title, bar, streak, Lencana
LV_TAP=LOC.centre(ui('public','Level',mode='text'))
BAND_L=(BAND[0],BAND[1],BAND[0]+250,BAND[3])   # its left part: '11 Level' + 'Tetua' (+ the start of the bar)
LV_T=ui('level','Level 11 - Tetua'); LV_P=ui('level','24.092 / 27.000'); LV_TP=span(LV_T,LV_P)
V_SELF=view_on('self',SELF_TAP,frac=0.5,wide=True); V_PUB=view_on('public',BAND,frac=0.35,wide=True)
V_LEV=view_on('level',LV_TP,frac=0.22,wide=True)
T_BUKA=wt('buka',13); T_KET1=wt('ketuk',14); T_TAP1=wt('foto',14.5)+0.3; T_PUSH=T_TAP1+0.3
T_SAMP=wt('sampul'); T_LVL=wt('level',16.5); T_KET2=wt('ketuk',17.5); T_TAP2=T_KET2+0.2; T_SHEET=T_TAP2+0.3
T_GEL=wt('gelar',18.3); T_POIN=wt('poinmu')
def S2(g):
    ts=BND[2]; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Buka Profil',64),(T_KET1-0.1,'Ketuk foto profil',60),(T_SAMP-0.1,'Di sampul: Level',60),
              (T_GEL-0.15,'Gelar dan poinmu',60)],540,HY,g)
    fa=lambda: sshot('self',V_SELF,(),[(T_TAP1,SELF_TAP)],g)
    fb=lambda: sshot('public',V_PUB,(),[(T_TAP2,LV_TAP)],g)
    fc=lambda: sshot('level',V_LEV,(),(),g)
    scr=vnav(g,T_PUSH,fa,fb,'push',0.32) if g<T_SHEET else vnav(g,T_SHEET,fb,fc,'sheet',0.3)
    mphone(im,g,ts,scr,taps=[T_TAP1,T_TAP2])
    if g<T_PUSH: mark(im,g,T_KET1,T_PUSH-0.05,SELF_TAP,'ring')
    elif g<T_SHEET:
        mark(im,g,T_LVL-0.1,T_SHEET-0.05,BAND,'box')
        loupe(im,'public',BAND_L,g,T_LVL+0.05,T_KET2-0.1,530,960,scale=2.6,maxw=660,src='phone')
    elif g>=T_SHEET+0.3:
        if g<T_POIN-0.05: mark(im,g,T_GEL-0.05,T_POIN-0.1,LV_T,'box')
        else: mark(im,g,T_POIN-0.05,DUR,LV_P,'box')
        loupe(im,'level',LV_TP,g,T_GEL,DUR,540,950,scale=2.4,maxw=600,src='phone')
    return im
# ------------------------------------------------------------------ S3  19.85 - 23.52  Ada lima belas gelar, dari Peninjau sampai Legenda.
T_ADA=wt('ada',19.9); T_15=wt('lima',20); T_PEN3=wt('peninjau',21); T_LEG3=wt('legenda',22)
def idx3(g):
    """row in the centre of the roller: Tetua (match from the level sheet), back up to Peninjau, then down to Legenda"""
    if g<T_15+0.1: return 10.0
    if g<T_PEN3: return 10*(1-eio3((g-T_15-0.1)/(T_PEN3-T_15-0.1)))
    return 14*eio3((g-T_PEN3)/(T_LEG3+0.05-T_PEN3))
def S3(g):
    ts=BND[3]; im=bg4(g,'teal')
    # L3: no headline; the number and the roller of the 15 titles are the hero
    kwords(im,[[('15',T_15-0.05),('GELAR',wt('gelar',20.5))]],472,600,104,g,keys={'15'})
    pp=panel(im,472,680,640,430,g,ts-0.15,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L); k=idx3(g); rh=86; mid=215
        d.rounded_rectangle((14,mid-rh/2+4,626,mid+rh/2-4),radius=20,fill=(255,206,40,60),outline=YEL+(255,),width=5)
        for i,tt in enumerate(TITLES):
            yy=mid+(i-k)*rh
            if not (40<yy<390): continue
            near=max(0.0,1-abs(i-k)); al_=int(255*cl(1-abs(yy-mid)/185))
            d.ellipse((40,yy-28,96,yy+28),fill=(YEL if near>0.5 else (90,110,170))+(al_,))
            d.text((68,yy),str(i+1),font=font(30,'Bold'),fill=INK+(al_,) if near>0.5 else WHITE+(al_,),anchor='mm')
            d.text((124,yy),tt,font=font(54 if near>0.5 else 46,'Bold'),fill=(YEL if i==14 and near>0.5 else WHITE)+(al_,),anchor='lm')
        LY.note('card','gelar',(x,y,x+640,y+430),g); pa_sh(im,L,x,y,a)
        if int(idx3(g))!=int(idx3(g-1.0/FPS)) and T_PEN3<g: cue(g,'tick',-8)   # one tick per title on the way to Legenda only
    if g>=T_LEG3+0.1: burst(im,472,895,g,T_LEG3+0.1,14,330)
    return im
# ------------------------------------------------------------------ S4  23.52 - 28.72  ARMAN: Poinnya dari rajin buka aplikasi, Ketua? / Bukan dari scroll, tapi dari karya.
T_POI4=wt('poinnya',23.5); T_BUKAN=wt('bukan',26); T_SCROLL=wt('scroll'); T_TAPI=wt('tapi',27); T_KARYA=wt('karya',27.5)
def S4(g):
    ts=BND[4]; im=bg4(g,'maroon')
    # L4 split, no headline: left = scrolling gives nothing, right = works give points
    pp=panel(im,264,560,400,400,g,ts-0.15,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L); d.text((200,48),'Scroll terus',font=font(38,'Bold'),fill=WHITE,anchor='mm')
        d.rounded_rectangle((120,90,280,330),radius=22,fill=(20,26,44),outline=(150,160,190),width=5)
        off=(g*240)%60
        for r in range(6):                       # the feed keeps running (anti-diam)
            yy=100+r*60-off
            if 96<yy<300: d.rounded_rectangle((136,yy,264,yy+40),radius=8,fill=(70,84,130))
        d.text((200,366),'poin: 0',font=font(36,'Bold'),fill=(200,208,230),anchor='mm'); pa_sh(im,L,x,y,a)
        f=_finger_sprite(110); fy=int(y+250-((g*2.0)%1.0)*110); pa(im,f,int(x+250-f.width*FG_TIP),fy,a*(1-cl((g-T_BUKAN)/0.3)))
        if g>=T_BUKAN:                           # crossed out on "Bukan dari scroll"
            q=eb((g-T_BUKAN)/0.3); r=int(150*cl(q,0,1.15)); dd=ImageDraw.Draw(im,'RGBA')
            for sg in (-1,1): dd.line((264-r,760-r*sg,264+r,760+r*sg),fill=RED2+(235,),width=18)
    pp=panel(im,680,560,400,400,g,T_TAPI-0.15,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L); d.text((200,48),'Karya',font=font(42,'Bold'),fill=YEL,anchor='mm')
        for k,(kind,lab) in enumerate((('book','kata'),('pen','makna'),('house','usaha'))):
            t=T_TAPI+0.15+k*0.22
            if g<t: continue
            yy=124+k*92; u=eb((g-t)/0.35)
            d.ellipse((60,yy-34,128,yy+34),fill=YEL); icon(d,kind,94,yy,20,INK,YEL)
            d.text((150,yy),lab,font=font(40,'Bold'),fill=WHITE,anchor='lm')
            d.text((350,yy),'+',font=font(int(30+20*cl(u,0,1.1)),'Bold'),fill=YEL,anchor='mm')
        pa_sh(im,L,x,y,a)
    if g>=T_KARYA-0.05: ychip(im,'dari karya!',472,1046,g,T_KARYA-0.05,48)
    say(im,'Poinnya dari rajin buka aplikasi?',g,T_POI4,wt('ketua',25,end=True),w=470)
    return im
# ------------------------------------------------------------------ S5  28.72 - 35.5  Tambah kata baru, lima belas poin. Tulis makna, enam poin. Usulkan usaha, dua puluh lima poin.  (PIP: presenter in the circle)
T_TAM=wt('tambah'); T_P15=wt('lima',29.5); T_TUL=wt('tulis'); T_P6=wt('enam',31.5); T_USUL=wt('usulkan',32.5); T_P25=wt('dua',33.5)
def S5(g):
    ts=BND[5]; im=bg4(g,'teal')
    # L2: three cards fill the zone (x 220-880, the PIP circle keeps x < 200), no headline; stack transition
    gl=0.5+0.5*math.sin(g*6) if g>=34.6 else 0.0
    pcard(im,680,'book','Kata baru','+15',g,ts-0.3,T_P15,gl)
    pcard(im,870,'pen','Makna','+6',g,T_TUL-0.1,T_P6,gl)
    pcard(im,1050,'house','Usaha','+25',g,T_USUL-0.1,T_P25)
    return im
# ------------------------------------------------------------------ S6  35.5 - 41.8  MAQOLI INA! (wow) Satu kata baru plus satu makna, kamu langsung naik jadi Pencatat.
T_MAQ=wt('maqoli'); T_WOW=37.0; T_SATU=wt('satu',37.5); T_PLUS=wt('plus'); T_MAK6=wt('makna',39); T_NAIK=wt('langsung',39.5); T_PENC=wt('pencatat',40.5)
def S6(g):
    ts=BND[6]; im=bg4(g,'plum')
    if g>=T_MAQ: bigchip(im,'MAQOLI INA!',HY+10,g,T_MAQ,80)
    if T_WOW-0.1<=g<T_SATU+0.35:                 # the crowd pops up for the wow and drops away
        yo=int(eio3((g-T_SATU)/0.35)*420); crowd(im,g,[T_WOW,T_WOW+0.45],1000+yo)
    if g>=T_SATU-0.1:                            # glass card behind the progress (comp_audit: content, not grid)
        pp=panel(im,472,575,720,530,g,T_SATU-0.1,fill=LIFT); pa_sh(im,*pp)
    # match from S5: the +15 and +6 cards ride in small, then merge into 21 poin on "plus satu makna"
    dim=0.75 if g<T_SATU else 1.0; m=eio3((g-T_PLUS)/0.55)   # one focus: dimmed 25 percent under MAQOLI, still content
    if g<T_PLUS+0.55:
        for (lab,cx0,t) in (('+15 kata',290,ts),('+6 makna',655,ts+0.1)):
            if g<t: continue
            p=eb((g-t)/0.4); cx=cx0+(472-cx0)*m; cy=650-math.sin(m*math.pi)*40
            L=glass(340,130,28,LIFT).copy(); d=ImageDraw.Draw(L); d.text((170,65),lab,font=font(52,'Bold'),fill=YEL,anchor='mm')
            pa_sh(im,L,int(cx-170),int(cy-65+(1-cl(p))*40),cl(p*2.5)*dim*(1-cl((m-0.85)*6)))
    if g>=T_PLUS+0.5:
        numtxt(im,'21 poin',472,660,104,g,T_PLUS+0.5);
        if g<T_PLUS+1.3: burst(im,472,660,g,T_PLUS+0.5,14,300)
    if g>=T_SATU:                                # the progress bar to Level 2 (20 poin): it fills past the line
        d=ImageDraw.Draw(im,'RGBA'); x0,x1,yb=152,792,860; a=cl((g-T_SATU)/0.3)
        d.rounded_rectangle((x0,yb-18,x1,yb+18),radius=18,fill=(20,16,44,int(230*a)),outline=(150,130,210,int(255*a)),width=4)
        fx=x0+(x1-x0)*(21/30)*eio3((g-T_NAIK)/0.7)
        if fx>x0+20: d.rounded_rectangle((x0+4,yb-14,fx,yb+14),radius=14,fill=YEL+(int(255*a),))
        lx=x0+(x1-x0)*(20/30); d.line((lx,yb-34,lx,yb+34),fill=WHITE+(int(255*a),),width=5)
        d.text((lx,yb+62),'20 poin',font=font(32,'Bold'),fill=WHITE+(int(255*a),),anchor='mm')
        LY.note('card','bar',(x0,yb-34,x1,yb+80),g)
        if g<T_PENC-0.05: ychip(im,'Level 1: Peninjau',472,1030,g,T_SATU+0.2,44,(190,196,214),INK)
        else: ychip(im,'Level 2: Pencatat',472,1030,g,T_PENC-0.05,48); burst(im,472,1030,g,T_PENC,14,260)
    return im
# ------------------------------------------------------------------ S7  41.8 - 49.2  Poinnya dihitung dari karya yang sudah disetujui. / BAIM: Kalau karyaku dicabut, Ketua? / Poinnya ikut turun, jadi tetap jujur ya.
HINT=span(ui('level','Poin dihitung dari karya yang sudah disetujui. Kalau'),ui('level','karya dicabut, poin bisa turun.'))
DOWN=ui('level','karya dicabut, poin bisa turun.')
BOX7=(64,560,880,990)
T_DIH=wt('dihitung'); T_KAL=wt('kalau',44.5); T_TUR=wt('turun',46.8); T_JUJ=wt('jujur')
KS7=[(BND[7],(294,840,1.385)),(T_DIH-0.2,(294,840,1.385)),(T_DIH+0.3,(294,925,1.385)),(T_TUR-0.35,(294,925,1.385)),
     (T_TUR+0.1,(250,938,1.7)),(DUR,(250,938,1.72))]
def S7(g):
    ts=BND[7]; im=bg4(g,'navy')
    # L6 UI zoom on the level sheet (screenshot in a window, not PIP: Baim talks here)
    hswap(im,[(ts+0.1,'Dari karya disetujui',58),(T_TUR-0.2,'Dicabut? Poin turun',58)],540,HY,g)
    pp=panel(im,472,BOX7[1]-22,BOX7[2]-BOX7[0]+44,BOX7[3]-BOX7[1]+44,g,ts-0.15,fill=LIFT)   # frame: the app sheet is dark (note 16)
    if pp: pa_sh(im,*pp)
    picwin(im,V2.src('level'),g,KS7,BOX7,ts-0.1)
    picbox(im,LV_P,KS7,BOX7,g,ts+0.2,T_DIH-0.1)
    picbox(im,HINT,KS7,BOX7,g,T_DIH+0.3,T_TUR-0.3)
    picbox(im,DOWN,KS7,BOX7,g,T_TUR+0.1,DUR)
    if g>=T_TUR:                                 # the points tick down
        u=cl((g-T_TUR)/0.9); ctag(im,'poin turun',735,620+int(u*30),g,T_TUR,RED2,WHITE,34)
    if g>=T_JUJ-0.05: ychip(im,'tetap jujur',472,1046,g,T_JUJ-0.05,46)
    say(im,'Kalau karyaku dicabut, Ketua?',g,T_KAL,wt('ketua',45.5,end=True),w=470)
    return im
# ------------------------------------------------------------------ S8  49.2 - 54.84  Aktif tiap hari, streak-mu jalan. Bolong sehari masih aman, bolong dua hari putus.
T_AKT=wt('aktif'); T_JAL=wt('jalan'); T_BOL1=wt('bolong'); T_SEH=wt('sehari'); T_AMAN=wt('aman'); T_BOL2=wt('bolong',52.8); T_DUA=wt('dua',53.3); T_PUT=wt('putus')
def S8(g):
    ts=BND[8]; im=bg4(g,'maroon')
    hswap(im,[(ts+0.1,'Aktif tiap hari',62),(T_BOL1-0.1,'Bolong sehari: aman',58),(T_BOL2-0.1,'Bolong dua hari: putus',54)],540,HY,g)
    for (cy_,w_,h_,t_) in ((612,800,186,ts-0.15),(846,440,270,ts)):
        pp=panel(im,472,cy_,w_,h_,g,t_,fill=LIFT)
        if pp: pa_sh(im,*pp)
    days=['Sen','Sel','Rab','Kam','Jum','Sab','Min']; d=ImageDraw.Draw(im,'RGBA')
    on_t=[T_AKT+0.1,T_AKT+0.4,T_AKT+0.7,None,T_AMAN,None,None]
    for k,dn in enumerate(days):
        x=472-(6*112)/2+k*112; y=680
        if g<ts-0.1+k*0.05: continue
        on=on_t[k] is not None and g>=on_t[k]; out=g>=T_PUT
        d.ellipse((x-48,y-48,x+48,y+48),fill=((60,46,40,235) if on else (30,16,30,220)),outline=((240,150,60,255) if on else (120,96,130,255)),width=5)
        if on: flame(im,x,y+8,66,g,1.0,not out)
        if k==3 and g>=T_SEH:                    # one day missed: the grace day keeps the streak
            L=Image.new('RGBA',(120,120),(0,0,0,0)); icon(ImageDraw.Draw(L),'shield',60,60,30,YEL,(0,0,0))
            p=eb((g-T_SEH)/0.4); pa(im,L,int(x-60),int(y-60+(1-cl(p))*20),cl(p*2.5))
        if k in (5,6) and g>=(T_BOL2 if k==5 else T_DUA):
            q=eb((g-(T_BOL2 if k==5 else T_DUA))/0.3); r=int(30*cl(q,0,1.2))
            for sg in (-1,1): d.line((x-r,y-r*sg,x+r,y+r*sg),fill=RED2+(235,),width=10)
        d.text((x,y+76),dn,font=font(28,'Bold'),fill=WHITE,anchor='mm')
    LY.note('card','kalender',(472-336-48,632,472+336+48,770),g)
    if g>=T_SEH: ctag(im,'1 hari grace',472-336+3*112,818,g,T_SEH+0.1,YEL,INK,28)
    lit=g<T_PUT; flame(im,472,968,190,g,cl((g-ts)/0.4),lit)
    if not lit:
        for k in range(4):                       # smoke puffs
            v=((g-T_PUT)*0.9+k*0.25)%1.0; d=ImageDraw.Draw(im,'RGBA'); d.ellipse((472-24+k*8,900-v*120-24,472+24+k*8,900-v*120+24),fill=(200,204,214,int(150*(1-v))))
    if g>=T_JAL-0.1 and lit: ctag(im,'streak jalan',472,1080,g,T_JAL-0.1,YEL,INK,34)
    if not lit: ctag(im,'streak putus',472,1080,g,T_PUT,RED2,WHITE,34)
    return im
# ------------------------------------------------------------------ S9  54.84 - 59.6  Makin banyak kamu catat, makin naik gelarmu, makin lengkap kamus Sambas.
T_M1=wt('makin',54.7); T_CAT=wt('catat'); T_M2=wt('makin',56.3); T_GELM=wt('gelarmu',56.5); T_M3=wt('makin',57.6); T_LENG=wt('lengkap'); T_SAMB=wt('sambas',58.5)
def S9(g):
    ts=BND[9]; im=bg4(g,'teal')
    # L2: three growing columns fill the zone, no headline (centres 200 / 472 / 745 under y 840)
    for cx,t in ((200,T_M1),(472,T_M2),(745,T_M3)):
        pp=panel(im,cx,600,244,520,g,t-0.25,fill=LIFT)
        if pp: pa_sh(im,*pp)
    for k in range(8):                           # 1. word cards pile up
        t=T_M1+0.1+k*0.22
        if g<t: continue
        p=eb((g-t)/0.3); yy=1000-k*52-(1-cl(p))*80
        L=glass(190,44,12,LIFT).copy(); ImageDraw.Draw(L).rounded_rectangle((14,14,110+(k*23)%60,30),radius=8,fill=(200,210,240))
        pa_sh(im,L,int(200-95),int(yy-22),cl(p*2.5))
    if g>=T_M1: ctag(im,'makin banyak',200,1080,g,T_M1,YEL,INK,28)
    if g>=T_M2-0.2:                              # 2. a disc climbs a small staircase
        d=ImageDraw.Draw(im,'RGBA'); a=cl((g-T_M2+0.2)/0.3)
        for k in range(6): d.rectangle((400+k*26,1030-(k+1)*48,400+k*26+23,1030),fill=(int(80+k*25),int(90+k*15),int(170-k*15),int(235*a)))
        st=min(5,int(max(0,g-T_M2)/0.22)); u=cl((max(0,g-T_M2)%0.22)/0.22) if st<5 else 1.0
        cx=400+st*26+11; cy=1030-(st+1)*48-34-math.sin(u*math.pi)*14*(st<5)
        disc(im,int(cx),int(cy),26,g,T_M2-0.1,'person',bob=False)
        LY.note('card','tangga kecil',(400,1030-6*48-60,560,1030),g)
    if g>=T_GELM: ctag(im,'gelar naik',472,1080,g,T_GELM,YEL,INK,30)
    if g>=T_M3-0.1:                              # 3. the dictionary grows thicker
        u=eb((g-T_M3+0.1)/0.5); s=int(60+46*cl((g-T_LENG)/1.0)); L=Image.new('RGBA',(300,300),(0,0,0,0))
        icon(ImageDraw.Draw(L),'book',150,150,s,YEL,(0,0,0)); pa(im,L,int(745-150),int(820-150+(1-cl(u))*40),cl(u*2.5))
        LY.note('card','kamus',(745-120,700,745+120,940),g)
    if g>=T_LENG: ctag(im,'kamus lengkap',736,1080,g,T_LENG,YEL,INK,28)
    if g>=T_SAMB: burst(im,745,820,g,T_SAMB,14,240)
    return im
# ------------------------------------------------------------------ S10 59.6 - 62.7  BETUL APA BETUL? -> BETULLL!
def S10(g):
    im=bg4(g,'navy')
    betul(im,g,wt('betul',59.5),BETUL_T)
    return im
# ------------------------------------------------------------------ S11 62.7 - 68.05  Ketuk Lencana, lihat pencapaian yang sudah terbuka. Yang belum terbuka ada progresnya.  (PIP)
MEDAL_TAP=(531,412)              # the Lencana button on the cover band (medal + 13): locate.py check public --tap 531,412 -> '13'
DIM=ui('badges','Dimiliki'); CNT=ui('badges','15 dari 17 dibuka'); BAR=(18,206,572,224)   # bar under the count: check sheet
ISTANA=ui('badges','Istana Alwatzikhoebillah')
V_PUB2=view_on('public',BAND,frac=0.35,wide=True)
V_B0=view_on('badges',DIM,frac=0.12,wide=True); V_B1=(V_B0[0],V_B0[1]+260,1.0); V_BT=view_on('badges',CNT,frac=0.15,wide=True)
V_B2=view_on('badges',ISTANA,frac=0.4,wide=True)
T_KET3=wt('ketuk',62.5); T_TAP3=T_KET3+0.3; T_PUSH3=T_TAP3+0.3; T_LIH=wt('lihat',63.5); T_TER=wt('terbuka',64.8)
T_YANG=wt('yang',65.5); T_PROG=wt('progresnya'); T_IST=67.55
def S11(g):
    ts=BND[11]; im=bg4(g,'teal')
    hswap(im,[(ts+0.1,'Ketuk Lencana',64),(T_LIH-0.1,'Yang sudah terbuka',60),(T_YANG-0.1,'Belum terbuka? Ada progres',52)],540,HY,g)
    view=vk(g,[(T_PUSH3,V_B0),(T_TER-0.25,V_B0),(T_TER+0.45,V_B1),(T_YANG-0.2,V_B1),(T_YANG+0.25,V_BT),(T_IST-0.3,V_BT),(T_IST,V_B2),(DUR,V_B2)])
    fa=lambda: sshot('public',V_PUB2,(),[(T_TAP3,MEDAL_TAP)],g)
    fb=lambda: sshot('badges',view,(),(),g)
    mphone(im,g,ts,vnav(g,T_PUSH3,fa,fb,'push',0.32),taps=[T_TAP3])
    if g<T_PUSH3: mark(im,g,T_KET3,T_PUSH3-0.05,MEDAL_TAP,'ring')
    elif g<T_YANG-0.2: mark(im,g,T_LIH,T_TER-0.3,DIM,'box')   # out before the list scrolls (the header leaves the screen)
    elif g<T_IST-0.3:
        mark(im,g,T_YANG+0.25,T_IST-0.35,span(CNT,BAR),'box')
        loupe(im,'badges',CNT,g,T_YANG+0.3,T_IST-0.35,540,900,scale=3.0,maxw=600,src='phone')
        if g>=T_PROG-0.1: ctag(im,'2 belum dibuka',540,1050,g,T_PROG-0.1,YEL,INK,36)
    else: mark(im,g,T_IST,DUR,ISTANA,'box')
    return im
# ------------------------------------------------------------------ S12 68.05 - 71.0  Pasang bingkai di foto profil, lalu Bagikan kartu.
FRAME=(190,346,398,575)          # the profile frame around the (blurred) photo, read off the locate check_self sheet
T_PAS=wt('pasang'); T_BING=wt('bingkai'); T_BAG=wt('bagikan'); T_KART=wt('kartu',70.3)
KS12=[(BND[12],(294,462,1.55)),(DUR,(294,462,1.75))]
def S12(g):
    ts=BND[12]; im=bg4(g,'plum')
    # L4 split, no headline: left the frame on the profile photo (match from the Istana row), right the share card
    picwin(im,V2.src('self'),g,KS12,(84,600,444,980),ts-0.15)
    if g>=T_BING: ctag(im,'Bingkai profil',264,1040,g,T_BING,YEL,INK,34); burst(im,264,780,g,T_BING+0.1,10,220)
    pp=panel(im,680,600,380,440,g,T_PAS+0.3,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L); medal(d,190,150,58)
        d.text((190,250),'Kata Pertama',font=font(40,'Bold'),fill=WHITE,anchor='mm')
        pr=0.94 if T_BAG+0.15<=g<T_BAG+0.3 else 1.0; bw,bh=int(300*pr),int(76*pr)
        d.rounded_rectangle((190-bw/2,362-bh/2,190+bw/2,362+bh/2),radius=38,fill=YEL)
        d.text((190,362),'Bagikan kartu',font=font(34,'Bold'),fill=INK,anchor='mm')
        LY.note('card','kartu',(x,y,x+380,y+440),g); pa_sh(im,L,x,y,a)
        finger_at(im,680+40,600+362,g,T_BAG+0.15)
        if g>=T_KART:                            # the card goes out to a chat (generic, no logo)
            u=eio3((g-T_KART)/0.5); L2=Image.new('RGBA',(120,120),(0,0,0,0)); icon(ImageDraw.Draw(L2),'chat',60,60,30,WHITE,(0,0,0))
            pa(im,L2,int(680-60+u*120),int(640-60-u*60),1-cl((u-0.7)*3))
    return im
# ------------------------------------------------------------------ S13 71.0 - end  KEPROK ATUH! -> CTA (Profil > foto > Level) + adu gelar; loops to the hook staircase
CTA=dict(screen=lambda: sshot('public',V_PUB),confetti_t=wt('keprok'),title='Naikkan gelarmu',
         title_t=wt('naikkan'),chip='Profil > foto > Level',chip_t=wt('gelarmu',73.6),
         comment=(wt('gelarmu',75.5),wt('tulis',78.5),'Peninjau atau','sudah Pencatat?'),loop=dict(draw=hook_draw))
def S13(g): return keprok(g,BND[13],wt('keprok'))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13]

TRANS={1:'zoom',2:'sweep',3:'match',4:'whip',5:'stack',6:'match',7:'glitch',8:'cut',9:'zoom',10:'cut',11:'sweep',12:'match',13:'cut'}
SFX=[
    [wt('peninjau')+0.05,'impact',-8],                     # hook keyword lands
    [T_LEG+0.05,'sparkle',-5],                             # Legenda star
    [T_90,'thump',-3],                                     # 90.000 drops
    [T_DUL+0.1,'boing',-3],                                # "Aku pensiun duluan!" (joke)
    [T_LAUGH,'crowd_laugh',-6],                            # penonton tertawa
    [T_LEG3+0.1,'sparkle',-5],                             # Legenda at the end of the roller
    [T_BUKAN+0.05,'scratch',-5],                           # "bukan dari scroll" (joke on Arman)
    [T_KARYA,'chime',-5],                                  # karya
    [T_P15,'kaching',-4],[T_P6,'kaching',-5],[T_P25,'kaching',-3],
    [T_MAQ,'chime',0],                                     # MAQOLI INA!
    [T_WOW,'crowd_wow',0],                                 # penonton: Wooow!
    [T_PLUS+0.5,'pop',-3],                                 # 21 poin
    [T_PENC,'success',-2],                                 # Pencatat
    [wt('dicabut')+0.1,'boing',-6],                        # Baim worries (joke)
    [T_TUR,'blip',-6],
    [T_SEH,'chime',-8],                                    # grace day
    [T_PUT,'scratch',-4],                                  # the flame goes out (joke)
    [T_SAMB,'sparkle',-6],
    [BETUL_T,'crowd_betul',0],                             # penonton: BETULLL!
    [T_PROG,'pop',-5],
    [T_BING+0.1,'sparkle',-6],
    [T_KART,'whoosh',-8],
    [wt('keprok')-0.05,'claps',0],                         # KEPROK ATUH!
    [wt('keprok')+0.2,'crowd_cheer',0],
    [CTA_T+0.35,'swell',0],
]
COVER=dict(title=['Gelarmu masih','Peninjau?'],chip='level dan gelar',bg='plum',
           screen=lambda: sshot('level',V_LEV),pose='gufron_point',t=18.9)

kit(globals(), 'scene_main')
