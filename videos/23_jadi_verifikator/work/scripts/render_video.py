"""Episode 23_jadi_verifikator: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/23_jadi_verifikator/:
  python work/scripts/render_video.py frames 3.5 12.0 --guides --marks     stills + safe-zone audit + indicator check
  python work/scripts/render_video.py hook                                 the first 3 s: who, which face, words, motion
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
import props as PR

# ------------------------------------------------------------------ narration and screens
# Narration = Tuan's ElevenLabs take (one composed file). tighten saved 2.7 s (94.9 -> 92.0 s).
# asr.json: Whisper turbo; "Betul lah Pak Betul", "Ya bayak", "kamu sambas" fixed to the script (asr_whisper.json = Whisper as it was).
# speakers.py 1:santri 3:napi 9:santri 16:rino 21:napi 24:santri
# Screens: five stills from Tuan (profil, form, peran, profil_v, area). Face + name on profil_v burned.
# Lower form, pending and approved status are REDRAWN (engine/mockui.py) with ARB text: the still only caught the top of the form,
# and dialect chips are no longer on the staging form (submit still sends dialect umum).
LIFT=(36,58,128,236)

def wcard(im,txt,cx,cy,w,al=1.0,rot=0.0,fill=LIFT,tc=WHITE,sz=None,g=0.0):
    """episode hero: a glass word-proposal card"""
    if al<=0.01 or w<20: return
    h=int(w*0.38); L=glass(int(w),h,int(h*0.28),fill).copy(); d=ImageDraw.Draw(L)
    d.text((L.width//2,h//2),txt,font=_fit(txt,sz or int(h*0.42),w-28),fill=tc,anchor='mm')
    if abs(rot)>0.3: L=L.rotate(rot,resample=Image.BICUBIC,expand=True)
    pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2),al)
    LY.note('card','usulan',(int(cx-L.width/2),int(cy-L.height/2),int(cx+L.width/2),int(cy+L.height/2)),g)

def badge(im,cx,cy,s,g,t0,al=1.0):
    """checked shield, the verifier badge that travels from the stamp to Santri"""
    if g<t0 or al<=0.01: return
    p=eb((g-t0)/0.45); r=int(s*cl(p,0.05,1.08)*al)
    if r<8: return
    d=ImageDraw.Draw(im,'RGBA')
    icon(d,'shield',cx,cy,r*0.55,YEL,(14,26,72))
    glyph(d,'check',cx,cy+4,r*0.22,(14,26,72),YEL)
    LY.note('icon','badge',(cx-r,cy-r,cx+r,cy+r),g)

JADI=ui('profil','Jadi verifikator'); JADI_TAP=tap_at('profil','Jadi verifikator')
JADI_TXT=(18,1016,280,1066)  # icon + both words; mode=text alone boxed only "Jadi" on the zoomed phone
V_PROF=view_on('profil',JADI,zoom=1.05,frac=0.45,wide=True)
NAMA=ui('form','Nama lengkap',mode='text',pad=12); HP=ui('form','Nomor HP',mode='text',pad=12)
ALM=ui('form','Alamat',mode='text',pad=12,nth=0); SOS=ui('form','Media sosial (minimal 1)',mode='text',pad=12)
V_FORM=view_on('form',NAMA,zoom=1.15,frac=0.32,wide=True)
V_FORM2=view_on('form',SOS,zoom=1.15,frac=0.38,wide=True)
DIA=ui('form2','Dialek yang dikuasai',mode='text',pad=14); ALAS=ui('form2','Alasan',mode='text',pad=14)
V_DIA=view_on('form2',DIA,zoom=1.15,frac=0.32,wide=True)
TINJ=ui('tinjau','Pengajuan sedang ditinjau',mode='text',pad=14); V_TINJ=view_on('tinjau',TINJ,zoom=1.1,frac=0.35,wide=True)
SETU=ui('setuju','Pengajuan disetujui',mode='text',pad=14); MASUK=ui('setuju','Masuk ulang'); MASUK_TAP=tap_at('setuju','Masuk ulang')
V_SETU=view_on('setuju',SETU,zoom=1.1,frac=0.38,wide=True)
AREA=ui('profil_v','Area Verifikator',mode='text',pad=12); AREA_SUB=ui('profil_v','Ada usulan yang menunggu',mode='text',pad=10)
V_AREA=view_on('profil_v',AREA,zoom=1.2,frac=0.48,wide=True)
ANTRI=ui('area','Mulai tinjau',mode='text',pad=12); V_ANTRI=view_on('area',ANTRI,zoom=1.15,frac=0.32,wide=True)
SYARAT=ui('peran','Syarat mengajukan',mode='text',pad=12); V_SYARAT=view_on('peran',SYARAT,zoom=1.2,frac=0.4,wide=True)

# ------------------------------------------------------------------ knobs
BG_GRID='lines'
SMOOTH_MOTION=True
ACTING=True
CROWD='stadium'
CTA_T=82.55
SUN={3,11}
PIP={6,7,9}
HOLD=[]
MUSIC_DIP=[(10.4,11.1),(28.5,31.1),(34.9,36.5),(80.8,82.4)]
CALM=[]
DUO=[(0.0,10.85),(34.95,36.45),(60.30,65.70),(77.31,80.85)]
POPOUT=[(8.0,10.6),(61.0,63.0)]
READ=[(47.4,50.6),(51.6,55.4),(56.4,59.5),(70.4,72.4)]
PUNCH=[(1.85,0.04),(13.2,0.035),(22.9,0.035),(35.2,0.04),(42.2,0.03),(73.5,0.035)]
CAP_KEEP=[lt(0,0.35), lt(23,0.4)]
SFX_MAX_PM=38
CROWD_FRONT=[('baim',0),('ibnul',1),('arman',0),('enggar',1)]
CROWD_BACK=[('baim',1),('arman',1),('enggar',0)]
GAZE=[(4.8,7.3,0.35,0.05)]; LGAZE=[(0.0,4.3,-0.2,0.0)]
CUES=mk_cues([(t,'gufron_'+p,0) for t,p in [
 (0.0,'arms'),(4.82,'open'),(7.85,'think'),(11.19,'open'),(15.0,'point'),(18.07,'open'),
 (24.25,'point'),(27.51,'open'),(31.14,'arms'),(35.07,'point'),(36.76,'open'),(40.92,'point'),
 (47.05,'point'),(51.24,'open'),(56.21,'point'),(60.30,'arms'),(63.26,'open'),(66.11,'point'),
 (67.97,'open'),(73.14,'point'),(77.31,'arms'),(81.19,'open'),(82.81,'point'),(86.95,'open')]])
LCUES=mk_cues([(0.0,'santri_open',1),(4.82,'santri_open',1),(7.85,'napi_open',1),
 (31.14,'santri_think',1),(60.30,'rino_open',1),(77.31,'napi_point',1)])
REACT=[(1.9,'proud'),(6.2,'laugh'),(9.9,'laugh'),(13.3,'sparkle'),(19.0,'sparkle'),
       (23.1,'sparkle'),(35.2,'jump'),(42.2,'sparkle'),(50.0,'sparkle'),(65.0,'sparkle'),
       (73.5,'sparkle'),(80.0,'laugh')]
LREACT=[(0.4,'proud'),(3.4,'worried'),(8.0,'confused'),(31.4,'worried'),(33.2,'worried'),
        (60.5,'shock'),(77.8,'proud')]

# ------------------------------------------------------------------ S0  hook poster L1 teal
# beats: 0 card already dropping + stamp, 1.80 DISETUJUI, 3.23 SIAPA YANG PERIKSA, 4.82 neighbour house,
# 7.85 Napi + notes, 9.9 laugh
def hook_draw(im,g,t0):
    p=eb((g-t0)/0.4)
    if p<0.02: return
    y=720+18*math.sin(g*7)
    wcard(im,'usulanku',472,y,int(480*cl(p,0.08,1.05)),cl(p*2),sz=56)
    sticker(im,'DISETUJUI',620,y-70,g,t0+0.05,rot=-12,sz=42,sfx=False)

def S0(g):
    im=bg4(g,'teal')
    kwords(im,[[('SIAPA',0.0),('YANG',0.12)],[('PERIKSA?',0.28)]],540,340,72,g,keys={'PERIKSA?'})
    drop=eio3(cl(g/0.55)); cy=560+160*drop+10*math.sin(g*6)
    wcard(im,'usulanku',472,cy,500,1.0,rot=-4+8*drop,sz=58)
    if g>=1.55:
        sticker(im,'DISETUJUI',640,cy-90,g,1.55,rot=-14,sz=52)
    if g>=4.7:
        d=ImageDraw.Draw(im,'RGBA'); icon(d,'house',168,980,46,YEL,(8,40,42))
        LY.note('icon','house',(110,920,230,1040),g)
    if g>=7.85:
        for i,yy in enumerate((900,940,980)):
            u=cl((g-7.85-i*0.12)/0.35)
            if u>0:
                nx=200+40*i+18*math.sin(g*8+i); ny=yy-30*u
                d=ImageDraw.Draw(im,'RGBA'); glyph(d,'note',nx,ny,16,YEL,(8,40,42))
    if g>=2.05: say(im,'Siapa yang memeriksa?',g,2.05,4.30,w=430)
    if g>=7.85: say(im,'Yang tiap pagi nyetel dangdut itu?',g,7.85,10.65,w=460)
    return im

# ------------------------------------------------------------------ S1  L3 kinetic navy  match: stamp -> badge
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    badge(im,472,620,220,g,ts+0.05)
    kinetic(im,'VERIFIKATOR',472,860,92,g,lw(3,'namanya')-0.05,YEL)
    if g>=lw(4,'memeriksa'):
        ctag(im,'MEMERIKSA USULAN',472,1020,g,lw(4,'memeriksa'),sz=40)
    return im

# ------------------------------------------------------------------ S2  L4 split plum: three fates
def S2(g):
    ts=BND[2]; im=bg4(g,'plum')
    hswap(im,[(ts+0.08,'Tiga nasib usulan',62),(lw(6,'arti')-0.05,'Arti tetap akurat',62)],472,HY,g)
    labs=[('DISETUJUI',lw(5,'tepat'),GREEN),('DITOLAK',lw(5,'kurang'),RED2),('DIKOREKSI',lw(5,'hampir'),YEL)]
    xs=(200,472,745)
    for i,(lab,t0,col) in enumerate(labs):
        pp=panel(im,xs[i],620,200,280,g,ts+0.08+i*0.12,fill=LIFT)
        if not pp: continue
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((100,70),'kata',font=font(36,'Bold'),fill=WHITE,anchor='mm')
        d.text((100,130),'usulan',font=font(28,'Medium'),fill=(196,208,240),anchor='mm')
        if g>=t0:
            d.text((100,210),lab,font=font(26,'Bold'),fill=col,anchor='mm')
        LY.note('card',lab,(x,y,x+200,y+280),g); pa_sh(im,L,x,y,a)
        if g>=t0:
            d=ImageDraw.Draw(im,'RGBA')
            if i==0: glyph(d,'check',xs[i],560,22,GREEN,(22,12,46))
            elif i==1: icon(d,'cross',xs[i],560,22,RED2,(22,12,46))
            else: icon(d,'pencil',xs[i],560,22,YEL,(22,12,46))
    if g>=lw(6,'arti'):
        ctag(im,'arti · contoh · terjemahan',472,1040,g,lw(6,'arti'),sz=32)
    return im

# ------------------------------------------------------------------ S3  L3 sun BETUL
BETUL_T=lt(7,1)+0.12
def S3(g):
    im=bg4(g,'sun')
    betul(im,g,lw(7,'BETUL'),BETUL_T)
    return im

# ------------------------------------------------------------------ S4  L5 close-up maroon then YAK BAYAK
T_CU0=BND[4]; T_CU1=min(BND[4]+1.15, lw(8,'pintar'))
def S4(g):
    ts=BND[4]; im=bg4(g,'maroon')
    if g<T_CU1:
        closeup(im,'santri','worried',g,T_CU0,T_CU1)
        d=ImageDraw.Draw(im,'RGBA')
        d.polygon([(472,500),(400,560),(544,560)],fill=(40,20,28,180))
        d.rectangle((418,560,526,578),fill=(40,20,28,180))
    else:
        bigchip(im,'YAK BAYAK!',640,g,lw(9,'YAK'),96)
        burst(im,472,640,g,lw(9,'YAK'),16,320)
        if g>=lw(9,'YAK'):
            d=ImageDraw.Draw(im,'RGBA')
            d.line((400,540,544,620),fill=RED2,width=10); d.line((544,540,400,620),fill=RED2,width=10)
    if T_CU1<=g<lw(9,'YAK')-0.05:
        say(im,'Tugas orang pintar bahasa?',g,T_CU1,lw(9,'YAK')-0.05,w=460)
    return im

# ------------------------------------------------------------------ S5  L1 teal: five proposals unlock the role
# beats: 36.76 warga, 40.92 syarat, 42.10 lima ticks, 44.13 disetujui/ditolak, 46.1 unlock
def S5(g):
    ts=BND[5]; im=bg4(g,'teal')
    hswap(im,[(ts+0.08,'Verifikator itu warga',60),(lw(11,'lima')-0.08,'Minimal lima usulan',60)],472,HY,g)
    n=0
    t_lima=lw(11,'lima')
    if g>=t_lima: n=min(5,1+int((g-t_lima)/0.55))
    ctag(im,'%d/5'%max(n,0) if n else '0/5',472,540,g,ts+0.1,sz=48)
    for i in range(5):
        # five slots from the start so the row stays the hero; labels tick in after "lima"
        t0=ts+0.12+i*0.08
        x=168+i*140; y=760
        pp=panel(im,x,y,128,168,g,t0,fill=LIFT)
        if pp:
            L,px,py,a=pp; d=ImageDraw.Draw(L)
            d.text((64,64),'usul',font=font(28,'Bold'),fill=WHITE,anchor='mm')
            if i in (1,3) and g>=lw(11,'ditolak'):
                d.text((64,118),'tolak',font=font(24,'Bold'),fill=RED2,anchor='mm')
            elif g>=t_lima+i*0.55:
                d.text((64,118),'kirim',font=font(24,'Bold'),fill=GREEN,anchor='mm')
            LY.note('card','u%d'%i,(px,py,px+128,py+168),g); pa_sh(im,L,px,py,a)
    opened=g>=lw(11,'saja')-0.05
    prop(im,'padlock',472,1000,160,g,ts+0.2,None,open_=opened,sfx='pop' if not opened else None)
    if opened: ctag(im,'Jadi verifikator',472,1100,g,lw(11,'saja'),sz=36)
    if g>=lw(10,'warga') and g<lw(11,'syaratnya'):
        ctag(im,'KAMU BISA MENGAJUKAN',472,1040,g,lw(10,'mengajukan'),sz=34)
    return im

# ------------------------------------------------------------------ S6  L6 PIP navy: Profil > Peran > Jadi verifikator
def S6(g):
    ts=BND[6]; im=bg4(g,'navy')
    htxt(im,'Profil, bagian Peran',540,HY,58,g,ts+0.1)
    tap_t=lw(12,'ketuk')+0.15
    wide(im,g,ts,sshot('profil',V_PROF,[(lw(12,'peran'),BND[7]-0.4,[ui('profil','Peran',mode='text',pad=12)])],[(tap_t,JADI_TAP)],g),
         taps=[tap_t])
    mark(im,g,lw(12,'jadi'),BND[7]-0.4,JADI_TXT,'box')
    return im

# ------------------------------------------------------------------ S7  L2 full phone plum: form then dialect + reason
def S7(g):
    ts=BND[7]; im=bg4(g,'plum')
    t_hp=lw(13,'nomor'); t_alm=lw(13,'alamat'); t_sos=lw(13,'media'); t_dia=lw(14,'dialek'); t_al=lw(14,'alasanmu')
    def form_a():
        keys=[(lw(13,'nama'),t_hp-0.05,[NAMA]),(t_hp,t_alm-0.05,[HP]),(t_alm,t_sos-0.05,[ALM]),(t_sos,t_dia-0.05,[SOS])]
        view=V_FORM if g<t_sos else V_FORM2
        return sshot('form',view,keys,(),g)
    def form_b():
        keys=[(t_dia,t_al-0.05,[DIA,ui('form2','Sambas Kota',mode='text',pad=12)]),
              (t_al,BND[8]-0.4,[ALAS])]
        return sshot('form2',V_DIA,keys,(),g)
    wide(im,g,ts,vnav(g,t_dia-0.05,form_a,form_b,'push',0.28))
    return im

# ------------------------------------------------------------------ S8  L4 split maroon: Rino + locked envelope
def S8(g):
    ts=BND[8]; im=bg4(g,'maroon')
    htxt(im,'Hanya untuk admin',472,HY,58,g,ts+0.1)
    pp=panel(im,250,640,300,340,g,ts+0.08,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((150,80),'Rino',font=font(36,'Bold'),fill=WHITE,anchor='mm')
        d.text((150,150),'nomor HP?',font=font(32,'Bold'),fill=YEL,anchor='mm')
        LY.note('card','rino',(x,y,x+300,y+340),g); pa_sh(im,L,x,y,a)
    if g>=lt(15,0.2): qbubble(im,250,560,g,lt(15,0.2),54)
    pp=panel(im,690,640,300,340,g,ts+0.18,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        icon(d,'mail',150,110,48,WHITE,(36,58,128))
        icon(d,'lock' if g<lw(16,'admin') else 'unlock',150,210,36,YEL,(36,58,128))
        d.text((150,280),'ADMIN',font=font(34,'Bold'),fill=YEL,anchor='mm')
        LY.note('card','amplop',(x,y,x+300,y+340),g); pa_sh(im,L,x,y,a)
    if g>=lw(16,'admin'):
        ctag(im,'tidak tampil di profil publik',472,1048,g,lw(16,'admin'),sz=30)
    say(im,'Nomor HP-ku tampil di profil?',g,lt(15,0.05),lt(15,1),w=420)
    return im

# ------------------------------------------------------------------ S9  L1 navy: admin decides, re-login, Area Verifikator
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    hswap(im,[(ts+0.08,'Admin yang memutuskan',58),(lw(18,'masuk')-0.05,'Masuk ulang',62),
              (lw(18,'area')-0.05,'Area Verifikator',58),(lw(19,'badge')-0.05,'Badge dan poin',60)],540,HY,g)
    t_ok=lw(18,'disetujui'); t_area=lw(18,'area'); t_badge=lw(19,'badge')
    def scr_tinjau(): return sshot('tinjau',V_TINJ,[(ts+0.3,t_ok-0.05,[TINJ])],(),g)
    def scr_setuju(): return sshot('setuju',V_SETU,[(t_ok,t_area-0.05,[SETU,MASUK])],[(lw(18,'ulang'),MASUK_TAP)],g)
    def scr_area(): return sshot('profil_v',V_AREA,[(t_area,t_badge-0.05,[AREA,AREA_SUB])],(),g)
    def scr_antri(): return sshot('area',V_ANTRI,[(t_badge,BND[10]-0.4,[ANTRI])],(),g)
    if g<t_ok: scr=scr_tinjau()
    elif g<t_area: scr=vnav(g,t_ok,scr_tinjau,scr_setuju,'fade',0.25)
    elif g<t_badge: scr=vnav(g,t_area,scr_setuju,scr_area,'push',0.28)
    else: scr=vnav(g,t_badge,scr_area,scr_antri,'push',0.28)
    taps=[lw(18,'ulang')] if t_ok<=g<t_area+0.4 else []
    wide(im,g,ts,scr,taps=taps)
    if g>=t_badge:
        badge(im,200,880,120,g,t_badge)
        n=min(6,int((g-lw(19,'poin'))/0.12)+1) if g>=lw(19,'poin') else 0
        if n: ctag(im,'+%d poin'%n,760,900,g,lw(19,'poin'),sz=36)
    if t_ok<=g<t_area: mark(im,g,lw(18,'ulang'),t_area-0.4,MASUK,'box')
    if t_area<=g<t_badge: mark(im,g,t_area,t_badge-0.4,AREA,'box')
    return im

# ------------------------------------------------------------------ S10  L4 split teal: nameplate joke
def S10(g):
    ts=BND[10]; im=bg4(g,'teal')
    htxt(im,'Tukang periksa',472,HY,62,g,ts+0.08)
    sticker(im,'TUKANG USUL',300,700,g,ts+0.12,rot=-8,sz=48,strike=lw(20,'jadi'))
    sticker(im,'TUKANG PERIKSA',560,860,g,lw(20,'periksa')-0.15,rot=6,sz=46)
    prop(im,'magnifier',700,700,140,g,lw(20,'jadi'),None)
    say(im,'Dari tukang usul jadi tukang periksa!',g,lt(20,0.05),lt(20,1),w=460)
    return im

# ------------------------------------------------------------------ S11  KEPROK + CTA, loop to the hook card
def hook_loop(im,g,t0):
    hook_draw(im,g,t0)
CTA=dict(screen=lambda: sshot('profil',V_PROF),confetti_t=lw(21,'keprok'),title='Ajukan diri',
         title_t=lw(22,'ajukan')-0.08,chip='jaga kamus Sambas',chip_t=lw(22,'jaga')-0.05,
         comment=(lw(23,'kamu'),lw(23,'tulis'),'Tukang usul atau','tukang periksa?'),
         loop=dict(draw=hook_loop))
def S11(g): return keprok(g,BND[11],lw(21,'keprok'))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11]

TRANS={1:'match',2:'stack',3:'whip',4:'cut',5:'match',6:'zoom',7:'stack',8:'glitch',9:'match',10:'whip',11:'cut'}
SFX=[
    [0.05,'whoosh',-8],[1.55,'stamp',-2],[3.23,'pop',-6],
    [7.9,'boing',-4],[9.95,'crowd_laugh',-4],
    [BND[1]+0.05,'pop',-6],[lw(3,'verifikator'),'chime',-2],
    [lw(5,'tepat'),'pop',-6],[lw(5,'kurang'),'thump',-6],[lw(5,'hampir'),'scratch',-6],
    [BETUL_T,'crowd_betul',0],
    [lw(9,'YAK')-0.35,'riser',-8],[lw(9,'YAK'),'chime',0],[lw(9,'YAK')+0.15,'crowd_ooh',0],
    [lw(11,'lima'),'tick',-6],[lw(11,'saja'),'success',-4],
    [lw(12,'ketuk')+0.15,'tap',-4],
    [lw(14,'dialek'),'pop',-6],
    [lt(15,0.1),'blip',-6],[lw(16,'admin'),'success',-6],
    [lw(18,'ulang'),'tap',-4],[lw(19,'badge'),'sparkle',-4],
    [lw(20,'jadi'),'scratch',-4],[lw(20,'periksa'),'pop',-4],
    [lw(21,'keprok'),'claps',0],[lw(21,'keprok')+0.2,'crowd_cheer',0],
    [CTA_T+0.35,'swell',0],[DUR-0.55,'stamp',-4],
]
COVER=dict(title=['Siapa yang','memeriksa?'],chip='Jadi verifikator',bg='teal',
           screen=lambda: sshot('profil',V_PROF),pose='gufron_point',t=0.55)

kit(globals(), 'scene_main')
