"""Episode 11 Usulkan Karya (v3, rebuilt on content_video/engine): knobs + scenes only. Helpers, render loop and CLI
come from engine/scene_kit.py and engine/scene_main.py. Run from videos/11_usulkan_karya/:
    python work/scripts/render_video.py frames 39.2 --guides --marks
Every highlight, tap and ring points at source px from OCR (ui / tap_at) or from `locate.py check` (icons), on the
exact frame that is on screen; the phone views keep zoom 1 (v2 zoomed 1.4-1.9 and cut the text off at the sides)."""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')
# ------------------------------------------------------------------ 11_usulkan_karya: two voices (SKILL.md "Narasi dua suara")
# Presenter (narrator voice) = Gufron; lawan bicara = Ibnul (opening hook + the skeptic question). speakers.py split the
# composed narration into work/voice_main.wav and work/voice_lawan.wav.
CTA_T=79.08                      # iris reveal of the closing card
SUN={10,11,12}                   # sunset scenes; everything else is navy
PIP={1,4,5,6,7,9}                # phone on stage: big phone, the presenter becomes the circle
HOLD=[(25.45,25.75)]             # still beat before "INAMA SYUDUDU!" (qa.py skips it)
MUSIC_DIP=[(25.4,26.6),(70.9,71.6),(76.2,79.0)]   # music ducks under the punchlines
DUO=[(-0.5,3.55),(20.05,25.45)]  # Ibnul talks: opening hook (on screen at frame 0) + skeptic question
POPOUT=[(70.8,72.1)]             # the presenter steps out of the circle on "Sudah tayang"
READ=[(11.0,12.4),(13.2,15.4),(16.9,20.0),(36.4,37.5),(38.6,40.3),(41.5,44.5),(45.1,48.9),(49.6,52.9),(53.3,56.8),
      (57.9,59.5),(67.4,70.7),(71.2,74.5)]   # the phone holds still while a highlight or a tap is on it
CUES=mk_cues([(0.0,'gufron_arms',1),(3.74,'gufron_open',0),(7.2,'gufron_point',0),(10.2,'gufron_think',0),(11.6,'gufron_open',0),
              (12.6,'gufron_open',0),(16.8,'gufron_point',0),(19.2,'gufron_open',0),
              (20.16,'gufron_arms',1),(25.75,'gufron_point',0),(27.4,'gufron_open',0),(30.65,'gufron_point',0),
              (35.0,'gufron_open',0),(36.3,'gufron_point',0),(40.5,'gufron_open',0),(44.9,'gufron_point',0),
              (49.25,'gufron_open',0),(53.2,'gufron_point',0),(58.3,'gufron_open',0),(59.75,'gufron_arms',0),
              (61.9,'gufron_open',0),(66.1,'gufron_point',0),(70.9,'gufron_open',0),(74.85,'gufron_point',0),
              (77.9,'gufron_open',0),(79.4,'gufron_point',0),(82.55,'gufron_open',0)])
LCUES=mk_cues([(0.0,'ibnul_open',1),(1.8,'ibnul_point',1),(20.16,'ibnul_think',1),(22.9,'ibnul_arms',1)])
REACT=[(25.78,'shock'),(70.95,'sparkle'),(76.45,'laugh'),(77.95,'jump')]
LREACT=[(0.4,'sparkle'),(20.9,'confused'),(23.6,'confused')]
PUNCH=[(2.2,0.04),(10.8,0.04),(25.8,0.05),(36.5,0.04),(45.2,0.04),(58.4,0.04),(66.2,0.04),(77.9,0.05)]   # >= 6 s apart
VIDS={'vid':'video_insert_karya.mp4'}
NAMA_T=25.78; TAYANG_T=70.95; KEPROK_T=77.86; BETUL_T=76.41
# ------------------------------------------------------------------ targets (source px, never typed from a picture)
# recording work/vid (384 x 848): YouTube search 5.7-12.4, results 12.4-13.1, Usul lagu form 16.8-34 (cover in view at
# 23.5; link pasted, form scrolled at 26.0; Mengirim... 28.5-32), Usulan karya saya 34.2, control centre after 34.5 (cut)
YT_T=13.0; COVER_T=23.5; LINK_T=26.0; SEND_T=29.8
YT_ROW=ui('vid@%.1f'%YT_T,"Indra Syahnilam - Pillo' Ati",'box')
H_HERO=ui('home','Musik, film, dan buku dari Sambas','box'); H_SEARCH=ui('home','Cari judul karya','box')
H_ROWS=[ui('home',t,'row') for t in ('BANTELLAN','PUNJI KATE','RANG BUJANG')]
H_PLUS=(528,106,562,142)                                 # app bar '+' (icon: locate.py grid + check, 2026-12-22)
E_TILE=(186,738,262,848)                                 # Eksplorasi tile 'Karya': icon + its label (locate.py check)
S_TITLE=ui('start','Usulkan karya apa?','text',pad=8)
S_BTN=[ui('start',t,'row') for t in ('Usul lagu','Usul film','Usul buku')]
S_TAP=[tap_at('start',t,'text') for t in ('Usul lagu','Usul film','Usul buku')]
F_COVER=(97,180,288,372)                                 # cover square on vid@23.5 (no text: locate.py check)
F_JUDUL=ui('vid@%.1f'%COVER_T,'Ati','row')       # the Judul field (OCR reads its value 'Ati')
F_KREATOR=ui('vid@%.1f'%COVER_T,'Indra Syahnilam','box')
K_FIELD=ui('kreator','Pilih kreator','row'); K_ROW=ui('kreator','Indra Syahnilam','row')
K_NEW=ui('kreator','sebagai kreator baru','box')
F_LINK=ui('vid@%.1f'%LINK_T,'https://youtu.be/cCZzaE9-ppU?is=p_i6DYBKO','row'); F_SEND=ui('vid@%.1f'%LINK_T,'Kirim usulan','row')
U_TITLE=ui('usulan',"Pillo' Ati",'row'); U_STATUS=ui('usulan','Sudah tayang','text',nth=0)
U_CARD=span(U_TITLE,U_STATUS,pad=6)
def V(spec,at,frac=0.42): return view_on(spec,at,1.0,frac,wide=True)
# ---- S0  0.00 - 3.60  hook: Ibnul "lagu itok mantap inyan! Sapa yang nyanyi?"
def S0(g):
    im=bg4(g,'navy'); d=ImageDraw.Draw(im,'RGBA')
    htxt(im,'Lagu itok?',540,HY,66,g,0.05)
    n=15; base=640
    for k in range(n):
        x=160+k*52; u=0.5+0.5*math.sin(g*(4.4+k*0.37)+k*1.3); a=(0.35+0.65*u)*(0.40+0.60*max(ENV_L(g),ENV_M(g)))
        h_=int(26+150*a)
        d.rounded_rectangle((x-13,base-h_,x+13,base),radius=13,fill=(YEL if k%3==0 else (120,200,255))+(255,))
    for k in range(6):                                   # music notes float up (vector icons: Poppins has no note glyph)
        u=((g*0.42+k*0.17)%1); x=180+k*140+40*math.sin(u*6.283+k); y=900-u*390
        glyph(d,'note' if k%2 else 'notes',x,y,int(22+12*(1-u)),(255,236,170,int(230*(1-u**2))))
    p=eb((g-0.15)/0.5)
    if p>0:                                              # vinyl spinning behind the equalizer
        cx,cy,r=250,880,90; rr=int(r*cl(p,0.02,1.1))
        d.ellipse((cx-rr-10,cy-rr-10,cx+rr+10,cy+rr+10),fill=(255,206,40,40))
        d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=(20,26,60,255),outline=YEL+(255,),width=6)
        for k in range(3):
            q=rr*(0.78-k*0.17); d.ellipse((cx-q,cy-q,cx+q,cy+q),outline=(90,110,170,255),width=3)
        d.ellipse((cx-28,cy-28,cx+28,cy+28),fill=YEL+(255,))
        an=g*5.2; d.line((cx,cy,cx+24*math.cos(an),cy+24*math.sin(an)),fill=INK,width=6)
    if g<3.45: qbubble(im,860,560,g,1.1,48)
    say(im,'Wak, lagu itok mantap inyan! Sapa yang nyanyi?',g,0.0,3.45,w=540)
    return im
# ---- S1  3.60 - 20.04  "Karya Sambas sering didengar... perlu usaha sikit" + katalog Karya
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    header(im,1,'Katalog Karya',g,ts+0.15); lockw(im,g,ts+0.3)
    if g<12.42:                                          # searching YouTube for the song (real recording)
        htxt(im,'Perlu usaha sikit',540,HY,60,g,3.9)
        vt=keys(g,[(ts,7.2),(5.4,10.4),(7.0,12.0),(8.6,12.9),(10.6,YT_T),(12.42,YT_T)])
        view=vk(g,[(ts,(192,0,1.0)),(8.6,(192,0,1.0)),(9.4,V('vid@%.1f'%YT_T,YT_ROW,0.5)),(12.42,V('vid@%.1f'%YT_T,YT_ROW,0.5))])
        scr=vscreen(vt,view,hls=[(11.0,12.4,[YT_ROW])],g=g)
        wide(im,g,ts-0.35,scr)
        ychip(im,'susah dikumpul',540,CY,g,10.55,52,WHITE,INK)
    else:                                                # Katalog Karya page
        if g<16.8: htxt(im,'Satu tempat',540,HY,62,g,12.5)
        else: htxt(im,'Tinggal cari',540,HY,62,g,16.8)
        v1=V('home',span(H_HERO,H_SEARCH),0.4); v2=V('home',span(*H_ROWS),0.5)
        view=vk(g,[(12.42,v1),(18.5,v1),(19.1,v2),(20.1,v2)])
        hls=[(13.2,15.4,[H_HERO]),(16.95,18.3,[H_SEARCH]),(19.0,20.1,H_ROWS)]
        scr=sshot('home',view,hls=hls,g=g)
        wide(im,g,12.42-0.35,scr)
        chip_seq(im,[(16.9,'Musik, film, dan buku dari Sambas'),(19.0,'BANTELLAN · PUNJI KATE · RANG BUJANG')],540,CY,g,38)
    return im
# ---- S2  20.04 - 25.52  Ibnul: "Dari mane lengkapnye, Wak?"
def S2(g):
    ts=BND[2]; im=bg4(g,'navy')
    htxt(im,'Mana mungkin?',540,HY,62,g,ts+0.25)
    for i in range(8):                                   # eight empty slots of a too-big catalog
        cx=195+(i%4)*230; cy=660+(i//4)*190
        p=eb((g-(ts+0.5+i*0.11))/0.5)
        if p<=0: continue
        sh=6*math.sin(g*9+i)*cl((g-21.3)/0.5)
        L=glass(200,160,28,(14,26,72,150),(96,130,225,120)).copy()
        ImageDraw.Draw(L).text((100,78),'?',font=font(64,'Bold'),fill=(120,140,200,255),anchor='mm')
        pa(im,L,int(cx-100+sh),int(cy-80),cl(p*2))
    if g<25.3: qbubble(im,880,560,g,20.95,46)
    say(im,'Dari mane lengkapnye, Wak? Mana mungkin semua karya bisa terkumpul?',g,20.16,25.35,w=470)
    return im
# ---- S3  25.52 - 34.76  INAMA SYUDUDU! -> tim sendirian -> "diisi warga lewat Usulkan Karya"
def S3(g):
    ts=BND[3]; im=bg4(g,'navy')
    if g<27.25:
        bigchip(im,'INAMA SYUDUDU!',HY+10,g,NAMA_T,78)
        return im
    header(im,2,'Cara mengusulkan',g,ts+1.8); lockw(im,g,ts+1.95)
    if g<30.55:
        htxt(im,'Sendirian? tidak bisa',540,HY,52,g,27.5)
        p=eb((g-27.55)/0.5)
        Lc=glass(430,300,36).copy(); dd=ImageDraw.Draw(Lc)
        dd.ellipse((215-56,34,215+56,146),fill=(150,160,190)); icon(dd,'person',215,92,42,(14,26,72),(150,160,190))
        dd.text((215,196),'Tim sendirian',font=font(42,'Bold'),fill=WHITE,anchor='mm')
        dd.text((215,248),'terlalu sikit',font=font(28,'Medium'),fill=SOFT,anchor='mm')
        LY.note('card','tim',(325,660,755,960),g)
        pa(im,Lc,325,int(660+(1-cl(p))*220),cl(p*2))
        ychip(im,'kalau dikerjakan sendirian',540,CY,g,28.0,42,WHITE,INK)
    else:
        htxt(im,'Katalog diisi warga',540,HY,56,g,30.7)
        p=eb((g-30.7)/0.5)
        Lc=glass(760,240,40,(14,26,72,240),YEL+(255,)).copy(); dd=ImageDraw.Draw(Lc)
        dd.rounded_rectangle((40,60,720,180),radius=60,fill=YEL+(255,))
        dd.text((380,121),'Usulkan karya',font=font(58,'Bold'),fill=INK,anchor='mm')
        LY.note('button','Usulkan karya',(160,596,920,836),g)
        pa(im,Lc,160,int(596+(1-cl(p))*260),cl(p*2))
        burst(im,540,716,g,30.8,16,300)
        crowd(im,g,[31.2,31.7,32.2,32.7],1000)
        ychip(im,'lewat Usulkan Karya',540,CY,g,32.4,50)
    return im
# ---- S4  34.76 - 40.40  tutorial 1: Eksplorasi -> Karya -> '+' Usulkan karya
def S4(g):
    ts=BND[4]; im=bg4(g,'navy')
    header(im,2,'Cara mengusulkan',g,ts+0.15); lockw(im,g,ts+0.3)
    if g<37.95:
        htxt(im,'Buka Eksplorasi',540,HY,60,g,35.0)
        scr=sshot('explore',V('explore',E_TILE,0.5),hls=[(36.45,37.95,[E_TILE])],taps=[(37.45,LOC.centre(E_TILE))],g=g)
        wide(im,g,ts-0.35,scr,taps=[37.45])
    else:
        htxt(im,'Ketuk Usulkan karya',540,HY,56,g,38.0)
        scr=sshot('home',V('home',H_PLUS,0.3),hls=[(38.7,40.35,[H_PLUS])],taps=[(39.15,LOC.centre(H_PLUS))],g=g)
        wide(im,g,37.95-0.6,scr,taps=[39.15])
        mark(im,g,38.75,40.3,H_PLUS,'ring')               # the '+' is a small icon: a ring around it on the phone
    chip_seq(im,[(34.95,'Caranya cepat'),(36.4,'Eksplorasi'),(37.75,'Karya'),(39.0,'Usulkan karya')],540,CY,g,52)
    return im
# ---- S5  40.40 - 44.58  tutorial 2: "Usulkan karya apa?" -> Usul lagu / film / buku
def S5(g):
    ts=BND[5]; im=bg4(g,'navy')
    header(im,2,'Cara mengusulkan',g,ts+0.15); lockw(im,g,ts+0.3)
    htxt(im,'Pilih jenisnya',540,HY,60,g,40.7)
    hls=[(41.0,41.75,[S_TITLE]),(41.8,42.55,[S_BTN[0]]),(42.6,43.45,[S_BTN[1]]),(43.5,44.55,[S_BTN[2]])]
    taps=[(41.9,S_TAP[0]),(42.75,S_TAP[1]),(43.65,S_TAP[2])]
    scr=sshot('start',V('start',span(S_TITLE,*S_BTN),0.45),hls=hls,taps=taps,g=g)
    wide(im,g,ts-0.35,scr,taps=[t0 for t0,_ in taps])
    chip_seq(im,[(41.8,'usul lagu'),(42.6,'usul film'),(43.5,'usul buku')],540,CY,g,56)
    return im
# ---- S6  44.58 - 52.94  tutorial 3: cover, judul, nama penyanyi (recording, frame held) -> kreator baru 'indra'
def S6(g):
    ts=BND[6]; im=bg4(g,'navy')
    header(im,2,'Cara mengusulkan',g,ts+0.15); lockw(im,g,ts+0.3)
    if g<49.15:
        htxt(im,'Isi form-nya',540,HY,60,g,44.8)
        spec='vid@%.1f'%COVER_T; va=V(spec,F_COVER,0.4); vb=V(spec,span(F_JUDUL,F_KREATOR),0.45)
        view=vk(g,[(ts,va),(46.1,va),(46.7,vb),(49.15,vb)])
        hls=[(45.0,46.2,[F_COVER]),(46.5,47.4,[F_JUDUL]),(47.5,48.9,[F_KREATOR])]
        scr=vscreen(COVER_T,view,hls=hls,taps=[(48.25,LOC.centre(F_KREATOR))],g=g)
        wide(im,g,ts-0.35,scr,taps=[48.25])
    else:
        htxt(im,'Buat kreator baru',540,HY,56,g,49.2)
        scr=sshot('kreator',V('kreator',span(K_FIELD,K_NEW),0.45),hls=[(49.6,50.6,[K_FIELD]),(50.7,51.5,[K_ROW]),(51.55,52.94,[K_NEW])],
                  taps=[(51.85,LOC.centre(K_NEW))],g=g)
        wide(im,g,49.15-0.6,scr,taps=[51.85])
    chip_seq(im,[(45.0,'tambah cover'),(46.5,'tulis judul'),(47.6,'pilih nama kreator'),
                 (50.0,'ketik "indra"'),(51.6,'langsung jadi')],540,CY,g,48)
    return im
# ---- S7  52.94 - 59.59  tutorial 4: tautan dengar -> Kirim usulan -> Mengirim... (recording, frames held)
def S7(g):
    ts=BND[7]; im=bg4(g,'navy')
    header(im,2,'Cara mengusulkan',g,ts+0.15); lockw(im,g,ts+0.3)
    spec='vid@%.1f'%LINK_T
    if g<57.05:
        htxt(im,'Punya tautan?',540,HY,60,g,53.1)
        scr=vscreen(LINK_T,V(spec,F_LINK,0.4),hls=[(53.4,56.7,[F_LINK])],g=g)
        wide(im,g,ts-0.35,scr)
    else:
        htxt(im,'Tinggal kirim',540,HY,60,g,57.1)
        vt=LINK_T if g<58.6 else SEND_T                  # same layout; after the tap the button reads Mengirim...
        scr=vscreen(vt,V(spec,F_SEND,0.55),hls=[(57.95,59.55,[F_SEND])],taps=[(58.35,LOC.centre(F_SEND))],g=g)
        wide(im,g,57.05-0.6,scr,taps=[58.35])
    chip_seq(im,[(53.2,'tautan dengar, tonton, atau baca'),(56.4,'kalau tidak, tidak apa-apa'),
                 (58.2,'Kirim usulan'),(58.9,'Mengirim...')],540,CY,g,44)
    return im
# ---- S8  59.59 - 65.86  "data tidak harus lengkap" -> tim meninjau & melengkapi
def S8(g):
    ts=BND[8]; im=bg4(g,'navy')
    header(im,2,'Cara mengusulkan',g,ts+0.15); lockw(im,g,ts+0.3)
    if g<61.9: htxt(im,'Tak harus lengkap',540,HY,58,g,59.8)
    else: htxt(im,'Tim SambasKu meninjau',540,HY,54,g,61.9)
    polaroid(im,'form',(0,95,384,848),285,800,260,-4,g,ts+0.05,cap='diisi apa adanya')
    p=eb((g-60.6)/0.55)
    if p>0:                                              # what the team completes
        w,h=400,390; x=480; y=560
        Lc=glass(w,h,36).copy(); dd=ImageDraw.Draw(Lc)
        dd.text((w//2,66),'Tim SambasKu',font=font(40,'Bold'),fill=WHITE,anchor='mm')
        dd.line((40,104,w-40,104),fill=(96,130,225,255),width=3)
        rows=[('Tahun','2011',ts+1.95),('Asal','Sambas',ts+2.45),('Kaitan','lagu Melayu Sambas',ts+2.95)]
        for i,(k_,v_,t_) in enumerate(rows):
            yy=168+i*84
            if g>=t_:
                q=eb((g-t_)/0.4)
                LY.note('text',k_,(x+40,y+yy-22,x+w-40,y+yy+22),g)
                dd.text((44,yy-6),k_,font=font(24,'Bold'),fill=SOFT,anchor='lm')
                dd.text((44,yy+30),v_,font=_fit(v_,34,w-130),fill=WHITE,anchor='lm')
                cr=int(24*cl(q,0.05,1.1)); dd.ellipse((w-86,yy-24,w-86+2*cr,yy+2*cr),fill=(46,170,96,255))
                if q>0.5: glyph(dd,'check',w-86+cr,yy-24+cr,int(cr*0.55),WHITE)
        LY.note('card','tim',(x,y,x+w,y+h),g)
        pa(im,Lc,x,int(y+(1-cl(p))*220),cl(p*2))
        if g>=ts+3.75:                                   # stamp: DILENGKAPI TIM
            u=g-(ts+3.75); s_=max(0.05,1.5-0.5*eb(u/0.3)) if u<0.3 else 1.0
            st=Image.new('RGBA',(360,86),(0,0,0,0)); ds=ImageDraw.Draw(st)
            ds.rounded_rectangle((0,0,359,85),radius=18,outline=(220,70,62,255),width=7)
            ds.text((180,44),'DILENGKAPI TIM',font=font(38,'Bold'),fill=(220,70,62,255),anchor='mm')
            st=st.resize((max(1,int(360*s_)),max(1,int(86*s_))),Image.BILINEAR).rotate(-8,Image.BICUBIC,expand=True)
            LY.note('label','DILENGKAPI TIM',(x+w-370,y+h-110,x+w-10,y+h-24),g)
            pa(im,st,int(x+w-190-st.width/2),int(y+h-66-st.height/2),cl(u*4))
            burst(im,x+w-190,y+h-66,g,ts+3.8,14,200)
    comet(im,(440,800),(490,760),g,60.3,63.2,1.1,YEL,26)
    chip_seq(im,[(59.8,'data tidak harus lengkap'),(63.3,'tim melengkapi sisanya')],540,CY,g,46)
    return im
# ---- S9  65.86 - 74.61  "Usulan karya saya": Menunggu tinjauan -> Sudah tayang
_UM=[]
def _usulan_pending():
    """the screenshot already reads 'Sudah tayang': before TAYANG_T that status line is painted over with the card
    colour, and the pending pill (ARB label layananStatusPending style) sits on the card instead"""
    if not _UM:
        im=V2.src('usulan').copy(); x0,y0,x1,y1=U_STATUS
        ImageDraw.Draw(im).rectangle((x0-2,y0-1,x1+2,y1+1),fill=im.getpixel((x1+40,(y0+y1)//2)))
        _UM.append(im)
    return _UM[0]
def _status_pill(im,g,t0):
    """status chip on the right of the Pillo' Ati card, glued to the phone (phone_pt): grey Menunggu tinjauan, then
    yellow Sudah tayang at TAYANG_T"""
    if g<t0: return
    c=phone_pt(U_CARD[2]-118,(U_CARD[1]+U_CARD[3])/2)
    if c is None: return
    done=g>=TAYANG_T; t_=TAYANG_T if done else t0
    p=eb((g-t_)/0.45); s=max(0.05,0.6+0.4*p)
    txt='Sudah tayang' if done else 'Menunggu tinjauan'
    w,h=(236 if done else 300),66
    L=glass(w,h,30,(YEL+(250,)) if done else (120,132,170,246),(255,206,40,255)).copy()
    ImageDraw.Draw(L).text((w//2,h//2+1),txt,font=font(27,'Bold'),fill=INK if done else WHITE,anchor='mm')
    if abs(s-1)>0.01: L=L.resize((max(1,int(w*s)),max(1,int(h*s))),Image.BILINEAR)
    pa(im,L,int(c[0]-L.width/2),int(c[1]-L.height/2),cl(p*2.5))
    MARK_LOG.append(('mark-pill',U_CARD,V2.src('usulan')))   # glued to the Pillo' Ati card
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    header(im,3,'Usulan karya saya',g,ts+0.15); lockw(im,g,ts+0.3)
    if g<TAYANG_T: htxt(im,'Pantau statusnya',540,HY,60,g,66.1)
    else: htxt(im,'Semua bisa lihat!',540,HY,60,g,71.6)
    src=_usulan_pending() if g<TAYANG_T else V2.src('usulan')
    scr=screen4(src,V('usulan',U_CARD,0.3),hls=[(67.4,70.7,[U_CARD]),(71.2,74.6,[U_CARD])],g=g)
    wide(im,g,ts-0.35,scr)
    _status_pill(im,g,67.9)
    if g>=TAYANG_T and (c:=phone_pt(U_CARD[2]-118,(U_CARD[1]+U_CARD[3])/2)):
        burst(im,int(c[0]),int(c[1]),g,TAYANG_T,20,260)
    chip_seq(im,[(69.3,'Menunggu tinjauan'),(71.05,'Sudah tayang')],540,CY,g,52,[((120,132,170),WHITE),(YEL,INK)])
    return im
# ---- S10 74.61 - 77.04  BETUL APA BETUL? + crowd BETULLL!
def S10(g):
    ts=BND[10]; im=bg4(g,'sun')
    htxt(im,'BETUL APA BETUL?',540,HY,62,g,74.85)
    if 75.0<=g<BETUL_T: qbubble(im,930,540,g,75.0,46)
    crowd(im,g,[BETUL_T,BETUL_T+0.45],1000)
    if g>=BETUL_T:
        bigchip(im,'BETULLL!',700,g,BETUL_T,96)
        confetti(im,g,BETUL_T,1.4)
    return im
# ---- S11 77.04 - 79.08  KEPROK ATUH! + cheer + claps
def S11(g):
    ts=BND[11]; im=bg4(g,'sun')
    if g<KEPROK_T:
        htxt(im,'Betul!',540,HY,64,g,ts+0.12)
        sticker(im,'BETULLL!',790,700,g,ts-0.44,4,YEL,INK,64,sfx=False)
        crowd(im,g,[ts+0.02],1000)
    else:
        bigchip(im,'KEPROK ATUH!',HY+10,g,KEPROK_T,82)
        confetti(im,g,KEPROK_T,1.8)
        crowd(im,g,[KEPROK_T,KEPROK_T+0.5],1000,claps=(KEPROK_T,79.45))
    return im
# ---- S12 79.08 - end  CTA "Yuk, himpun karya Sambas bersama SambasKu" + ajakan berkomentar (loop seperti frame 1)
def S12(g):
    ts=BND[12]; im=bg4(g,'sun'); d=ImageDraw.Draw(im,'RGBA')
    confetti(im,g,ts+0.1)
    logo_w(im,540,300,150,g,ts+0.15,(ts+0.9,0.9))
    htxt(im,'Yuk, himpun karya Sambas',540,470,56,g,ts+0.45,dur=0.7)
    htxt(im,'bersama SambasKu',540,548,58,g,ts+0.85,dur=0.7)
    for i,(t_,tx) in enumerate(((ts+1.5,'lagu'),(ts+1.8,'film'),(ts+2.1,'buku'))):
        ychip(im,tx,(350,540,730)[i],630,g,t_,44)
    comment_card(im,g,82.55,84.15,'Karya Sambas apa yang','pertama mau kamu usulkan?')
    base=1140; n=11                                    # equalizer echoes the hook (frame 1)
    for k in range(n):
        x=540-5*34+k*34; u=0.5+0.5*math.sin(g*(4.4+k*0.42)+k*1.1); a=(0.35+0.65*u)*(0.35+0.65*ENV_M(g))
        h_=int(18+74*a); d.rounded_rectangle((x-10,base-h_,x+10,base),radius=10,fill=(255,255,255,180) if k%3 else YEL+(255,))
    return im
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12]
TRANS={1:'sweep',2:'cut',3:'dip',4:'stack',5:'whip',6:'sweep',7:'glitch',8:'match',9:'zoom',10:'dip',11:'whip',12:'iris'}
SFX=[
    [0.0,'hook',0],                                       # sample_song hook teredam di bawah narasi pembuka
    [25.78,'chime',0],                                    # "INAMA SYUDUDU!"
    [27.32,'crowd_ooh',0],                                # penonton: Ooooh!
    [70.95,'chime',-3],                                   # "Sudah tayang"
    [76.41,'crowd_betul',0],                              # penonton: BETULLL!
    [77.86,'claps',0],                                    # "KEPROK ATUH!"
    [78.05,'crowd_cheer',0],                              # penonton bersorak
]
COVER=dict(title=['Karya Sambas','diisi warga'],chip='Yuk, usulkan karyamu',bg='sun',
           screen=lambda: sshot('home',V('home',span(H_HERO,H_SEARCH),0.4)),pose='gufron_point',t=39.8)
kit(globals(), 'scene_main')
