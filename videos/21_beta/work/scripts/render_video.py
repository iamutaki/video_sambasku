"""Episode 21_beta: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/21_beta/:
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
# Narration = Tuan's ElevenLabs take (one composed file, 79.28 s, Mamaguf + Rino + Santri); tighten saved 0.0 s, so the
# file is used as is. asr.json: Whisper turbo, "Bejelujur" -> Bejelujor (asr_whisper.json = Whisper as it was). The take
# says "label memang hanya untuk versi uji" (script line 22 follows the audio). speakers.py 2,7,14,27 rino, 20 santri.
# Screens: no recording from Tuan (requirement.md), so only real screenshots from asset_library (work/roles.json) are
# shown; the BETA badge is drawn as vector exactly like mobile BetaBadge (destructive #FF6467 dark theme, 9/28 text,
# radius 4, top-aligned 4 px right of the 28 px wordmark), next to the official header wordmark
# (mobile/assets/svg/sambasku_header_dark.svg rasterised to input/sambasku_wordmark.png). requirement.md allows this.
BG_GRID='lines'
# mood per scene: 0 maroon, 1 navy, 2 teal, 3 maroon, 4 plum, 5 teal, 6 plum, 7 navy, 8 plum, 9 teal, 10 sun.
# layout: 0 L1 poster, 1 L3 kinetic, 2 L2 (no headline, PIP), 3 L5 close-up, 4 L4 split, 5 L6 (PIP), 6 L4 split,
# 7 L6 (PIP), 8 L3 (BETUL), 9 L1, 10 L1 (KEPROK + CTA). 2 and 3 have no headline (layout variety, audit C).
CTA_T=69.55                       # iris into the closing card: the pause before "Kalau bertemu label BETA"
SUN={10}
PIP={2,5,7}
BETUL_T=56.35                     # the crowd answers in the 1.97 s after "BETUL APA BETUL?"
T_OOH=22.95                       # crowd ooh after INAMA SYUDUDU (short gap: it rides under "Kamus")
HOLD=[]
MUSIC_DIP=[(5.9,6.9),(22.2,23.9),(56.1,58.0),(68.3,69.6)]   # laugh, INAMA + ooh, BETULLL, KEPROK
SFX_MAX_PM=38
CAP_KEEP=[76.0]                   # Rino's closing question keeps its caption (no bubble on the CTA card)
DUO=[(4.25,10.75),(20.75,23.1),(40.65,45.8),(57.9,61.75)]   # Rino (hook), Rino (belum bisa dipakai), Rino (dibuang), Santri
READ=[]
CROWD_FRONT=[('baim',0),('napi',1),('santri',0),('arman',1)]
CROWD_BACK=[('rino',0),('enggar',1),('ibnul',1)]
CUES=mk_cues([(0.0,'gufron_point',0),(2.0,'gufron_open',0),(6.5,'gufron_arms',1),(8.8,'gufron_open',0),
    (11.06,'gufron_arms',0),(13.88,'gufron_point',0),(16.36,'gufron_open',0),(18.3,'gufron_think',0),
    (22.34,'gufron_arms',1),(23.78,'gufron_point',0),(26.5,'gufron_open',0),(28.4,'gufron_think',0),
    (29.8,'gufron_point',0),(32.46,'gufron_open',0),(34.9,'gufron_point',0),(36.84,'gufron_open',0),
    (38.98,'gufron_arms',0),(43.63,'gufron_open',0),(44.9,'gufron_arms',0),(45.99,'gufron_open',0),
    (48.95,'gufron_point',0),(52.0,'gufron_arms',0),(52.92,'gufron_open',0),(55.05,'gufron_arms',1),
    (59.89,'gufron_open',0),(62.27,'gufron_point',0),(64.4,'gufron_think',0),(65.85,'gufron_open',0),
    (67.49,'gufron_point',0),(68.48,'gufron_arms',1),(69.75,'gufron_open',0),(73.22,'gufron_point',0)])
LCUES=mk_cues([(0.0,'rino_point',1),(20.75,'rino_think',1),(40.65,'rino_open',1),(57.9,'santri_open',1)])
REACT=[(6.45,'laugh'),(9.9,'sparkle'),(15.6,'sparkle'),(22.4,'jump'),(27.1,'sparkle'),(35.2,'sparkle'),(40.0,'jump'),
       (44.95,'sparkle'),(54.1,'sparkle'),(60.6,'sparkle'),(67.6,'jump'),(73.7,'sparkle')]
LREACT=[(4.55,'shock'),(20.9,'confused'),(41.2,'confused'),(58.2,'confused')]
PUNCH=[(3.65,0.04),(9.9,0.035),(22.4,0.045),(29.3,0.03),(35.2,0.035),(44.95,0.035),(52.0,0.03),(66.6,0.035)]   # >= 6 s apart

# ------------------------------------------------------------------ 21: pieces
WM=Image.open(C.IN+'sambasku_wordmark.png').convert('RGBA')   # official header wordmark, white + gold k
WM_AR=WM.width/WM.height
BRED=(255,100,103)                # colors.destructive, dark theme (mobile/lib/core/theme/forui_palettes.dart)
LIFT=(36,58,128,236)              # drawn panels a touch lighter than the app so comp_audit reads them as content (note 16)
_WMC={}; _BTC={}
def wm_img(h):
    h=max(8,int(h))
    if h not in _WMC: _WMC[h]=WM.resize((max(1,int(h*WM_AR)),h),Image.LANCZOS)
    return _WMC[h]
def beta_img(bh):
    """the BetaBadge chip at height bh: red pill (radius 4/13), 'BETA' white bold 9/13 bh, letter spacing 0.5/9"""
    bh=max(8,int(bh))
    if bh not in _BTC:
        S=3; hh=bh*S; fs=int(hh*9/13); f=font(fs,'Bold'); sp=fs*0.5/9
        ws=[f.getlength(ch) for ch in 'BETA']; tw=sum(ws)+sp*3; bw=int(tw+hh*8/13)
        L=Image.new('RGBA',(bw,hh),(0,0,0,0)); d=ImageDraw.Draw(L)
        d.rounded_rectangle((0,0,bw-1,hh-1),radius=int(hh*4/13),fill=BRED+(255,))
        x=(bw-tw)/2
        for ch,w in zip('BETA',ws): d.text((x,hh/2+hh*0.03),ch,font=f,fill=(250,250,250),anchor='lm'); x+=w+sp
        _BTC[bh]=L.resize((max(1,bw//S),bh),Image.LANCZOS)
    return _BTC[bh]
def lockup_geom(cx,cy,h):
    """canvas rects (wordmark, badge) of BrandWordmark at wordmark height h: badge top-aligned, gap 4/28 h, 13/28 h tall"""
    ww=int(h*WM_AR); bh=max(8,int(h*13/28)); bw=beta_img(bh).width; gap=int(h*4/28)
    x0=int(cx-(ww+gap+bw)/2); y0=int(cy-h/2)
    return (x0,y0,x0+ww,y0+int(h)),(x0+ww+gap,y0,x0+ww+gap+bw,y0+bh)
def beta_at(im,cx,cy,bh,g,al=1.0,rot=0.0,glow=0.0):
    """the badge centred on a canvas point, optional red glow behind it (pulse, hero)"""
    if al<=0.01 or bh<4: return
    L=beta_img(bh)
    if glow>0.01:
        r=int(L.width*0.9); gl=Image.new('RGBA',(2*r,2*r),(0,0,0,0))
        ImageDraw.Draw(gl).ellipse((r*0.3,r*0.3,r*1.7,r*1.7),fill=BRED+(int(150*glow*al),))
        gl=gl.filter(ImageFilter.GaussianBlur(r*0.25)); pa(im,gl,int(cx-r),int(cy-r),1.0)
    if abs(rot)>0.2: L=L.rotate(rot,resample=Image.BICUBIC,expand=True)
    pa(im,L,int(cx-L.width/2),int(cy-L.height/2),al)
    LY.note('card','beta',(int(cx-L.width/2),int(cy-L.height/2),int(cx+L.width/2),int(cy+L.height/2)),g)
def lockup(im,cx,cy,h,g,t0,chip=True,al=1.0,bscale=1.0,glow=0.0,brot=0.0):
    """wordmark + badge popping in at t0; bscale/glow/brot animate the badge only; returns the badge centre"""
    if g<t0: return None
    p=eb((g-t0)/0.5)
    if p<0.02: return None        # CTA loop-back starts mid-frame; never resize to 0x0 (pelajaran 31)
    s=0.85+0.15*cl(p); hh=max(8,int(h*s)); wr,br=lockup_geom(cx,cy,hh); dy=int((1-cl(p))*40)
    pa(im,wm_img(hh),wr[0],wr[1]+dy,cl(p*2)*al); LY.note('card','wordmark',(wr[0],wr[1]+dy,wr[2],wr[3]+dy),g)
    bc=((br[0]+br[2])/2,(br[1]+br[3])/2+dy)
    if chip: beta_at(im,bc[0],bc[1],(br[3]-br[1])*bscale,g,cl(p*2)*al,brot,glow)
    return bc
def head_bar(im,cx,cy,w,h,g,t0,al=1.0):
    """glass bar behind a lockup: the app header the label sits in (also makes the lockup read as content, note 16)"""
    pp=panel(im,cx,int(cy-h/2),w,h,g,t0,al,28,fill=LIFT)
    if pp:
        L,x,y,a=pp; LY.note('card','header',(x,y,x+w,y+h),g); pa_sh(im,L,x,y,a)
def shine(im,cx,cy,w,h,g,t0,dur):
    """a soft light band sweeping once across a header bar (frame-0 motion, QA hook)"""
    u=(g-t0)/dur
    if not 0<=u<=1: return
    L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L); x=int(-160+(w+320)*eio3(u))
    d.polygon([(x,0),(x+90,0),(x+30,h),(x-60,h)],fill=(255,255,255,70)); L=L.filter(ImageFilter.GaussianBlur(10))
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius=28,fill=255)
    L.putalpha(Image.fromarray(np.minimum(np.asarray(L.split()[3]),np.asarray(m)))); pa(im,L,int(cx-w/2),int(cy-h/2),1.0)
HOOK=(540,660,122)                # frame-0 lockup: centre, wordmark height (S0 and the CTA loop-back)
HOOK_B=lockup_geom(*HOOK)[1]; HOOK_BC=((HOOK_B[0]+HOOK_B[2])/2,(HOOK_B[1]+HOOK_B[3])/2); HOOK_BH=HOOK_B[3]-HOOK_B[1]
def hook_draw(im,g,t0):
    """frame 0 / loop-back: the header lockup big, its BETA badge pulsing red"""
    pu=0.5+0.5*math.sin(g*5.0)
    lockup(im,*HOOK,g,t0,bscale=1.12+0.1*pu,glow=0.5+0.5*pu)
HERO=(540,640,190)                # S1/S2: the badge as hero (centre, height)

# screens (OCR targets, never typed numbers)
BEJ=ui('explore','Bejelujor'); TUJ=ui('games','Tujuman'); MER=ui('games','Merangkai')
UPR=ui('detail2','Usulkan perubahan'); KRT=ui('explore','Punya kritik atau saran?'); KRT_TAP=LOC.centre(KRT)
KRT_T=ui('explore','Punya kritik atau saran?',mode='text',pad=4)
SUB=ui('listing','UMKM dan jasa lokal di Sambas')
V_EXP=view_on('explore',BEJ,frac=0.5,wide=True)
V_GAM=view_on('games',span(TUJ,MER),frac=0.3,wide=True)
V_LST=view_on('listing',SUB,frac=0.2,wide=True)
V_DET=view_on('detail2',UPR,frac=0.55,wide=True)
V_KRT=view_on('explore',KRT,frac=0.55,wide=True)

# ------------------------------------------------------------------ S0  0 - 10.8  Di samping logo SambasKu, ada label merah kecil: BETA. / RINO: Logo kena virus ya, Ketua?! / Bukan virus, Rino. Tanda aplikasi masih tumbuh.  (L1 poster)
# beats: 0 lockup + KENAPA ADA, 2.06 LABEL + ring on the badge, 3.62 BETA? + badge bump, 4.45 Rino bubble, 4.9 glitch +
# VIRUS? sticker, 6.54 strike, 7.4 sticker knocked off, 8.83 MASIH TUMBUH chip, 9.84 burst
T_LAB=wt('label'); T_RING=wt('logo')+0.2; T_BETA0=wt('beta'); T_VIR=wt('virus'); T_BUKAN=wt('bukan'); T_TANDA=wt('tanda'); T_TUMBUH=wt('tumbuh')
def S0(g):
    im=bg4(g,'maroon')
    kwords(im,[[('KENAPA',-0.1),('ADA',0.25)],[('LABEL',T_LAB),('BETA?',T_BETA0)]],540,330,86,g,keys={'BETA?'})
    pu=0.5+0.5*math.sin(g*5.0); bump=math.exp(-((g-T_BETA0)/0.25)**2) if g>T_BETA0-0.5 else 0.0
    gl=T_VIR-0.1<=g<T_BUKAN+0.3
    bob=int(7*math.sin(g*2.4))
    head_bar(im,540,HOOK[1]+bob,900,250,g,-0.2)
    shine(im,540,HOOK[1]+bob,900,250,g,0.35,1.1)
    jit=(6*math.sin(g*173.0) if gl else 0.0)
    bc=lockup(im,HOOK[0]+jit,HOOK[1]+bob,HOOK[2],g,-0.22,bscale=1.12+0.1*pu+0.35*bump,glow=0.5+0.5*pu,brot=jit*0.8)
    if bc and T_RING<=g<T_VIR-0.1:                                # gold ring around the small red label
        a=min(eoe((g-T_RING)/0.3),1.0); r=int(HOOK_BH*1.35+6*math.sin(g*6))
        d=ImageDraw.Draw(im,'RGBA'); d.ellipse((bc[0]-r*1.4,bc[1]-r,bc[0]+r*1.4,bc[1]+r),outline=YEL+(int(255*a),),width=7)
    sticker(im,'VIRUS?',700,790,g,T_VIR,-10,(232,58,58),WHITE,54,t_out=wt('virus',7)+0.1,strike=T_BUKAN)
    say(im,'Logo kena virus ya, Ketua?!',g,wt('logo',4)-0.1,wt('ketua',5.3,end=True),w=470)
    ychip(im,'MASIH TUMBUH',472,930,g,T_TANDA-0.05,52)
    burst(im,472,930,g,T_TUMBUH,14,300)
    return im
# ------------------------------------------------------------------ S1  10.8 - 16.15  Muridku sekalian, ini arti labelnya. BETA artinya versi uji.  (L3 kinetic; match: the badge flies in from the hook)
# beats: 10.8 badge flies to the centre and grows, 11.06 title, 12.38 title swaps, 13.88 badge bump + ring,
# 14.86 VERSI UJI drops in, 15.56 burst
T_ARTI=wt('arti'); T_BETA1=wt('beta',13); T_VERSI1=wt('versi',14)
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Muridku sekalian',64),(T_ARTI-0.1,'Ini arti labelnya',64)],540,HY,g)
    u=eio3((g-ts)/0.6); cx=HOOK_BC[0]+(HERO[0]-HOOK_BC[0])*u; cy=HOOK_BC[1]+(HERO[1]-HOOK_BC[1])*u
    bh=HOOK_BH*1.2+(HERO[2]-HOOK_BH*1.2)*u
    bump=1+0.12*math.exp(-((g-T_BETA1)/0.22)**2); sw=3*math.sin(g*1.6)
    beta_at(im,cx,cy,bh*bump,g,1.0,sw*u,0.6+0.3*math.sin(g*4))
    if g>=T_BETA1:
        a=eoe((g-T_BETA1)/0.35); r=int(HERO[2]*1.05+8*math.sin(g*5)); d=ImageDraw.Draw(im,'RGBA')
        d.ellipse((HERO[0]-r*1.45,HERO[1]-r*0.8,HERO[0]+r*1.45,HERO[1]+r*0.8),outline=YEL+(int(220*a),),width=8)
    kinetic(im,'VERSI UJI',472,950,118,g,T_VERSI1-0.05)
    burst(im,472,950,g,wt('uji',15),16,320)
    return im
# ------------------------------------------------------------------ S2  16.15 - 19.3  Aplikasi ini masih dikembangkan, belum final.  (L2, no headline, PIP)
# beats: 16.15 the badge settles, 16.4 tools orbit in, 17.22 DIKEMBANGKAN, 18.32 BELUM FINAL sticker
def S2(g):
    ts=BND[2]; im=bg4(g,'teal')
    u=eio3((g-ts)/0.5); cy=HERO[1]+(760-HERO[1])*u; bh=HERO[2]+(185-HERO[2])*u
    beta_at(im,472+(HERO[0]-472)*(1-u),cy,bh,g,1.0,2*math.sin(g*1.6),0.5)
    orbit(im,472,760,g,ts+0.25,['wrench','code','board','person'],rx=320,ry=210,r=66,sp=0.9)
    ctag(im,'DIKEMBANGKAN',472,560,g,wt('dikembangkan')-0.05,YEL,INK,40)
    sticker(im,'belum final',472,1010,g,wt('belum',18)-0.05,-6,WHITE,INK,52)
    return im
# ------------------------------------------------------------------ S3  19.3 - 23.65  RINO: Belum final? Berarti belum bisa dipakai, dong? / INAMA SYUDUDU!  (L5 close-up)
# beats: 19.35 close-up Rino shock (1.2 s), 19.7 BELUM FINAL? sticker, 20.45 Rino in the duo + bubble, 22.34 INAMA
# chip + burst + sticker struck, 22.95 crowd ooh
T_INAMA=wt('inama')
def S3(g):
    ts=BND[3]; im=bg4(g,'maroon')
    closeup(im,'rino','shock',g,ts+0.05,ts+1.2,472,820,620)
    sticker(im,'belum bisa dipakai?',472,520,g,wt('final',19.6)-0.05,-6,YEL,INK,50,strike=T_INAMA)
    say(im,'Berarti belum bisa dipakai, dong?',g,20.75,wt('dong',21.5,end=True),w=470)
    if ts+1.3<=g<T_INAMA+0.35:
        q=eb((g-ts-1.3)/0.4)*(1-cl((g-T_INAMA-0.05)/0.3)); sh=5*math.sin(g*31)
        beta_at(im,472+sh,780,170*cl(q,0.05,1.1),g,cl(q*2),sh*0.6,0.7)
    bigchip(im,'INAMA SYUDUDU!',720,g,T_INAMA,72)
    burst(im,472,720,g,T_INAMA,14,320)
    if g>=T_OOH: crowd(im,g,[T_OOH,T_OOH+0.5],1000)
    return im
# ------------------------------------------------------------------ S4  23.65 - 32.25  Kamus, Eksplorasi, sampai permainan: semua sudah jalan. / Yang masih berubah, fitur terus ditambah, data terus diperiksa.  (L4 split)
# beats: 23.78 Kamus print, 24.42 Eksplorasi print, 25.72 Permainan print, 26.52 SUDAH JALAN + ticks, 28.08 title swaps,
# 28.42 right panel, 29.25 fitur ditambah row, 30.78 data diperiksa row, 31.6 the Eksplorasi print flies to the phone (match)
T_KAM=wt('kamus'); T_EKS=wt('eksplorasi'); T_PER=wt('permainan'); T_SEM=wt('semua',26); T_YANG=wt('yang',27.9)
T_FIT=wt('fitur',29); T_DAT=wt('data',30.5); T_FLY4=31.65
B_KAM=(0,60,589,250); B_EXP=(0,170,589,840); B_GAM=(0,60,589,460)       # source crops: menus only (no faces)
def S4(g):
    ts=BND[4]; im=bg4(g,'plum')
    hswap(im,[(ts+0.1,'Sudah jalan',66),(T_YANG-0.1,'Yang masih berubah',62)],540,HY,g)
    v=eio3((g-(T_YANG-0.1))/0.5) if g>=T_YANG-0.1 else 0.0          # fan across the width -> stack on the left
    u=eio3((g-T_FLY4)/0.55) if g>=T_FLY4 else 0.0                    # the Eksplorasi print grows into the S5 phone
    fade=1-cl(u*2.5)
    lerp=lambda a_,b_: a_+(b_-a_)*v
    polaroid(im,'kamus',B_KAM,int(lerp(232,236)),int(lerp(700,600)),int(lerp(300,300)),-7,g,T_KAM-0.05,cap='Kamus',al=fade)
    polaroid(im,'games',B_GAM,int(lerp(710,250)),int(lerp(800,930)),int(lerp(300,300)),6,g,T_PER-0.05,cap='Permainan',al=fade)
    ex,ey,ew=lerp(472,262),lerp(800,770),lerp(330,300)
    ex,ey,ew=ex+(540-ex)*u,ey+(820-ey)*u,ew+(470-ew)*u
    polaroid(im,'explore',B_EXP,int(ex),int(ey),int(ew),-2*(1-u),g,T_EKS-0.05,cap='Eksplorasi')
    if g<T_YANG-0.1: ctag(im,'SEMUA SUDAH JALAN',540,525,g,T_SEM-0.05,GREEN,WHITE,36)
    pp=panel(im,700,600,330,470,g,wt('masih',28)+0.1,fill=LIFT,al=fade)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((165,56),'masih berubah',font=font(34,'Bold'),fill=YEL,anchor='mm')
        for k,(t,kind,l1,l2) in enumerate(((T_FIT,'wrench','fitur','ditambah'),(T_DAT,'magnifier','data','diperiksa'))):
            if g<t-0.05: break
            yy=150+k*170; q=eb((g-t+0.05)/0.4); r=int(46*cl(q,0.05,1.1))
            d.ellipse((70-r,yy-r,70+r,yy+r),fill=YEL); icon10(d,kind,70,yy,r*0.5,INK,YEL)
            d.text((132,yy-22),l1,font=font(40,'Bold'),fill=WHITE,anchor='lm')
            d.text((132,yy+24),l2,font=font(34,'Bold'),fill=SOFT,anchor='lm')
        LY.note('card','masih berubah',(x,y,x+330,y+470),g); pa_sh(im,L,x,y,a)
    return im
# ------------------------------------------------------------------ S5  32.25 - 40.75  Bejelujor, Tujuman, Merangkai: fitur baru lahir belakangan ini. / Usaha pun terus diisi warga. / Tiap pekan bisa ada kejutan.  (PIP)
# beats: 32.46 box on Bejelujor + BARU, 33.0 push to Permainan, 33.28 box Tujuman, 34.06 box Merangkai, 34.9 title
# swaps (fitur baru lahir), 36.6 push to the Usaha list, 37.8 box on the subtitle, 38.98 KEJUTAN sticker, 40.0 burst
T_BEJ=wt('bejelujor'); T_TUJ=wt('tujuman'); T_MER=wt('merangkai'); T_NAV5A=T_TUJ-0.3
T_USA=wt('usaha',36.5); T_NAV5B=T_USA-0.25; T_TIAP=wt('tiap')
def S5(g):
    ts=BND[5]; im=bg4(g,'teal')
    hswap(im,[(ts+0.1,'Fitur baru lahir',66),(T_USA-0.1,'Usaha terus diisi warga',58),(T_TIAP-0.1,'Tiap pekan ada kejutan',58)],540,HY,g)
    fa=lambda: sshot('explore',V_EXP)
    fb=lambda: sshot('games',V_GAM)
    fc=lambda: sshot('listing',V_LST)
    scr=vnav(g,T_NAV5B,lambda: vnav(g,T_NAV5A,fa,fb,'push',0.3),fc,'push',0.3)
    mphone(im,g,ts,scr,slide=False)
    if g<T_NAV5A: mark(im,g,T_BEJ-0.05,T_NAV5A-0.05,BEJ,'box')
    elif g<T_NAV5B:
        mark(im,g,T_TUJ-0.05,T_NAV5B-0.05,TUJ,'box')
        mark(im,g,T_MER-0.05,T_NAV5B-0.05,MER,'box')
    else: mark(im,g,wt('diisi')-0.1,ts+8.4,SUB,'box')
    if T_BEJ-0.05<=g<T_NAV5B: ctag(im,'3 FITUR BARU',540,520,g,T_BEJ-0.05,(232,58,58),WHITE,36)
    sticker(im,'KEJUTAN!',700,620,g,T_TIAP+0.6,-8,YEL,INK,54)
    burst(im,700,620,g,wt('kejutan'),12,240)
    return im
# ------------------------------------------------------------------ S6  40.75 - 45.85  RINO: Terus kenapa nggak dibuang saja labelnya, Ketua? / Dipasang justru untuk jujur.  (L4 split)
# beats: 40.75 lockup right, 40.85 Rino bubble, 41.7 BUANG? sticker, 42.4 badge shakes, 43.63 strike, 44.22 medal JUJUR,
# 44.94 burst
T_BUANG=wt('dibuang'); T_DIP=wt('dipasang'); T_JUS=wt('justru'); T_JUJ=wt('jujur')
def S6(g):
    ts=BND[6]; im=bg4(g,'plum')
    sh=4*math.sin(g*40)*math.exp(-((g-42.5)/0.35)**2)
    head_bar(im,670,600,420,170,g,ts-0.2)
    bc=lockup(im,670+sh,600,60,g,ts-0.1,bscale=1.4,glow=0.4)
    sticker(im,'BUANG?',690,780,g,T_BUANG,8,(232,58,58),WHITE,46,t_out=T_DIP+0.05,strike=T_DIP-0.3)
    pp=panel(im,680,700,300,340,g,T_DIP+0.1,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.polygon([(110,0),(150,90),(190,0)],fill=(232,58,58)); d.polygon([(150,90),(120,0),(180,0)],fill=(190,40,46))
        d.ellipse((60,80,240,260),fill=YEL,outline=WHITE,width=6)
        d.text((150,170),'JUJUR',font=font(46,'Bold'),fill=INK,anchor='mm')
        d.text((150,300),'bukan aib',font=font(32,'Bold'),fill=WHITE,anchor='mm')
        LY.note('card','medali',(x,y,x+300,y+340),g); pa_sh(im,L,x,y,a)
    burst(im,680,870,g,T_JUJ,14,280)
    say(im,'Kenapa nggak dibuang saja labelnya, Ketua?',g,wt('terus',40.8)-0.1,wt('ketua',42.5,end=True),w=430)
    return im
# ------------------------------------------------------------------ S7  45.85 - 54.88  Kalau ada yang berubah atau salah, itu wajar. / Ketik salah, data kurang pas, aplikasi ngadat: laporkan. / Laporanmu jadi bahan perbaikan.  (PIP)
# comp_audit: isi 14 persen di 51.3 dtk karena layar Eksplorasi bertema gelap (catatan 16); PIP + loupe sudah maksimal.
# beats: 45.99 title, 47.94 WAJAR chip, 48.95 title Ketik salah?, 49.84 title + box Usulkan perubahan + tap,
# 50.7 push to Eksplorasi, 50.88 title, 51.38 box on the kritik card, 52.0 Laporkan! + tap, 52.92 title, 54.06 burst
T_WAJ=wt('wajar'); T_KET=wt('ketik'); T_DATA7=wt('data',49.5); T_APL7=wt('aplikasi',50.5); T_LAP=wt('laporkan')
T_TAP7A=wt('pas',50)+0.15; T_NAV7=T_APL7-0.2; T_TAP7B=T_LAP+0.25; T_LAPM=wt('laporanmu'); T_PERB=wt('perbaikan')
def S7(g):
    ts=BND[7]; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Ada yang salah?',64),(T_KET-0.1,'Ketik salah?',64),(T_DATA7-0.1,'Data kurang pas?',62),
              (T_APL7-0.1,'Aplikasi ngadat?',62),(T_LAP-0.1,'Laporkan!',70),(T_LAPM-0.1,'Bahan perbaikan',64)],540,HY,g)
    fa=lambda: sshot('detail2',V_DET,(),[(T_TAP7A,LOC.centre(UPR))],g)
    fb=lambda: sshot('explore',V_KRT,(),[(T_TAP7B,KRT_TAP)],g)
    mphone(im,g,ts,vnav(g,T_NAV7,fa,fb,'push',0.3),taps=[T_TAP7A,T_TAP7B])
    if g<T_NAV7: mark(im,g,T_DATA7-0.05,T_NAV7-0.05,UPR,'box')
    else: mark(im,g,wt('ngadat')-0.05,T_LAPM+0.6,KRT,'box')
    loupe(im,'explore',KRT_T,g,T_NAV7+0.35,T_PERB+0.4,540,700,scale=3.0,maxw=680,src='phone')
    if g<T_KET-0.1: ctag(im,'itu wajar',540,520,g,T_WAJ-0.05,YEL,INK,40)
    burst(im,540,480,g,T_PERB,12,260)
    return im
# ------------------------------------------------------------------ S8  54.88 - 57.95  BETUL APA BETUL? + BETULLL!  (L3; match: the report card shrinks into the chip)
def S8(g):
    ts=BND[8]; im=bg4(g,'plum')
    if g<ts+0.45:                                    # the kritik card from S7 folds into the BETUL chip
        u=eio3((g-ts)/0.45); w=int(560-(560-300)*u); h=int(120-(120-70)*u)
        L=glass(max(40,w),max(30,h),24,LIFT).copy(); d=ImageDraw.Draw(L)
        d.text((L.width//2,L.height//2),'Punya kritik atau saran?',font=_fit('Punya kritik atau saran?',34,L.width-30),fill=WHITE,anchor='mm')
        pa(im,L,int(472-L.width/2),int(880+(CY-880)*u-L.height/2),1-u)
    betul(im,g,wt('betul',54.9),BETUL_T)
    return im
# ------------------------------------------------------------------ S9  57.95 - 68.35  SANTRI: Kapan labelnya hilang, Ketua? / Saat versi final dirilis, Santri. / Di kode aplikasi, label memang hanya untuk versi uji. / Versi final: bersih, tanpa label.  (L1)
# beats: 57.95 lockup, 58.05 Santri bubble, 59.89 title, 60.58 FINAL tag, 62.27 code card, 63.22 label row lit,
# 64.46 isStaging lit + tag, 65.85 card leaves, 66.52 the badge flies off, 67.49 real header without badge + TANPA LABEL
T_SAAT=wt('saat'); T_FIN9=wt('final',60); T_KODE=wt('kode'); T_LBL9=wt('label',63); T_UNTUK=wt('untuk',64)
T_VF=wt('versi',65.7); T_BERS=wt('bersih'); T_TANPA=wt('tanpa',67)
B9=(84,880,880,1040); KS9=[(T_TANPA-0.2,(204,124,1.95))]              # picwin: the real header (wordmark, no badge)
def S9(g):
    ts=BND[9]; im=bg4(g,'teal')
    hswap(im,[(ts+0.1,'Kapan labelnya hilang?',58),(T_SAAT-0.1,'Saat versi final',64),(T_KODE-0.1,'Di kode aplikasi',64),
              (T_VF-0.1,'Versi final: bersih',64)],540,HY,g)
    fly=eio3((g-T_BERS)/0.7) if g>=T_BERS else 0.0
    cxl,cyl,hl=600,600,70
    head_bar(im,cxl,cyl,520,150,g,ts-0.2)
    bc=lockup(im,cxl,cyl,hl,g,ts-0.1,chip=(g<T_BERS),glow=0.3)
    if g>=T_BERS and fly<1:                                              # the badge comes off and flies away
        br=lockup_geom(cxl,cyl,hl)[1]; bx=(br[0]+br[2])/2+fly*320; by=(br[1]+br[3])/2-fly*260
        beta_at(im,bx,by,(br[3]-br[1])*(1+0.6*fly),g,1-fly,fly*160)
    ctag(im,'FINAL',820,700,g,T_FIN9,YEL,INK,34) if g<T_KODE else None
    out=cl((g-(T_VF-0.15))/0.3)
    pp=panel(im,580,700,560,250,g,T_KODE-0.05,fill=LIFT,al=1-out)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((36,44),'flavors.dart',font=font(30,'Bold'),fill=SOFT,anchor='lm')
        if g>=T_LBL9-0.05: d.rounded_rectangle((22,90,538,146),radius=14,fill=(255,206,40,60))
        d.text((36,118),'isBeta => isStaging',font=font(40,'Bold'),fill=WHITE,anchor='lm')
        if g>=T_UNTUK-0.05:
            d.rounded_rectangle((22,170,538,226),radius=28,fill=YEL)
            d.text((280,198),'label hanya di versi uji',font=font(32,'Bold'),fill=INK,anchor='mm')
        LY.note('card','kode',(x,y,x+560,y+250),g); pa_sh(im,L,x,y,a)
    if g>=T_TANPA-0.2:
        picwin(im,V2.src('explore'),g,KS9,B9,T_TANPA-0.2)
        ctag(im,'TANPA LABEL',472,820,g,T_TANPA,GREEN,WHITE,40)
    say(im,'Kapan labelnya hilang, Ketua?',g,wt('kapan')-0.1,wt('ketua',59,end=True),w=430)
    return im
# ------------------------------------------------------------------ S10  68.35 - end  KEPROK ATUH! -> CTA + Fitur apa yang kamu tunggu?; loops to the hook lockup
CTA=dict(screen=lambda: sshot('explore',V_KRT),confetti_t=wt('keprok'),title='Ikut menguji SambasKu',
         title_t=wt('anggap')-0.1,chip='Punya kritik atau saran?',chip_t=wt('aplikasi',73)-0.05,
         comment=(wt('fitur',75.5),wt('tulis',77.9),'Fitur apa yang','kamu tunggu?'),loop=dict(draw=hook_draw))
def S10(g): return keprok(g,BND[10],wt('keprok'))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10]

TRANS={1:'match',2:'stack',3:'cut',4:'whip',5:'match',6:'glitch',7:'stack',8:'match',9:'whip',10:'cut'}
SFX=[
    [T_LAB+0.02,'pop',-6],                             # ring on the label
    [T_BETA0,'impact',-6],                             # BETA? lands
    [T_VIR,'glitch',-6],                               # logo "kena virus"
    [6.0,'crowd_laugh',-6],                            # penonton tertawa
    [T_BUKAN+0.05,'scratch',-6],                       # VIRUS? dicoret
    [T_TANDA,'sparkle',-6],                            # masih tumbuh
    [BND[1]+0.05,'whoosh',-6],                         # badge flies to the centre (match)
    [T_BETA1,'pop',-4],                                # BETA = versi uji
    [T_VERSI1,'riser',-8],
    [wt('dikembangkan'),'blip',-6],
    [wt('belum',18),'boing',-6],                       # belum final
    [T_INAMA,'chime',0],                               # INAMA SYUDUDU!
    [T_OOH,'crowd_ooh',0],
    [T_SEM,'success',-4],                              # semua sudah jalan
    [T_FIT,'pop',-6],[T_DAT,'pop',-6],
    [T_FLY4,'whoosh',-8],                              # print -> phone (match)
    [T_BEJ+0.05,'blip',-6],[T_TUJ,'blip',-8],[T_MER,'blip',-8],
    [T_NAV5B+0.1,'paper',-6],                          # daftar Usaha
    [T_TIAP+0.6,'kaching',-4],                         # kejutan
    [T_BUANG,'boing',-4],                              # BUANG? (lelucon)
    [T_DIP,'scratch',-6],                              # dicoret
    [T_JUJ,'chime',-4],                                # JUJUR
    [T_WAJ,'pop',-6],
    [T_LAP,'success',-4],                              # laporkan
    [BND[8]+0.05,'whoosh',-8],                         # card -> chip (match)
    [BETUL_T,'crowd_betul',0],                         # penonton: BETULLL!
    [T_FIN9,'pop',-6],
    [T_KODE,'paper',-6],                               # kartu kode
    [T_UNTUK,'blip',-6],
    [T_BERS,'whoosh',-4],                              # badge lepas
    [T_TANPA,'sparkle',-4],                            # tanpa label
    [wt('keprok')-0.05,'claps',0],                     # KEPROK ATUH!
    [wt('keprok')+0.2,'crowd_cheer',0],
    [CTA_T+0.35,'swell',0],
]
def _cover_screen():
    """cover phone: the real Eksplorasi screenshot with the badge drawn where the staging build puts it (BrandWordmark
    geometry measured on the screenshot's own wordmark); noted in narasi.md produksi"""
    s=V2.src('explore').copy(); a=np.asarray(s.crop((0,80,330,170)).convert('L'))
    ys,xs=np.where(a>120); x1,y0,y1=int(xs.max()),80+int(ys.min()),80+int(ys.max())
    h=y1-y0; L=beta_img(h*13/28); s.paste(L,(int(x1+h*4/28),y0),L)
    return s.resize((SW,SH),Image.LANCZOS)
COVER=dict(title=['Logo SambasKu','kena virus?'],chip='label BETA',bg='maroon',screen=_cover_screen,pose='gufron_point',t=0.55)

kit(globals(), 'scene_main')
