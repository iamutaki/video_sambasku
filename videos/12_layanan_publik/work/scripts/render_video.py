"""Episode 12 Layanan Publik: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py). Run from videos/12_layanan_publik/:  python work/scripts/render_video.py frames 33.5 --guides"""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')
# ------------------------------------------------------------------ 12_layanan_publik: two voices (SKILL.md "Narasi dua suara")
# Presenter (narrator voice) = Gufron (gufron_* poses, he shouts "DEMNNNN BRO!!!!"). Lawan bicara = Napi, twice: the
# panicked hook (someone fainted, which ambulance number?) and the objection (the app is empty?).
# The narration came as ONE composed file: speakers.py aligned the lines and wrote work/voice_main.wav and
# work/voice_lawan.wav (the other voice silenced), so each mouth moves only on its own voice.
CTA_T=66.3                       # iris reveal of the closing card (in the pause before "Yuk, lengkapi")
SUN={15,16}                      # sunset scenes; everything else is navy
PIP={1,7,8,9,10,11,12}           # recording scenes: big phone, the presenter becomes the circle (S2 keeps him: sad + DEMN)
HOLD=[(25.62,25.98)]             # still beat before "INAMA SYUDUDU!" (qa.py skips it)
MUSIC_DIP=[(9.4,11.6),(12.95,18.1),(25.4,26.4),(62.9,63.4)]   # music ducks: empty screen, the calm 119 card, punchlines
CALM=[(12.9,18.16)]              # the 119 card: no bokeh, no jokes
DUO=[(-0.5,3.95),(22.95,25.75)]   # starts before 0: the lawan's face is on screen at frame 0 (hook)
POPOUT=[(33.25,34.6),(54.3,55.4)]   # 12: the presenter steps out of the circle on 'langsung menelepon' and 'Kirim usulan'
# presenter (Gufron): faces Napi (flip 1) inside the DUO windows; calm open hands on the 119 card (no joke there)
CUES=mk_cues([(0.0,'gufron_arms',1),(4.1,'gufron_open',0),(6.27,'gufron_point',0),(9.38,'gufron_open',0),(11.73,'gufron_point',0),
    (13.1,'gufron_open',0),(19.2,'gufron_think',0),(22.07,'gufron_arms',0),(23.23,'gufron_arms',1),(26.0,'gufron_point',0),
    (28.16,'gufron_open',0),(32.55,'gufron_point',0),(35.9,'gufron_open',0),(40.2,'gufron_point',0),(44.44,'gufron_open',0),
    (48.47,'gufron_point',0),(50.98,'gufron_open',0),(53.8,'gufron_point',0),(55.26,'gufron_open',0),(58.95,'gufron_point',0),
    (60.6,'gufron_open',0),(62.07,'gufron_point',0),(64.77,'gufron_arms',0),(66.91,'gufron_open',0)])
# pose = meaning (SKILL.md "Disiplin gerak"): point = at the screen or the viewer, open = explaining, think = a question,
# arms = listening or resigned. Napi: panic twice in the hook, skeptical (think + confused) on "kosong melompong"
LCUES=mk_cues([(0.0,'napi_point',1),(1.9,'napi_open',1),(20.0,'napi_think',1)])
REACT=[(9.4,'sad'),(11.73,'demn'),(26.0,'shock'),(33.4,'sparkle'),(54.4,'jump'),(63.3,'laugh'),(64.8,'jump')]
LREACT=[(0.1,'shock'),(2.7,'shock'),(24.4,'confused')]
PUNCH=[(2.7,0.04),(10.0,0.04),(29.9,0.04),(37.9,0.035),(49.7,0.035),(57.5,0.04)]   # >= 6 s apart, none on the 119 card

VIDS={'vid':'layanan_publik.mp4'}
# ------------------------------------------------------------------ 12 helpers
# Recording (work/vid, 384 x 848, 30 fps) moments: explore 0-2.1 (Layanan Publik tile at 52,515), list 2.5-12, detail
# BPKS Karya Bhakti Bersama Semparuk 13.6-17, form 29.5-36, Kategori sheet 36.5-37.3, list again 41-42.8, Ambulan
# filter empty 42.95-45.5, form scrolled 48.3-48.8 (49+ = iPhone control centre: never used)
EMPTY_T=43.6; DET_T=16.3; FORM_T=30.5; SHEET_T=37.0; FORM2_T=48.6; LIST_T=3.5
READ=[(9.6,11.5),(32.9,35.6),(38.2,39.9),(43.3,44.0),(44.8,45.5),(49.5,50.5),(51.8,53.4),(53.9,54.8)]   # the phone is still here
_KS=kec('sambas')
CAMK=[(0.0,109.29,1.42,600,830),(18.3,109.29,1.42,600,830),(23.0,109.29,1.42,640,830),(55.1,109.29,1.42,640,830),
      (58.8,109.29,1.42,640,830),(59.9,_KS['lng'],_KS['lat'],1050,800)]
# ------------------------------------------------------------------ S0  0 - 3.93  hook: Napi panics, siren lights from frame 0
def S0(g):
    im=bg4(g,'navy'); siren_glow(im,g,0.0,3.95)
    htxt(im,'Darurat!',540,HY,66,g,-0.6) if g<2.64 else htxt(im,'Nomor ambulans?',540,HY,62,g,2.64)
    prop(im,'ambulance',700,700,380,g,-0.35,3.7,lights=0.25)
    if g>=2.9: qbubble(im,890,540,g,2.9,50)
    say(im,'Wak! Ade urang pengsan di depan rumah! Nomor ambulans berape?!',g,-0.45,3.7,w=560)
    return im
# ------------------------------------------------------------------ S1  3.93 - 9.17  "Tenang. Ada di SambasKu: Layanan Publik. Pilih Ambulan"
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    htxt(im,'Tenang',540,HY,66,g,ts+0.1) if g<6.27 else htxt(im,'Layanan Publik',540,HY,62,g,6.27)
    fa=lambda: vclip(g,ts,2.0-(6.3-ts),vk(g,[(ts,(192,250,1.2)),(5.6,(110,380,1.6))]),1.0,taps=[(2.0,(52,515))])
    fb=lambda: vclip(g,6.72,2.55,(192,60,1.0),1.0,taps=[])
    fc=lambda: vclip(g,7.3,42.05,vk(g,[(7.4,(192,60,1.0)),(7.8,(150,240,1.4))]),1.0,taps=[(42.75,(116,377))])
    scr=vnav(g,6.72,fa,fb,'fade',0.15) if g<7.3 else vnav(g,7.3,fb,fc,'fade',0.25)
    mphone(im,g,ts,scr,taps=[6.3,8.0])
    chip_seq(im,[(5.0,'ada di SambasKu'),(7.59,'pilih Ambulan')],540,CY,g,50,[(WHITE,INK),(YEL,INK)])
    return im
# ------------------------------------------------------------------ S2  9.17 - 12.9  "Sian data ambulan, Wak." DEMNNNN BRO!!!!
def S2(g):
    ts=BND[2]; im=bg4(g,'navy')
    htxt(im,'Ambulan...',540,HY,64,g,ts+0.05) if g<9.38 else htxt(im,'Sian data!',540,HY,66,g,9.38)
    v=vk(g,[(ts,(150,240,1.4)),(9.6,(192,520,1.6))])
    mphone(im,g,ts,vscreen(EMPTY_T,v,[(9.5,12.9,[(60,555,324,645)])],g=g),slide=False)
    loupe(im,vframe(EMPTY_T),(60,555,324,645),g,9.7,11.4,540,960,2.4)
    demn(im,g,11.73,cx=520,cy=940)
    return im
# ------------------------------------------------------------------ S3  12.9 - 18.16  CALM: "Kalau darurat, telepon 119 dulu. Gratis..."
def S3(g):
    ts=BND[3]; im=bg4(g,'navy')
    emergency_card(im,g,13.1,18.0)
    htxt(im,'Kalau darurat',540,HY,62,g,ts+0.15) if g<16.13 else htxt(im,'Gratis, dari HP mana saja',540,HY,52,g,16.13)
    return im
# ------------------------------------------------------------------ S4  18.16 - 23.05  "nomor ambulans terdekat di kecamatan kite? Masih kosong"
def S4(g):
    ts=BND[4]; im=bg4(g,'navy'); im=comp_map(im,g,cl((g-ts)/0.5))
    htxt(im,'Tapi...',540,HY,64,g,ts+0.1) if g<19.2 else htxt(im,'Di kecamatan kite?',540,HY,60,g,19.2) if g<22.07 else htxt(im,'Masih kosong',540,HY,64,g,22.07)
    kec_pins(im,g,19.4,0.08)
    kec_pin(im,g,'sambas',20.4,col=(232,58,58),label=True,w=78)
    if 20.7<=g: qbubble(im,*map(int,proj(g,_KS['lng']+0.13,_KS['lat']+0.1)),g,20.7,34)
    if g>=22.07: ychip(im,'nomor ambulans: 0',540,CY,g,22.07,52,(232,58,58),WHITE)
    return im
# ------------------------------------------------------------------ S5  23.05 - 25.8  Napi: "Jadi aplikasi itok kosong melompong, Wak?"
def S5(g):
    ts=BND[5]; im=bg4(g,'navy'); im=comp_map(im,g,0.75)
    kec_pins(im,g,-9); kec_pin(im,g,'sambas',-9,col=(232,58,58),label=True,w=78)
    htxt(im,'Kosong?',540,HY,66,g,ts+0.1)
    if g>=23.6: qbubble(im,890,600,g,23.6,50)
    say(im,'Jadi aplikasi itok kosong melompong, Wak?',g,23.23,25.61,w=520)
    return im
# ------------------------------------------------------------------ S6  25.8 - 28.0  INAMA SYUDUDU! (crowd: oooh) -> the fire trucks
def S6(g):
    ts=BND[6]; im=bg4(g,'navy')
    bigchip(im,'INAMA SYUDUDU!',HY+10,g,26.0,78)
    prop(im,'firetruck',540,780,420,g,27.35,None,lights=0.3)
    crowd(im,g,[27.3],1000)
    return im
# ------------------------------------------------------------------ S7  28.0 - 32.39  "Pemadam kebakaran sudah terisi belasan pos..."
def S7(g):
    ts=BND[7]; im=bg4(g,'navy')
    htxt(im,'Pemadam kebakaran',540,HY,60,g,ts+0.15)
    mphone(im,g,ts,vclip(g,ts,4.4,(192,90,1.0),1.7,taps=[]))
    prop(im,'firetruck',946,640,130,g,ts+0.4,None,lights=0.3)
    chip_seq(im,[(29.9,'belasan pos'),(30.86,'Paloh sampai Semparuk')],540,CY,g,52,[(YEL,INK),(WHITE,INK)])
    return im
# ------------------------------------------------------------------ S8  32.39 - 35.9  "Ketuk nomornya, langsung menelepon. Ada WhatsApp-nya"
def S8(g):
    ts=BND[8]; im=bg4(g,'navy')
    htxt(im,'Ketuk nomornya',540,HY,62,g,ts+0.15)
    taps=[(33.2,(110,487)),(34.9,(110,534))]
    v=vk(g,[(ts,(192,120,1.0)),(ts+0.6,(0,330,1.3))])
    mphone(im,g,ts,vscreen(DET_T,v,[(33.2,34.7,[(8,466,376,508)]),(34.9,36.2,[(8,512,376,556)])],taps,g),slide=False,taps=[t for t,_ in taps])
    prop(im,'phone',946,640,120,g,33.4,None)
    prop(im,'chat',134,700,120,g,35.0,None)
    chip_seq(im,[(33.4,'langsung menelepon'),(34.9,'ada WhatsApp juga')],540,CY,g,50,[(YEL,INK),(WHITE,INK)])
    return im
# ------------------------------------------------------------------ S9  35.9 - 40.02  "Semuanya diusulkan warga. Nama pengusulnya tercatat"
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    htxt(im,'Diusulkan warga',540,HY,60,g,ts+0.15)
    v=vk(g,[(ts,(0,330,1.3)),(37.7,(0,470,1.7))])
    mphone(im,g,ts,vscreen(DET_T,v,[(37.9,40.2,[(6,582,130,640)])],g=g),slide=False)
    loupe(im,vframe(DET_T),(0,580,200,640),g,38.3,39.8,540,1000,3.0)
    if g>=37.84: ychip(im,'nama pengusul tercatat',540,CY,g,37.84,50)
    return im
# ------------------------------------------------------------------ S10 40.02 - 42.06  "Ambulans tinggal menunggu kamu"
def S10(g):
    ts=BND[10]; im=bg4(g,'navy')
    htxt(im,'Menunggu kamu',540,HY,62,g,ts+0.15)
    mphone(im,g,ts,vscreen(EMPTY_T,(192,470,1.35),[(40.3,42.4,[(22,672,362,712)])],g=g),slide=False)
    prop(im,'ambulance',946,600,130,g,40.6,None,lights=0.3)
    sticker(im,'giliran kamu!',600,1010,g,41.3,-6,YEL,INK,50)
    return im
# ------------------------------------------------------------------ S11 42.06 - 48.3  ketuk Usulkan; kategori, kecamatan, nama instansi
def S11(g):
    ts=BND[11]; im=bg4(g,'navy')
    htxt(im,'Usulkan',540,HY,64,g,ts+0.15)
    fe=lambda: vscreen(EMPTY_T,(192,470,1.35),[],[(43.7,(192,692))],g)
    ff=lambda: vscreen(FORM_T,vk(g,[(45.75,(0,330,1.25)),(46.25,(0,90,1.35))]),[(45.87,46.9,[(8,150,376,200)]),(46.98,48.5,[(8,210,376,276)])],g=g)
    fs=lambda: vscreen(SHEET_T,(0,330,1.25),[(44.44,45.8,[(8,512,376,548)])],[(45.1,(70,530))],g)
    if g<44.5: scr=vnav(g,44.05,fe,ff,'push',0.32)
    elif g<45.73: scr=vnav(g,44.5,ff,fs,'sheet',0.3)
    else: scr=vnav(g,45.73,fs,ff,'unsheet',0.28)
    mphone(im,g,ts,scr,slide=False,taps=[43.7,45.1])
    chip_seq(im,[(43.28,'ketuk Usulkan'),(44.44,'kategori: Ambulan'),(45.87,'pilih kecamatan'),(46.98,'tulis nama instansi')],540,CY,g,50,[(WHITE,INK),(YEL,INK)])
    return im
# ------------------------------------------------------------------ S12 48.3 - 55.1  nomor (sampai 5), keterangan, Kirim usulan
def S12(g):
    ts=BND[12]; im=bg4(g,'navy')
    htxt(im,'Isi nomornya',540,HY,62,g,ts+0.15) if g<53.8 else htxt(im,'Kirim!',540,HY,66,g,53.8)
    v=vk(g,[(ts,(192,140,1.05)),(53.2,(192,140,1.05)),(53.7,(192,480,1.05))])
    hls=[(48.47,49.6,[(8,218,376,266)]),(49.61,50.9,[(296,160,376,194)]),(50.98,53.3,[(8,284,376,336)]),(53.8,55.3,[(8,772,376,816)])]
    taps=[(50.0,(357,176)),(54.35,(192,794))]
    mphone(im,g,ts,vscreen(FORM2_T,v,hls,taps,g),slide=False,taps=[t for t,_ in taps])
    loupe(im,vframe(FORM2_T),(12,292,260,330),g,51.9,53.25,540,1000,2.4)
    if g<49.61: ychip(im,'masukkan nomor',540,CY,g,48.47,50)
    elif g<50.98: ychip(im,'%d/5 nomor'%min(5,1+int((g-49.61)/0.18)),540,CY,g,49.61,54)
    elif g<53.8: ychip(im,'plus keterangan',540,CY,g,50.98,50,WHITE,INK)
    else: ychip(im,'Kirim usulan',540,CY,g,53.8,54)
    burst(im,540,900,g,54.4,16,260)
    return im
# ------------------------------------------------------------------ S13 55.1 - 58.79  "Tim SambasKu memeriksa, lalu nomormu tayang"
GREEN_K=['sambas','paloh','tebas','pemangkat','jawai','selakau','galing','sejangkung']
def S13(g):
    ts=BND[13]; im=bg4(g,'navy'); im=comp_map(im,g,cl((g-ts)/0.5))
    htxt(im,'Diperiksa tim',540,HY,62,g,ts+0.15) if g<57.5 else htxt(im,'Tayang untuk semua',540,HY,58,g,57.5)
    kec_pins(im,g,-9)
    for j,k in enumerate(GREEN_K): kec_pin(im,g,k,57.6+j*0.16,col=GREEN,label=False,w=58,hl=False)
    if g<57.5: ychip(im,'Menunggu tinjauan',540,CY,g,55.6,50,WHITE,INK)
    else: ychip(im,'Sudah tayang',540,CY,g,57.5,54,GREEN,WHITE)
    return im
# ------------------------------------------------------------------ S14 58.79 - 61.89  "Satu nomor dari kamu bisa jadi penolong orang lain"
def S14(g):
    ts=BND[14]; im=bg4(g,'navy'); im=comp_map(im,g,1.0)
    htxt(im,'Satu nomor',540,HY,64,g,ts+0.1) if g<60.6 else htxt(im,'jadi penolong',540,HY,64,g,60.6)
    x,y=proj(g,_KS['lng'],_KS['lat'])
    for i in range(6):
        a_=-math.pi/2+i*math.pi/3+0.35; hx=x+math.cos(a_)*250; hy=y-40+math.sin(a_)*190; t=60.0+i*0.15
        dotted(im,(x,y-40),(hx,hy),g,t,0.45,col=GREEN,cnt=3)
        disc(im,int(hx),int(hy),38,g,t+0.2,'house',col=WHITE,ring=GREEN)
    kec_pin(im,g,'sambas',-9,col=GREEN,label=False,w=90,hl=True)
    return im
# ------------------------------------------------------------------ S15 61.89 - 64.3  BETUL APA BETUL? -> crowd: BETULLL!
BETUL_T=63.3                      # crowd answer (crowd_betul cue): narration leaves 1.6 s after "BETUL?"
def S15(g):
    ts=BND[15]; im=bg4(g,'sun')
    htxt(im,'Penolong!',540,HY,64,g,ts+0.1)
    prop(im,'ambulance',540,720,360,g,ts+0.05,BETUL_T-0.15,lights=0.35)
    betul(im,g,wt('betul',61),BETUL_T)
    return im
# ------------------------------------------------------------------ S16 64.3 - end  KEPROK ATUH! -> CTA + ajakan berkomentar (loops to the siren)
CTA=dict(screen=lambda: vscreen(LIST_T,(192,60,1.0)),confetti_t=wt('keprok'),title='Lengkapi Layanan Publik',title_t=wt('yuk'),
         chip='bareng SambasKu',chip_t=68.5,comment=(wt('kamu',69),wt('tulis',72),'Tahu nomor ambulans','di kecamatanmu?'),
         loop=dict(prop='ambulance',x=700,y=700,w=380,siren=True))
def S16(g): return keprok(g,BND[16],wt('keprok'))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14,S15,S16]

TRANS={1:'zoom',2:'dip',3:'cut',4:'sweep',5:'cut',6:'glitch',7:'stack',8:'whip',9:'zoom',10:'match',11:'stack',12:'whip',13:'sweep',14:'dip',15:'cut',16:'stack'}
SFX=[
    [0.0,'siren',0],                                      # hook: ambulance wail under Napi (soft)
    [9.6,'crickets',-8],                                  # "Sian data ambulan"
    [26.0,'chime',0],                                     # "INAMA SYUDUDU!"
    [27.3,'crowd_ooh',0],                                 # penonton: Ooooh!
    [33.4,'ring',0],                                      # the number is tapped: the phone rings
    [37.84,'chime',-3],                                   # "nama pengusul tercatat"
    [54.4,'kaching',-2],                                  # Kirim usulan
    [57.5,'chime',-3],                                    # "Sudah tayang"
    [57.6,'success',0],                                   # the pins turn green one by one
    [60.0,'warm',0],                                      # the homes connect to the helper
    *[[49.61+0.18*k,'tick',0] for k in range(1,5)],       # 1/5 -> 5/5
    [BETUL_T,'crowd_betul',0],                            # penonton: BETULLL!
    [64.77,'claps',0],                                    # "KEPROK ATUH!"
    [65.0,'crowd_cheer',0],                               # penonton bersorak
    [CTA_T+0.35,'swell',0],                               # CTA iris
]
COVER=dict(title=['Nomor ambulans','di kecamatanmu?'],chip='Masih kosong, isi yuk',bg='navy',
           screen=lambda: vscreen(EMPTY_T,(192,330,1.25)),pose='gufron_point',t=22.6)   # t: a pointing frame without a reaction

kit(globals(), 'scene_main')
