"""Episode 19_usaha: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/19_usaha/:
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
# Narration = ElevenLabs single take (v5, input/ElevenLabs_19_rapat.wav, 75.9 s; original in input/asli/), tightened
# with --keep 35.7 so the 1.36 s crowd pause after "BETUL APA BETUL?" stays. Whisper heard every word (171).
# speakers.py 2:arman 9:arman 17:arman 23:santri 27:arman (Gufron main). Times were remapped line by line from
# the v4 VoiceStudio timeline (old speakers.json -> new). Screens: six screenshots (work/roles.json),
# no recording. Drawn pieces (S3 button, S6 claim sheet + Usaha saya, S9 map prompt, S10 Foto usaha page) use the
# app's ARB text (skill/app_facts.md) because those screens were never captured; noted in narasi.md produksi.
BG_GRID='lines'
# mood per scene: 0 maroon, 1 navy, 2 plum, 3 teal, 4 teal, 5 plum, 6 plum, 7 maroon, 8 teal, 9 navy, 10 plum,
# 11 teal, 12 sun. Audit: S1 isi kecil karena intro PIP cuma ponsel + judul; S7 close-up sengaja kosong
# (adegan sparse, --sparse 7 saat comp_audit stills). S4 isi 17 persen: layar form memang gelap, PIP + judul sudah
# maksimal; median 30 persen PASS.  layout: 0 L1 poster, 1 L6 (PIP), 2 L3, 3 L4, 4 L6 (PIP), 5 L3, 6 L4, 7 L5, 8 L2, 9 L6 (PIP,
# drawn map), 10 L6 (PIP), 11 L1, 12 L1 (CTA). 2, 3, 6, 8 have no headline (layout variety, audit C).
CTA_T=68.46                       # iris into the closing card: the pause before "Ayo, isi daftar usaha Sambas"
SUN={12}
PIP={1,4,9,10}
BETUL_T=35.12                     # the crowd answers in the 1.36 s after "BETUL APA BETUL?"
HOLD=[]
MUSIC_DIP=[(7.03,7.83),(35.05,36.31),(48.28,49.62),(67.4,68.48)]   # laugh, BETULLL, INAMA + ooh, KEPROK
SFX_MAX_PM=38
CAP_KEEP=[1.02,74.82]               # the hook line (poster) and "Tulis di komentar" keep their caption
DUO=[(-0.5,10.09),(23.02,27.95),(61.82,67.3)]   # Arman (hook), Arman (usulan), Santri (warga sebelah)
READ=[(16.28,17.41),(40.23,41.87)]
CROWD_FRONT=[('baim',0),('napi',1),('santri',0),('arman',1)]
CROWD_BACK=[('rino',0),('enggar',1),('ibnul',1)]
CUES=mk_cues([(0.0,'gufron_arms',1),(3.45,'gufron_open',0),(7.42,'gufron_point',0),(10.35,'gufron_open',0),
    (12.79,'gufron_point',0),(13.99,'gufron_arms',0),(15.32,'gufron_open',0),(18.11,'gufron_think',0),
    (20.35,'gufron_open',0),(23.18,'gufron_arms',1),(25.32,'gufron_open',0),(28.03,'gufron_point',0),
    (31.61,'gufron_open',0),(34.02,'gufron_point',0),(36.46,'gufron_open',0),(39.1,'gufron_point',0),
    (42.4,'gufron_arms',0),(45.51,'gufron_think',0),(48.31,'gufron_open',0),(49.76,'gufron_arms',0),
    (52.04,'gufron_point',0),(55.66,'gufron_open',0),(59.11,'gufron_point',0),(61.95,'gufron_open',0),
    (64.18,'gufron_arms',0),(67.4,'gufron_point',0),(68.6,'gufron_open',0)])
LCUES=mk_cues([(0.0,'arman_point',1),(23.02,'arman_open',1),(45.36,'arman_think',1),(61.82,'santri_open',1)])
REACT=[(7.16,'laugh'),(14.34,'sparkle'),(21.52,'jump'),(37.99,'sparkle'),(42.4,'sparkle'),(48.31,'jump'),
       (51.6,'sparkle'),(54.16,'sparkle'),(57.67,'sparkle'),(64.18,'jump'),(68.66,'jump')]
LREACT=[(3.45,'confused'),(45.59,'shock'),(61.95,'sparkle')]
PUNCH=[(1.5,0.04),(21.6,0.045),(28.37,0.03),(37.94,0.035),(48.36,0.045),(54.25,0.035),(60.74,0.03)]   # >= 6 s apart

# ------------------------------------------------------------------ 19: pieces
USA=ui('explore','Usaha'); USA_TAP=LOC.centre(USA)
SUB=ui('listing','UMKM dan jasa lokal di Sambas'); SRCH=ui('listing','Cari usaha atau jasa')
LST_T=ui('listing','Usaha',mode='text')
V_EXP=view_on('explore',USA,frac=0.5,wide=True)
V_LST=view_on('listing',span(LST_T,SUB),frac=0.15,wide=True)
V_LST2=(294,640,1.05)             # S2: the short list itself (cards 786-1235)
NAME4=ui('form','Nama usaha')                                  # below-label field
KAT4=span(ui('form','Kategori'),ui('form','Belum dipilih',nth=0),pad=4)
HP4=ui('form','No. HP',mode='below')
FOTO4=ui('form2','Tambah',nth=0)                               # the media picker row
ISA6=ui('detail2','Ini usaha saya',mode='text'); D2F=ui('detail2','Tambah foto',mode='text')
UPR11=ui('detail2','Usulkan perubahan',mode='text')
KS6=[(BND[6],(175,925,1.15))]                                  # left picwin: the Aksi band around "Ini usaha saya"
KS11=[(BND[11],(175,930,1.25))]                                # left picwin: "Usulkan perubahan"
LIFT=(36,58,128,236)             # drawn panels a touch lighter than the app so comp_audit reads them as content (note 16)
def hook_draw(im,g,t0):
    """frame 0 / loop-back: a warung card that is not in any list yet, a '?' bubble over it"""
    L=glass(560,360,30,LIFT).copy(); d=ImageDraw.Draw(L)
    d.ellipse((64,64,184,184),fill=YEL); icon(d,'house',124,124,34,INK,YEL)
    d.text((216,100),'warung',font=font(54,'Bold'),fill=WHITE,anchor='lm')
    d.text((216,158),'di kampungmu',font=font(34,'Bold'),fill=SOFT,anchor='lm')
    p=eb((g-t0)/0.4)
    if p<0.02: return   # CTA loop-back starts mid-frame; p any smaller would resize to 0x0
    sw=1+0.02*math.sin(g*2.2)
    L=L.resize((int(560*p*sw),int(360*p*sw)),Image.LANCZOS)
    x=472-L.width//2; y=int(860-L.height//2-(1-p)*60)
    pa_sh(im,L,x,y,cl(p*2.5)); LY.note('card','warung',(x,y,x+L.width,y+L.height),g)
    qbubble(im,830,650,g,t0+0.5)
def foto_page():
    """S10 sheet: the drawn 'Foto usaha' page (never captured; ARB text)"""
    sc=Image.new('RGB',(SW,SH),(13,17,30)); d=ImageDraw.Draw(sc)
    d.text((SW//2,74),'Foto usaha',font=font(40,'Bold'),fill=WHITE,anchor='mm')
    for k in range(4):                             # dashed empty-photo card
        d.line((36+k*(SW-72)//3,150,36+(k+1)*(SW-72)//3,150),fill=(120,130,170),width=4)
        d.line((36+k*(SW-72)//3,530,36+(k+1)*(SW-72)//3,530),fill=(120,130,170),width=4)
        d.line((36,150+k*380//3,36,150+(k+1)*380//3),fill=(120,130,170),width=4)
        d.line((SW-36,150+k*380//3,SW-36,150+(k+1)*380//3),fill=(120,130,170),width=4)
    d.ellipse((SW//2-54,290,SW//2+54,398),outline=YEL,width=6)
    icon(d,'camera',SW//2,344,26,YEL,(13,17,30))
    d.text((SW//2,580),'Belum ada foto dari pengunjung.',font=font(30,'Bold'),fill=WHITE,anchor='mm')
    d.text((SW//2,626),'Jadi yang pertama yuk.',font=font(30,'Bold'),fill=WHITE,anchor='mm')
    d.rounded_rectangle((SW//2-150,720,SW//2+150,796),radius=38,fill=YEL)
    d.text((SW//2,758),'Tambah foto',font=font(34,'Bold'),fill=INK,anchor='mm')
    return sc

# ------------------------------------------------------------------ S0  0 - 10.13  Warung paling enak di kampungmu, belum ada di aplikasi, kan? / Yaelah, orang sekampung sudah tahu semua.
def S0(g):
    im=bg4(g,'maroon')
    hook_draw(im,g,-0.45)
    kwords(im,[[('WARUNG',-0.45),('ENAK',wt('enak'))],[('BELUM',wt('belum')),('TERCATAT?',wt('aplikasi')+0.05)]],
           540,330,84,g,keys={'BELUM','TERCATAT?'})
    say(im,'Yaelah, Ketua, orang sekampung sudah tahu semua!',g,wt('yaelah')-0.15,wt('semua',6,end=True),w=470)
    return im
# ------------------------------------------------------------------ S1  10.13 - 17.87  Muridku sekalian, ini Usaha. Buka Eksplorasi, ketuk ubin Usaha. Daftar UMKM dan jasa lokal Sambas.  (PIP)
T_KET1=wt('ketuk',13.5); T_TAP1=T_KET1+0.35; T_BUKA=wt('buka',12.3); T_PUSH=T_TAP1+0.32; T_DAFT=wt('daftar',14.9); T_SRCH=wt('jasa',16.2)
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Buka Eksplorasi',64),(T_KET1-0.1,'Ketuk ubin Usaha',60),(T_DAFT-0.15,'Daftar UMKM dan jasa',58)],540,HY,g)
    fa=lambda: sshot('explore',V_EXP,(),[(T_TAP1,USA_TAP)],g)
    fb=lambda: sshot('listing',V_LST)
    mphone(im,g,ts,vnav(g,T_PUSH,fa,fb,'push',0.32),taps=[T_TAP1])
    if g<T_PUSH: mark(im,g,T_BUKA,T_PUSH-0.05,USA_TAP,'ring')   # QA: ring mulai saat "Buka Eksplorasi", bukan baru saat ketuk
    elif g<T_SRCH-0.1:
        mark(im,g,T_DAFT-0.1,T_SRCH-0.15,SUB,'box')
        loupe(im,'listing',SUB,g,T_DAFT+0.1,T_SRCH-0.2,540,950,scale=2.6,maxw=640,src='phone')   # maxw 640: x1 860 <= BTN_RIGHT 880
    else: mark(im,g,T_SRCH,BND[2]-0.25,SRCH,'box')
    return im
# ------------------------------------------------------------------ S2  17.87 - 23.02  Jujur, isinya masih sedikit. Makanya, episode ini butuh kamu.  (L3, no headline)
def S2(g):
    ts=BND[2]; im=bg4(g,'plum')
    mphone(im,g,ts,sshot('listing',V_LST2))
    sticker(im,'masih sedikit, nih!',680,760,g,wt('sedikit')-0.05,-8,YEL,INK,42)
    bigchip(im,'BUTUH KAMU',466,g,wt('butuh')-0.08)
    return im
# ------------------------------------------------------------------ S3  23.02 - 27.95  ARMAN: Aku usulkan warung favoritku, boleh? / Boleh banget! Ketuk Usulkan usaha.  (L4 split)
T_TAP2=wt('ketuk',26.2)+0.35
def S3(g):
    ts=BND[3]; im=bg4(g,'teal')
    pp=panel(im,680,700,380,300,g,ts-0.15,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.rounded_rectangle((40,80,340,166),radius=43,fill=YEL)
        d.text((190,123),'Usulkan usaha',font=font(36,'Bold'),fill=INK,anchor='mm')
        d.text((190,216),'di daftar Usaha',font=font(30,'Bold'),fill=SOFT,anchor='mm')
        LY.note('card','tombol usulan',(x,y,x+380,y+300),g); pa_sh(im,L,x,y,a)
        finger_at(im,680,700+123,g,T_TAP2)
    sticker(im,'warung favoritku',472,660,g,23.87,-6,YEL,INK,44)
    ychip(im,'Boleh banget!',472,466,g,wt('banget')-0.05,46)
    say(im,'Aku usulkan warung favoritku, boleh?',g,wt('aku',22.8)-0.1,wt('boleh',24.4,end=True),w=470)
    return im
# ------------------------------------------------------------------ S4  27.95 - 33.84  Isi nama, kategori, nomor HP, foto kalau ada. Usulan kamu diperiksa admin, lalu terbit.  (PIP)
T_NAMA=wt('nama')-0.05; T_KAT=wt('kategori')-0.05; T_HP=wt('nomor')-0.05; T_FOTO=wt('foto',30.2)-0.1
T_TER=wt('terbit'); V_F2=(294,740,1.05)
KS4=[(BND[4],(184,236,1.35)),(29.45,(184,236,1.35)),(29.97,(294,940,1.05))]
def S4(g):
    ts=BND[4]; im=bg4(g,'teal')   # teal, bukan navy: keluarga warna audit (navy maks 60 persen adegan)
    fa=lambda: sshot('form',vk(g,KS4))
    fb=lambda: sshot('form2',V_F2)
    mphone(im,g,ts,vnav(g,T_FOTO+0.12,fa,fb,'push',0.3))
    if g<T_FOTO+0.12:
        if g<28.81: mark(im,g,T_NAMA-0.03,28.81,NAME4,'box')
        elif g<29.45: mark(im,g,28.9,29.45,KAT4,'box')
        elif g>29.93: mark(im,g,29.93,T_FOTO+0.05,HP4,'box')
    else: mark(im,g,T_FOTO+0.5,T_TER-0.35,FOTO4,'box')
    if g<wt('lalu')-0.05: ctag(im,'diperiksa admin',472,620,g,wt('diperiksa')-0.05,YEL,INK,34)
    else:
        ctag(im,'TERBIT',472,620,g,wt('terbit')-0.05,GREEN,WHITE,38); burst(im,472,700,g,wt('terbit'),12,240)
    return im
# ------------------------------------------------------------------ S5  33.84 - 36.27  BETUL APA BETUL?  (L3)
def S5(g):
    im=bg4(g,'plum')   # plum: keluarga warna audit; BETUL bertanya di latar lebih hangat
    betul(im,g,wt('betul',33.7),BETUL_T)
    return im
# ------------------------------------------------------------------ S6  36.27 - 45.36  Pemiliknya? Ketuk Ini usaha saya. Unggah bukti. Setelah masuk, ada di Usaha saya.  (L4 split)
T_KET6=wt('ketuk',37.1); T_TAP6=37.9; T_SHEET6=38.27; T_SETELAH=wt('setelah')-0.05
def S6(g):
    ts=BND[6]; im=bg4(g,'plum')
    picwin(im,V2.src('detail2'),g,KS6,(84,600,444,980),ts-0.15)
    hlpic(im,ISA6,KS6,(84,600,444,980),g,T_KET6-0.1,T_TAP6+0.4,src=V2.src('detail2'))
    hlpic(im,ISA6,KS6,(84,600,444,980),g,40.23,41.38,src=V2.src('detail2'))   # menyala lagi saat "unggah bukti" (QA: no still run)
    p=pic_pt((255,978),KS6,(84,600,444,980),g)
    if p: finger_at(im,p[0],p[1],g,T_TAP6)
    pp=panel(im,680,600,400,460,g,T_SHEET6,fill=LIFT,al=cl((T_SETELAH+0.15-g)/0.3))
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((200,54),'Klaim usaha ini',font=font(40,'Bold'),fill=YEL,anchor='mm')
        d.text((200,100),'Ajukan klaim pengelolaan ke admin',font=_fit('Ajukan klaim pengelolaan ke admin',26,370),fill=SOFT,anchor='mm')
        for k,(kind,lab) in enumerate((('camera','Foto toko'),('chat','SS WA'),('person','SS sosmed'))):
            t=wt('foto',39.7)+k*0.45
            if g<t: break
            yy=150+k*86; d.ellipse((70,yy-34,138,yy+34),fill=YEL); icon(d,kind,104,yy,20,INK,YEL)
            d.text((162,yy),lab,font=font(38,'Bold'),fill=WHITE,anchor='lm')
        if g>=wt('whatsapp')+0.3: tickpill(im,'1-5 gambar',x+40,y+392,g,wt('whatsapp')+0.3,sz=28)
        LY.note('card','klaim',(x,y,x+400,y+460),g); pa_sh(im,L,x,y,a)
    if T_SHEET6+1.2<=g<T_SETELAH:               # the bukti card glides from the phone to the sheet (QA: no still run)
        u=eio3(cl((g-T_SHEET6-1.2)/3.4)); L2=Image.new('RGBA',(120,120),(0,0,0,0)); icon(ImageDraw.Draw(L2),'camera',60,60,30,WHITE,(0,0,0))
        pa(im,L2,int(300+u*380-60),int(880-u*260-60),1-cl((u-0.88)*8))
    pp=panel(im,680,600,400,460,g,T_SETELAH,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((200,54),'Usaha saya',font=font(40,'Bold'),fill=YEL,anchor='mm')
        d.rounded_rectangle((40,100,360,190),radius=22,fill=(20,26,44))
        d.ellipse((62,116,146,174),fill=YEL); icon(d,'house',104,145,22,INK,YEL)
        d.text((170,132),'Sn Cinema',font=font(32,'Bold'),fill=WHITE,anchor='lm')
        d.text((170,168),'Photography',font=font(32,'Bold'),fill=WHITE,anchor='lm')
        d.rounded_rectangle((70,230,330,296),radius=33,fill=(255,206,40,54),outline=YEL+(255,),width=4)
        d.text((200,263),'Dikelola pemilik',font=font(30,'Bold'),fill=WHITE,anchor='mm')
        LY.note('card','usaha saya',(x,y,x+400,y+460),g); pa_sh(im,L,x,y,a)
    return im
# ------------------------------------------------------------------ S7  45.36 - 49.6  Kalau belum ada foto, harus nunggu toko gede? / INAMA, SYUDUDU!  (L5 close-up)
T_INAMA=wt('inama'); T_OOH=49.42
def S7(g):
    im=bg4(g,'maroon')
    closeup(im,'arman','shock',g,wt('kalau',45.2)-0.05,wt('kalau',45.2)+1.2,472,820,620)
    sticker(im,'toko gede?',472,500,g,wt('harus',46.4)-0.1,-8,YEL,INK,56)
    bigchip(im,'INAMA SYUDUDU!',700,g,T_INAMA,72)
    burst(im,472,560,g,T_INAMA,14,320)
    if g>=T_OOH: crowd(im,g,[T_OOH,T_OOH+0.5],1000)
    return im
# ------------------------------------------------------------------ S8  49.6 - 52.08  Usaha kecil juga boleh, tidak ada biaya.  (L2, no headline)
def S8(g):
    ts=BND[8]; im=bg4(g,'teal')
    pp=panel(im,472,720,560,330,g,ts-0.15,fill=LIFT)   # 720: the 80 px rise stays above the caption band
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.ellipse((90,110,210,230),fill=YEL); icon(d,'house',150,170,34,INK,YEL)
        d.text((250,128),'usaha kecil',font=font(48,'Bold'),fill=WHITE,anchor='lm')
        d.text((250,186),'Isi yang kamu',font=font(34,'Bold'),fill=SOFT,anchor='lm')
        d.text((250,232),'tahu saja.',font=font(34,'Bold'),fill=SOFT,anchor='lm')
        LY.note('card','usaha kecil',(x,y,x+560,y+330),g); pa_sh(im,L,x,y,a)
    bigchip(im,'GRATIS',580,g,wt('biaya')-0.08)
    return im
# ------------------------------------------------------------------ S9  52.08 - 55.45  Usaha belum bertitik? Ketuk Tandai lokasi di peta.  (PIP: drawn map)
T_BERT=wt('bertitik')-0.05; T_KET9=wt('tandai')-0.05
CAMK=[(BND[9],SAM[0],SAM[1],560,845)]            # static: Sambas fills the content zone (scene_kit comment above camera())
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    im=comp_map(im,g,cl((g-ts)/0.5))
    kec_pin(im,g,'sambas',T_BERT,col=(232,58,58),label=True,w=78)
    pp=panel(im,472,590,680,170,g,ts+0.05,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((340,52),'Usaha ini belum punya titik.',font=font(40,'Bold'),fill=WHITE,anchor='mm')
        d.text((340,108),'Bantu tandai koordinatnya.',font=font(36,'Bold'),fill=SOFT,anchor='mm')
        LY.note('card','belum bertitik',(x,y,x+680,y+170),g); pa_sh(im,L,x,y,a)
    ctag(im,'Tandai lokasi di peta',472,1075,g,T_KET9,YEL,INK,36)
    finger_at(im,472,1119,g,T_KET9+0.12)
    return im
# ------------------------------------------------------------------ S10  55.45 - 58.95  Sudah mampir? Tambah foto biar warga lain percaya.  (PIP)
T_TAP10=wt('tambah',56.2)+0.1; T_NAV10=57.15
V_D2B=view_on('detail2',ui('detail2','Tambah foto',mode='text'),frac=0.35,wide=True)
def S10(g):
    ts=BND[10]; im=bg4(g,'plum')
    fa=lambda: sshot('detail2',V_D2B,(),[(T_TAP10,(117,874))],g)
    fb=lambda: foto_page()
    mphone(im,g,ts,vnav(g,T_NAV10,fa,fb,'sheet',0.3),taps=[T_TAP10])
    mark(im,g,ts+0.4,T_TAP10-0.05,D2F,'box')
    if g>=T_NAV10+0.5: ctag(im,'Jadi yang pertama yuk!',472,1010,g,T_NAV10+0.5,YEL,INK,36)
    return im
# ------------------------------------------------------------------ S11  58.95 - 67.3  Info sudah salah? Ketuk Usulkan perubahan? / Santri: boleh bantu? / Semua warga boleh ikut.  (L1)
T_KET11=wt('ketuk',60)+0.35; T_SEMUA=wt('semua',63.7)-0.05
def S11(g):
    ts=BND[11]; im=bg4(g,'teal')
    hswap(im,[(ts+0.1,'Info sudah salah?',62),(wt('ketuk',60)-0.15,'Ketuk Usulkan perubahan',58)],540,HY,g)
    picwin(im,V2.src('detail2'),g,KS11,(84,600,444,980),ts-0.15)
    hlpic(im,UPR11,KS11,(84,600,444,980),g,wt('ketuk',60)-0.1,T_KET11+0.4,src=V2.src('detail2'))
    p=pic_pt((255,925),KS11,(84,600,444,980),g)
    if p: finger_at(im,p[0],p[1],g,T_KET11)
    ychip(im,'SEMUA WARGA',680,560,g,T_SEMUA,44)
    if g>=wt('perlu',65.7)-0.15: ctag(im,'tidak perlu jadi ahli',680,640,g,wt('perlu')-0.15,WHITE,INK,30)
    say(im,'Warga desa sebelah juga boleh bantu, Ketua?',g,wt('warga',61.5)-0.15,wt('ketua',63.2,end=True),w=470)
    return im
# ------------------------------------------------------------------ S12  67.3 - end  KEPROK ATUH! -> CTA (Eksplorasi > Usaha) + warung atau jasa?; loops to the hook card
CTA=dict(screen=lambda: sshot('listing',V_LST),confetti_t=wt('keprok'),title='Isi daftar usaha Sambas',
         title_t=wt('ayo')-0.05,chip='Eksplorasi > Usaha',chip_t=wt('daftar',69.1)-0.05,
         comment=(wt('mana',72.5),wt('tulis',74.3),'Warung atau','jasa?'),loop=dict(draw=hook_draw))
def S12(g): return keprok(g,BND[12],wt('keprok'))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12]

TRANS={1:'match',2:'sweep',3:'whip',4:'stack',5:'zoom',6:'cut',7:'zoom',8:'whip',9:'zoom',10:'match',11:'stack',12:'cut'}
SFX=[
    [wt('enak')+0.03,'impact',-8],                     # hook keyword lands
    [wt('aplikasi')+0.05,'sparkle',-6],                # belum ada di aplikasi
    [7.16,'crowd_laugh',-6],                           # penonton tertawa (Arman sok tahu)
    [T_PUSH+0.15,'blip',-6],                           # daftar Usaha terbuka
    [T_NAMA,'pop',-6],                                 # isi nama
    [T_KAT-0.03,'blip',-8],[T_HP-0.03,'blip',-8],      # kategori, nomor HP
    [T_FOTO+0.15,'paper',-6],                          # form digulir ke foto
    [wt('terbit'),'success',-3],                       # TERBIT
    [BETUL_T,'crowd_betul',0],                         # penonton: BETULLL!
    [T_SHEET6,'paper',-6],                             # sheet klaim terbuka
    [T_SHEET6+1.0,'kaching',-4],                       # bukti diterima
    [T_INAMA,'chime',0],                               # INAMA SYUDUDU!
    [T_OOH,'crowd_ooh',0],                             # penonton: Woooh!
    [wt('biaya'),'pop',-3],                            # GRATIS
    [T_BERT+0.5,'thump',-5],                           # pin jatuh di peta
    [T_NAV10+0.4,'sparkle',-5],                        # jadi yang pertama yuk
    [T_SEMUA,'chime',-4],                              # SEMUA WARGA
    [wt('keprok')-0.05,'claps',0],                     # KEPROK ATUH!
    [wt('keprok')+0.2,'crowd_cheer',0],
    [CTA_T+0.35,'swell',0],
]
COVER=dict(title=['Warung enak','belum tercatat?'],chip='direktori usaha',bg='maroon',
           screen=lambda: sshot('listing',V_LST),pose='gufron_point',t=16.03)

kit(globals(), 'scene_main')
