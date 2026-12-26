"""Episode 27_acara: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/27_acara/:
  python work/scripts/render_video.py frames 3.5 12.0 --guides --marks     stills + safe-zone audit + indicator check
  python work/scripts/render_video.py all                                  full render (parallel)
The app screens are redrawn mocks (work/scripts/mocks.py) wired through work/roles.json; the poster drawings are
invented examples, the scenes label them "Ilustrasi". Reference episode: videos/12_layanan_publik (same beat shapes:
hook -> Jelajah -> kalender -> hadir -> jujur -> YAK BAYAK -> usul -> kirim -> sebar -> BETUL -> stiker -> KEPROK)."""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')

BG_GRID='lines'
CTA_T=81.95                      # iris reveal of the closing card (in the pause after KEPROK ATUH)
PIP={1,2,3,6,7,8,11}             # phone scenes: big phone, the presenter becomes the circle
SUN={9,10,12}                    # sunset scenes: the spread, BETUL and the closing
CALM=[(34.75,37.5)]              # the honest "masih sedikit" beat: no jokes, no bokeh
DUO=[(-0.3,4.7),(70.74,76.6)]    # Napi twice: the missed-festival hook and the sticker joke
MUSIC_DIP=[(3.0,4.5),(37.95,40.5),(56.55,58.5),(80.05,81.75)]
READ=[(21.45,26.05),(46.3,49.9),(52.5,56.1),(59.9,62.45),(77.3,79.75)]
# pose = meaning (SKILL.md "Disiplin gerak"): point = at the screen or the viewer, open = explaining, think = a question,
# arms = listening or resigned. Napi panics in the hook and sneers in the sticker joke; Rino asks, Enggar doubts.
CUES=mk_cues([(0.0,'gufron_think',1),(3.1,'gufron_open',0),(6.3,'gufron_arms',0),(9.7,'gufron_arms',0),(12.5,'gufron_point',0),
    (17.6,'gufron_open',0),(21.6,'gufron_point',0),(26.6,'gufron_think',0),(28.7,'gufron_point',0),(31.95,'gufron_point',0),
    (35.0,'gufron_think',0),(38.3,'gufron_open',0),(40.9,'gufron_arms',0),(42.3,'gufron_open',0),(45.1,'gufron_point',0),
    (50.3,'gufron_open',0),(52.5,'gufron_point',0),(56.7,'gufron_open',0),(59.9,'gufron_point',0),(63.1,'gufron_arms',0),
    (66.95,'gufron_open',0),(68.4,'gufron_point',0),(71.0,'gufron_think',0),(74.3,'gufron_open',0),(75.0,'gufron_arms',0),
    (77.3,'gufron_point',0),(82.1,'gufron_open',0),(85.8,'gufron_point',0)])
LCUES=mk_cues([(0.0,'napi_point',1),(2.0,'napi_open',1),(26.5,'rino_open',1),(37.95,'enggar_think',1),(70.9,'napi_think',1),
    (85.7,'napi_point',1)])
REACT=[(5.2,'shock'),(10.2,'sparkle'),(15.3,'sparkle'),(25.1,'sparkle'),(29.2,'sparkle'),(32.6,'laugh'),
    (40.9,'jump'),(45.0,'sparkle'),(57.2,'sparkle'),(62.5,'jump'),(63.9,'laugh'),(75.2,'sparkle'),(77.4,'sparkle')]
LREACT=[(0.3,'sad'),(4.99,'shock'),(26.5,'think'),(38.1,'sad'),(71.2,'think'),(75.0,'confused')]
PUNCH=[(1.3,0.04),(40.95,0.04),(68.2,0.035),(80.3,0.04)]   # >= 6 s apart

# Mock screen anchors (source px, from locate OCR). Poster drawing + tiles live in work/scripts/mocks.py.
EXP_TILE=ui('eksplorasi','Acara'); EXP_PT=tap_at('eksplorasi','Acara')
CAL_BTN=ui('acara','Tampilkan kalender acara'); CAL_PT=tap_at('acara','Tampilkan kalender acara')
DAY_PT=(684,1428)                # day 25 circle on the mock calendar (r3 c4: 12+4*48+24 dp, 366+3*44+22 dp)
SHEET_T=ui('hari','Acara 25 Des 2026')
GO_BTN=ui('detail','Berencana hadir'); GO_PT=tap_at('detail','Berencana hadir')
GO_OUT=ui('detail_hadir','3 orang berencana hadir')
NAMA=ui('form','Nama acara'); KAT=ui('form','Kategori'); TGL=ui('form','Tanggal mulai')
POST_SLOT=ui('form','Poster acara'); LINK=ui('form','Link sumber')
SENT=ui('terkirim','Usulan kamu sudah terkirim')
MENUNGGU=ui('usulan','Menunggu'); DISETUJUI=ui('usulan_ok','Disetujui',nth=0)
KOM_FOTO=ui('komentar','Tambah Foto Acara'); KOM_TULIS=ui('komentar','Tulis komentar tentang acara ini')
EKS0=(540,140,1.0); TILEV=view_on('eksplorasi',EXP_TILE,zoom=1.4)
ACR0=(540,140,1.0); KALV=(540,560,1.0); HARIV=(540,660,1.0)
GOV=(540,300,1.15)                     # detail: poster di atas, tombol Berencana hadir di 2/3 bawah
FORMV=(540,120,1.1); FORM2=(540,1250,1.1)   # form penuh dari intro / form redup di balik lembar "terkirim"
LINKV1=(540,1180,1.0); LINKV2=(540,1620,1.0)
USV=(540,120,1.1); KOMV=(540,300,1.0)

_PO=LOC.resolve('poster')[1]
def wa_scr():
    """CTA phone: the group chat where the poster now reads TERCATAT (the hook, resolved)"""
    im=Image.new('RGB',(1080,2347),(18,20,24)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,1080,210),(23,37,35)); d.ellipse((44,56,150,162),fill=(44,84,80))
    d.text((188,86),'Grup Kampung Satria',font=font(44,'Bold'),fill=(240,240,240))
    d.text((188,138),'rino, enggar, 12 lainnya',font=font(30),fill=(150,170,165))
    p=_PO.resize((760,760),Image.LANCZOS)
    po=Image.new('RGB',(792,792),(255,255,255)); po.paste(p,(16,16))
    stamp=Image.new('RGBA',(560,150),(0,0,0,0)); sd=ImageDraw.Draw(stamp)
    sd.text((12,20),'TERCATAT',font=font(92,'Bold'),fill=(226,68,68)); stamp=stamp.rotate(-11,Image.BICUBIC,expand=True)
    po.paste(stamp,(110,470),stamp)
    im.paste(po,(144,320))
    d.text((160,1120),'Poster festival, 25-26 Des.',font=font(40),fill=(230,230,230))
    for x,y in ((160,1200),(430,1240),(160,1320)):
        d.rounded_rectangle((x,y,x+360,y+84),42,(38,42,46))
        d.text((x+40,y+24),'Selamat pagi',font=font(34),fill=(170,180,178))
    d.rounded_rectangle((60,2140,1020,2280),20,(23,37,35))
    d.text((96,2192),'Ketuk untuk lihat kalender',font=font(40),fill=(200,210,208))
    return im.resize((476,1034),Image.LANCZOS)

def wa_loop(im,g):
    """final 0.75 s: back to the hook look (navy night, the group card, the sticker rain)"""
    d=ImageDraw.Draw(im,'RGBA')
    u=eb((g-90.0)/0.75) if g>90.0 else 0
    po=_PO.resize((520,520),Image.LANCZOS).rotate(4,Image.BICUBIC,expand=True)
    pa(im,po,280,640+8*math.sin(g*1.7),al=1.0)
    sticker(im,'Selamat pagi',700,600,g,89.6,rot=8,sz=52)
    sticker(im,'Selamat pagi',380,1000,g,89.9,rot=-7,sz=46)

# ------------------------------------------------------------------ S0  0 - 9.41  hook: poster kalah sama stiker
def S0(g):
    im=bg4(g,'navy')
    hswap(im,[(-0.4,'Ketinggalan',86),(2.1,'festival lagi?',80)],540,HY,g)
    say(im,'Ketua, aku ketinggalan festival lagi!',g,-0.45,3.0,w=560)
    polaroid(im,'poster',(0,0,480,480),470,790,620,4,g,4.99,cap='Festival Budaya Sambas')
    sticker(im,'Selamat pagi',330,700,g,5.3,rot=-8,sz=58)
    sticker(im,'Selamat pagi',680,660,g,5.85,rot=7,sz=52)
    sticker(im,'Selamat pagi',540,980,g,6.45,rot=5,sz=46)
    burst(im,470,760,g,7.4,n=10)
    return im

# ------------------------------------------------------------------ S1  9.41 - 21.22  Eksplorasi -> ubin Acara -> halaman Acara
def S1(g):
    im=bg4(g,'navy')
    hswap(im,[(9.6,'Buka Eksplorasi',72),(14.4,'Ketuk Acara',74),(17.5,'Festival, pameran,',62),(19.1,'dan kegiatan di Sambas',62)],540,HY,g)
    scr=vnav(g,15.15,lambda:sshot('eksplorasi',EKS0,(),[(14.85,EXP_PT)],g),lambda:sshot('acara',ACR0))
    wide(im,g,BND[1],scr,taps=[14.85])
    mark(im,g,13.5,14.8,EXP_TILE,'box')
    mark(im,g,18.0,19.4,ui('acara','Festival, pameran'),'box')
    return im

# ------------------------------------------------------------------ S2  21.22 - 26.27  kalender acara -> lembar hari
def S2(g):
    im=bg4(g,'plum')
    hswap(im,[(21.5,'Tampilkan kalender',64),(23.9,'Ada acara di sini',70),(25.3,'Lembar harinya',64)],540,HY,g)
    scr=vnav(g,22.05,lambda:sshot('acara',ACR0,(),[(21.8,CAL_PT)],g),
             lambda:vnav(g,25.05,lambda:sshot('kalender',KALV,(),[(24.8,DAY_PT)],g),lambda:sshot('hari',HARIV)))
    wide(im,g,BND[2],scr,taps=[21.8,24.8])
    mark(im,g,21.55,22.0,CAL_BTN,'box')
    mark(im,g,24.0,24.85,DAY_PT,'ring')
    mark(im,g,25.3,26.1,SHEET_T,'box')
    return im

# ------------------------------------------------------------------ S3  26.27 - 34.61  Rino tanya -> Berencana hadir -> jumlah tampil
def S3(g):
    im=bg4(g,'teal')
    say(im,'Kalau mau datang, Ketua?',g,26.5,28.1,w=520)
    scr=vnav(g,31.95,lambda:sshot('detail',GOV,(),[(31.85,GO_PT)],g),lambda:sshot('detail_hadir',GOV))
    phone_crop(im,scr,740,340,1.02,.02*math.sin(g*1.5),0,.004,1.0,fade=(1010,1150))
    mark(im,g,29.2,31.7,GO_BTN,'box')
    mark(im,g,32.7,34.4,GO_OUT,'box')
    ctag(im,'Jumlah ikut tampil',380,1060,g,33.0,sz=44)
    return im

# ------------------------------------------------------------------ S4  34.61 - 37.66  jujur: acaranya masih sedikit
def S4(g):
    im=bg4(g,'teal')
    hswap(im,[(34.9,'Jujur saja:',74),(36.2,'masih sedikit',70)],540,HY,g)
    for i,(k,tt,dd) in enumerate((('pin','25 Des','Festival Budaya'),('pin','10 Jan','Kerja Bakti'),('pin','20 Des','Majlis Taklim'))):
        disc(im,300+i*240,800,66,g,35.3+0.18*i,k,tt)
    counter(im,3,540,970,64,g,35.9,suffix=' acara',col=WHITE)
    return im

# ------------------------------------------------------------------ S5  37.66 - 41.94  Enggar ragu -> YAK BAYAK!
def S5(g):
    im=bg4(g,'navy')
    closeup(im,'enggar','think',g,37.95,40.2,flip=True)
    sticker(im,'PANITIA?',420,860,g,38.4,rot=-6,sz=64,strike=39.8)
    bigchip(im,'YAK BAYAK!',HY+10,g,40.82,80)
    crowd(im,g,[41.5],1000)
    return im

# ------------------------------------------------------------------ S6  41.94 - 52.27  tombol tambah -> form wajib menyala
def S6(g):
    im=bg4(g,'navy')
    ychip(im,'Siapa pun boleh',540,368,g,42.4,45.5)
    scr=vnav(g,45.6,lambda:sshot('acara',ACR0,(),[(44.95,(930,216))],g),lambda:sshot('form',FORMV,(),[(46.5,tap_at('form','Nama acara')),(48.2,tap_at('form','Kategori')),(49.2,tap_at('form','Tanggal mulai'))],g))
    wide(im,g,BND[6],scr,taps=[44.95,46.5,48.2,49.2])
    mark(im,g,44.2,44.9,(930,216),'ring')
    mark(im,g,46.4,47.3,NAMA,'box')
    mark(im,g,47.9,48.6,KAT,'box')
    mark(im,g,48.9,50.0,TGL,'box')
    ctag(im,'Sisanya boleh kosong',540,1040,g,50.5,sz=52)
    return im

# ------------------------------------------------------------------ S7  52.27 - 56.34  poster masuk slot, link sumber resmi
def S7(g):
    im=bg4(g,'plum')
    polaroid(im,'poster',(0,0,480,480),360,750,470,-4,g,52.9,cap='Lampirkan poster',out=(55.9,620,-60))
    phone_crop(im,sshot('form',vk(g,[(52.5,LINKV1),(54.9,LINKV2)])),740,340,1.02,0,0,.003,1.0,fade=(1010,1150))
    mark(im,g,53.4,54.6,POST_SLOT,'box')
    mark(im,g,55.2,56.2,LINK,'box')
    return im

# ------------------------------------------------------------------ S8  56.34 - 62.66  terkirim -> antrean -> Disetujui
def S8(g):
    im=bg4(g,'navy')
    hswap(im,[(56.75,'Ditinjau dulu',68),(59.9,'Pantau statusnya',64)],540,HY,g)
    scr=vnav(g,59.45,lambda:sshot('terkirim',FORM2,(),[(57.15,(540,2016))],g),
             lambda:vnav(g,61.95,lambda:sshot('usulan',USV,(),[(59.9,tap_at('usulan','Festival'))],g),lambda:sshot('usulan_ok',USV)))
    wide(im,g,BND[8],scr,taps=[57.15,59.9])
    mark(im,g,56.9,58.6,SENT,'box')
    mark(im,g,60.2,61.7,MENUNGGU,'box')
    mark(im,g,62.1,62.6,DISETUJUI,'box')
    sticker(im,'Disetujui!',300,1010,g,62.3,rot=-7,sz=56)
    burst(im,470,980,g,62.45,n=12)
    return im

# ------------------------------------------------------------------ S9  62.66 - 66.69  satu poster, satu kampung tahu
def S9(g):
    im=bg4(g,'sun')
    polaroid(im,'poster',(0,0,480,480),473,700,600,3,g,63.1,cap='Satu usulan')
    person_dots(im,g,63.9,14,540,850,410,seed=3)
    comet(im,(790,740),(900,880),g,64.3,66.2)
    ychip(im,'Satu kampung jadi tahu',540,1060,g,64.9,66.4)
    return im

# ------------------------------------------------------------------ S10 66.69 - 70.74  BETUL APA BETUL?
def S10(g):
    im=bg4(g,'sun')
    betul(im,g,66.85,68.25)
    return im

# ------------------------------------------------------------------ S11 70.74 - 79.96  stiker ditolak -> foto dan komentar
def S11(g):
    im=bg4(g,'navy')
    say(im,'Stiker selamat paginya diusulkan juga, Ketua?',g,70.9,73.8,w=560)
    sticker(im,'Selamat pagi',285,840,g,71.6,rot=-8,sz=48,strike=74.9)
    htxt(im,'Itu cukup di grup!',272,HY,50,g,74.2)
    phone_crop(im,sshot('komentar',KOMV,(),[(77.35,tap_at('komentar','Tambah Foto Acara'))],g),740,340,1.02,.02*math.sin(g*1.4),0,.004,1.0,fade=(1010,1150))
    mark(im,g,77.1,78.4,KOM_FOTO,'box')
    mark(im,g,78.6,79.7,KOM_TULIS,'box')
    return im

# ------------------------------------------------------------------ S12 79.96 - end  KEPROK ATUH! -> CTA (loops to the hook)
CTA=dict(screen=wa_scr,confetti_t=wt('keprok',80),title='Cek Acara di SambasKu',title_t=wt('cek',81.7),
         chip='Kalender acara',chip_t=84.4,
         comment=(wt('kamu',87),wt('depan',88.2),'Acara yang paling kamu tunggu?','Tulis di komentar!'),
         loop=dict(draw=wa_loop))
def S12(g): return keprok(g,BND[12],80.14)

SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12]
TRANS={1:'zoom',2:'stack',3:'cut',4:'sweep',5:'match',6:'whip',7:'cut',8:'stack',9:'zoom',10:'dip',11:'whip',12:'cut'}
SFX=[
    [0.0,'whoosh',-7],                                    # buka hook
    [1.15,'pop',-4],                                      # kwords judul
    [5.1,'pop',-5],[5.7,'pop',-5],[6.3,'pop',-5],         # stiker selamat pagi menimpa poster
    [6.85,'crowd_laugh',-6],
    [14.85,'tap',-4],                                     # ketuk ubin Acara
    [15.25,'whoosh',-7],                                  # halaman Acara masuk
    [21.8,'tap',-4],                                      # Tampilkan kalender acara
    [22.1,'whoosh',-7],
    [24.8,'tap',-4],[25.15,'pop',-5],                     # ketuk tanggal -> lembar hari
    [31.85,'tap',-4],[32.5,'pop',-5],                     # Berencana hadir -> jumlah tampil
    [35.15,'chime',-6],                                   # tiga kartu acara
    [38.4,'pop',-5],                                      # kartu PANITIA
    [40.82,'chime',0],                                    # YAK BAYAK!
    [41.7,'crowd_ooh',-4],
    [44.95,'tap',-4],[45.5,'whoosh',-7],                  # tombol tambah -> form
    [46.5,'pop',-4],[48.2,'pop',-4],[49.2,'pop',-4],      # nama, kategori, tanggal
    [52.9,'whoosh',-8],[54.2,'pop',-4],                   # poster masuk slot
    [55.4,'tap',-4],                                      # link sumber
    [56.6,'chime',-5],                                    # usulan terkirim
    [59.6,'tap',-4],                                      # buka Usulan acara
    [62.25,'chime',0],[62.45,'success',-3],               # Disetujui
    [63.9,'sparkle',-5],[65.3,'pop',-4],                  # gelombang warga
    [68.3,'crowd_betul',0],
    [71.6,'pop',-4],                                      # stiker muncul lagi
    [74.9,'whoosh',-8],                                   # dicoret
    [77.35,'tap',-4],                                     # Tambah Foto Acara
    [80.14,'claps',0],                                    # KEPROK ATUH!
    [80.5,'crowd_cheer',0],
    [CTA_T+0.35,'swell',0],
]
COVER=dict(title=['Ketinggalan','festival lagi?'],chip='Fitur Acara',bg='teal',
           screen=lambda:sshot('kalender',KALV),pose='gufron_point',t=28.6)

kit(globals(), 'scene_main')
