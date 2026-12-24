"""Episode 26_kata_hari_ini: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/26_kata_hari_ini/:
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

BG_GRID='lines'
CTA_T=71.12
PIP={2,4,5,10,11,12}
SUN={4,9,11,12,14,16,17}
DUO=[(0,7.08),(19.33,25.6),(36,42.5),(61.4,64.15)]
CAP_KEEP=[2,75]
MUSIC_DIP=[(5.8,7.1),(42,43.7),(59,61.4),(70,71.5)]
READ=[(13,15),(27,28.6),(30,31.8),(44.7,46),(52.8,54)]
SFX_MAX_PM=38
CUES=mk_cues([(t,'gufron_'+p,0) for t,p in [
 (0,'think'),(4.6,'arms'),(7.2,'open'),(11.8,'point'),(16,'open'),(19.4,'think'),
 (21,'arms'),(23.8,'point'),(28.9,'think'),(30.3,'point'),(32.3,'open'),(36,'think'),
 (37.9,'arms'),(41,'think'),(42.55,'open'),(43.6,'point'),(48.6,'open'),(51.8,'point'),
 (54.2,'think'),(56,'open'),(58.4,'arms'),(61.4,'think'),(64.2,'open'),(68.5,'point'),(70,'open')]])
LCUES=mk_cues([(0,'arman_think',1),(4.6,'arman_open',1),(19.3,'santri_open',1),
 (36,'baim_think',1),(40.7,'arman_open',1),(61.4,'baim_open',1),(73.8,'arman_point',1)])
REACT=[(5.9,'laugh'),(10,'sparkle'),(21,'shock'),(28,'sparkle'),(38,'jump'),(42.6,'sparkle'),(56,'sparkle'),(64.4,'laugh'),(69,'sparkle')]
LREACT=[(3.3,'sad'),(6,'shock'),(20,'confused'),(36.7,'confused'),(41.4,'sad'),(62,'confused')]

# Status Arman, ilustrasi khusus 26. Tiga garis progres dan cangkir yang sama kembali di akhir.
def status_arman(im,g,t0):
    dt=g-t0
    card26=Image.new('RGBA',(560,538))
    d=ImageDraw.Draw(card26)
    d.rounded_rectangle((0,0,559,537),46,'#FFEAC8')
    d.rounded_rectangle((10,10,549,527),38,'#B55231')
    for i in range(3):
        x=34+i*167
        d.rounded_rectangle((x,34,x+157,41),4,'#713522')
        d.rounded_rectangle((x,34,x+157*cl(dt*1.3-i),41),4,'#FFF8E9')
    d.ellipse((77,291,476,423),'#793922')
    d.ellipse((77,274,476,405),'#F8CB83')
    d.ellipse((333,194,460,309),outline='#FFF4DB',width=26)
    d.rounded_rectangle((132,175,388,363),89,'#FFF4DB')
    d.ellipse((132,141,388,253),'#FFF4DB')
    d.ellipse((146,154,374,240),'#532316')
    d.arc((169,166,350,230),186,315,'#DF945D',6)
    for x in (215,260,305):
        d.line([(x+7*math.sin(y/14+dt*5+x),y) for y in range(74,144)],'#FFDC9B',6)
    txt='Semari = kemarin' if 66<=g<77.25 else 'Kopi lagi' if g<5.9 or g>60 else '3 penonton'
    label26=tl(txt,46,WHITE)
    pa(card26,label26,(560-label26.width)/2,425)
    u=eoe((dt+.04)/.7)
    if 40<g<43 or 61<g<64.15: card26=card26.resize((420,404),Image.LANCZOS)
    a=card26.rotate(12*(1-u)+3*math.sin(dt*2),Image.BICUBIC,expand=True)
    pa(im,a,476-a.width/2+100*(1-u),(751 if 40<g<43 or 61<g<64.15 else 785)-a.height/2+10*math.cos(dt*3))

def S0(g):
    im=bg4(g,'navy')
    hswap(im,[(-.4,'Status WhatsApp',72),(2.9,'Foto kopi terus?',77),(5.5,'Yang lihat...',78)],540,HY,g)
    status_arman(im,g,0)
    if 3.4<g<5.4: qbubble(im,827,602,g,3.4)
    burst(im,475,1000,g,5.93)
    return im

def S1(g):
    im=bg4(g,'teal')
    hswap(im,[(7.05,'Muridku sekalian',69),(8.43,'Ganti statusmu',74)],540,HY,g)
    prop(im,'calendar',480,799,502,g,7.02)
    sticker(im,'1 kata Sambas',465,883,g,9.5,rot=5,sz=68)
    teaser(im,'Kopinya gimana?',g,9.95,11.69)
    return im

# Kartu bergambar dicek lewat locate check home. OCR hanya mengenali chip tanggal.
HARI=(18,293,570,385)
HOME=(294,75,1)
BOOK=(500,124)  # locate check detail --tap 500,124
def S2(g):
    im=bg4(g,'navy')
    hswap(im,[(11.75,'Buka Kamus',73),(14.45,'Kata hari ini',72),(15.88,'Tiap hari berganti',66),(17.85,'Semua dapat Semari',61)],540,HY,g)
    view=vk(g,[(12,HOME),(13.1,(294,158,1)),(15.6,(294,158,1)),(16.5,(440,174,1.65)),(17.4,(440,174,1.65)),(18.2,(160,174,1.65))])
    wide(im,g,BND[2],sshot('home',view))
    mark(im,g,12.78,15.48,HARI,'box')
    mark(im,g,16.45,17.25,ui('home','24 Des 2026',mode='text'),'box')
    return im

def S3(g):
    im=bg4(g,'plum')
    chip_seq(im,[(19.2,'Tujuman?'),(21,'Tujuman'),(23.78,'Kata hari ini')],492,385,g,68)
    prop(im,'magnifier',480,761,490,g,19.2,23.65)
    say(im,'Sama kayak Tujuman, Ketua?',g,19.4,21.01)
    if g<23.8: sticker(im,'Tebak dulu',460,858,g,22.05,sz=67)
    else: polaroid(im,'home',HARI,475,761,738,-3,g,23.7,cap='Langsung kelihatan')
    return im

def S4(g):
    im=bg4(g,'sun')
    chip_seq(im,[(25.5,'Ketuk Semari'),(27.3,'Halaman kata')],540,368,g,57)
    scr=vnav(g,26.42,lambda:sshot('home',(294,150,1),(),[(26.13,tap_at('home','24 Des 2026',mode='text'))],g),
             lambda:sshot('detail',(190,451,1.55)))
    wide(im,g,25.05,scr,taps=[26.13])
    ctag(im,'Semari = kemarin',540,1035,g,27.28,sz=54)
    mark(im,g,27,28.75,ui('detail','kemarin'),'box')
    return im

def S5(g):
    im=bg4(g,'teal')
    hswap(im,[(28.91,'Suka katanya?',69),(30.2,'Ketuk bookmark',68)],540,HY,g)
    wide(im,g,28.4,sshot('detail',vk(g,[(29,(294,35,1)),(30.35,(465,43,2.85))]),(),[(31.47,BOOK)],g),taps=[31.47])
    mark(im,g,30.25,31.91,BOOK,'ring')
    return im

def S6(g):
    im=bg4(g,'teal')
    htxt(im,'Kata simpananmu',540,HY,66,g,32.2)
    polaroid(im,'home',HARI,473,707,724,3,g,32.15,cap='Semari')
    chip_seq(im,[(33.6,'Cari di mana?'),(34.4,'Profil'),(35.15,'Profil > Bookmark')],470,918,g,54)
    return im

def S7(g):
    im=bg4(g,'maroon')
    chip_seq(im,[(35.92,'Belum masuk?'),(37.8,'Masuk dulu')],492,385,g,64)
    prop(im,'padlock',470,773,390,g,35.94,38.55)
    say(im,'Kalau belum masuk akun, Ketua?',g,36.1,37.83)
    prop(im,'padlock',470,773,390,g,38.57,open_=True)
    sticker(im,'Baru bisa simpan',475,1000,g,39.2,sz=53)
    return im

def S8(g):
    im=bg4(g,'navy')
    htxt(im,'Kopi lagi?',540,HY,76,g,40.6)
    status_arman(im,g,40.65)
    say(im,'Terus statusku gimana, Ketua?',g,40.77,42.46,yb=1130)
    return im

def S9(g):
    im=bg4(g,'sun')
    bigchip(im,'JOPE BE!',660,g,42.46,116)
    crowd(im,g,[43.13],1000)
    return im

def S10(g):
    im=bg4(g,'plum')
    hswap(im,[(43.37,'Buka titik tiga',69),(44.7,'Bagikan kartu',72)],540,HY,g)
    scr=vnav(g,44.32,lambda:sshot('detail',(460,40,2.85)),lambda:sshot('aksi',(260,837,1.17)),'sheet')
    wide(im,g,43.03,scr)
    mark(im,g,43.63,44.05,(549,124),'ring')
    mark(im,g,44.72,46.03,ui('aksi','Bagikan kartu'),'box')
    return im

def S11(g):
    im=bg4(g,'sun')
    chip_seq(im,[(46.15,'Pilih latar'),(47.08,'Galeri atau Kamera'),(48.65,'Font dan rasio'),(50.23,'Simpan atau bagikan')],540,368,g,54)
    v=vk(g,[(46.4,(294,465,1)),(47.12,(350,554,1.35)),(48.26,(350,554,1.35)),(48.92,(294,825,1.0)),(49.97,(294,825,1.0)),(50.5,(294,925,1))])
    wide(im,g,45.65,sshot('editor',v))
    mark(im,g,47,48.2,span(ui('editor','Galeri'),ui('editor','Kamera'),pad=10),'box')
    mark(im,g,48.81,49.34,ui('editor','Font'),'box')
    mark(im,g,49.36,50.01,ui('editor','Rasio'),'box')
    mark(im,g,50.45,51.28,ui('editor','Simpan'),'box')
    return im

def S12(g):
    im=bg4(g,'sun')
    ychip(im,'Ke aplikasi lain',540,368,g,51.8,57)
    wide(im,g,51.45,sshot('tujuan',(265,904,1.1)))
    ctag(im,'IG atau WhatsApp',540,1050,g,52.61,sz=54)
    mark(im,g,52.42,53.94,ui('tujuan','Bagikan ke aplikasi lain'),'box')
    return im

def S13(g):
    im=bg4(g,'teal')
    hswap(im,[(54.07,'Satu kata sehari',71),(55.58,'Dalam setahun...',68)],540,HY,g)
    prop(im,'calendar',482,792,502,g,54)
    sticker(im,'Ratusan kata!',478,900,g,55.97,rot=6,sz=71)
    burst(im,480,755,g,57.3)
    return im

def S14(g):
    im=bg4(g,'sun')
    betul(im,g,58.27,59.94)
    return im

def S15(g):
    im=bg4(g,'navy')
    htxt(im,'Kopinya?',540,HY,84,g,61.27)
    status_arman(im,g,61.25)
    say(im,'Foto kopinya masih boleh, Ketua?',g,61.5,64.1,yb=1130)
    return im

def S16(g):
    im=bg4(g,'sun')
    hswap(im,[(64.02,'Boleh!',84),(65.2,'Jadi latar kartu',68),(67.07,'Kopi tetap tampil',66),(68.5,'Yang lihat ikut belajar',56)],540,HY,g)
    status_arman(im,g,64.02)
    burst(im,475,900,g,66)
    ctag(im,'Contoh status Arman',470,1101,g,65.3,sz=37)
    return im

CTA=dict(screen=lambda:sshot('home',HOME),confetti_t=70.2,title='Satu kata sehari',
         title_t=71.27,chip='Kata hari ini',chip_t=72.2,
         comment=(73.94,76.6,'Kata Sambas apa','buat statusmu?'),loop=dict(draw=status_arman))
def S17(g): return keprok(g,BND[17],70.12)
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14,S15,S16,S17]
TRANS={1:'whip',2:'stack',3:'cut',4:'match',5:'whip',6:'stack',7:'cut',8:'whip',9:'cut',10:'stack',11:'cut',12:'whip',13:'stack',14:'cut',15:'whip',16:'match',17:'cut'}
SFX=[[0,'whoosh',-7],[5.94,'pop',-4],[6.49,'crowd_laugh',-6],[14.66,'chime',-5],[23.98,'sparkle',-6],
     [31.48,'tap',-4],[38.7,'chime',-6],[42.65,'chime',-4],[43.35,'crowd_wow',-7],[45.85,'tap',-5],
     [51.8,'tap',-5],[59.94,'crowd_betul',0],[66,'sparkle',-4],[70.14,'claps',0],[70.38,'crowd_cheer',0],[71.5,'swell',0]]
COVER=dict(title=['Status WhatsApp','foto kopi terus?'],chip='Kata hari ini',bg='teal',screen=lambda:sshot('home',HOME),pose='gufron_point',t=.55)
kit(globals(),'scene_main')
