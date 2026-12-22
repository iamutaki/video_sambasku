"""Episode 15 Open source: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py). Run from videos/15_open_source/:  python work/scripts/render_video.py frames 3.5 --guides --marks"""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')
# ------------------------------------------------------------------ 15_open_source: five voices (videos/15_open_source/narasi.md)
# Presenter (mamaguf) = Gufron. Rino is the dominant lawan (permintaan Tuan, khusus 15): hook, "data dikunci?", "bikin
# aplikasi sendiri", "nama kita?", closing question; Baim (sambal), Santri (cetak), Napi (diaku-aku) once each.
# Narration = 27 per-line ElevenLabs clips (input/asli/...) composed by work/compose_clips.py at 1.12x tempo into
# input/ElevenLabs_15_jeda.wav (+1.4 / 1.9 / 0.9 s room after INAMA, BETUL, KEPROK); speakers.json comes from the clips.
# Screens (Tuan, 2026-12-22): GitHub org + repo list, database README/ERD, kamus PDF README, PDF cover v8, release v8 page,
# pipeline run #1 (its "Annotations" box is never shown). kamus.sambasku.com is not live: never shown or said.
CTA_T=80.2                       # iris reveal of the closing card (the pause before "Unduh PDF-nya")
SUN={15}
PIP=set()
HOLD=[(28.0,28.2)]               # still beat before "INAMA SYUDUDU!"
MUSIC_DIP=[(27.95,30.9),(60.6,62.5),(78.2,80.4)]   # INAMA + ooh, BETULLL, KEPROK
SFX_MAX_PM=38
BETUL_T=60.8                     # the crowd answers in the 1.9 s left after "BETUL?"
DUO=[(-0.5,4.15),(17.7,19.75),(25.45,28.05),(39.5,41.6),(50.15,52.1),(62.45,64.95),(73.0,75.35)]
READ=[]
CROWD_FRONT=[('baim',0),('rino',1),('santri',0),('arman',1)]   # khusus 15: Rino stays in the crowd (he is everywhere)
CROWD_BACK=[('napi',0),('enggar',0),('ibnul',1)]
CUES=mk_cues([(0.0,'gufron_arms',1),(4.3,'gufron_point',0),(6.6,'gufron_open',0),(9.0,'gufron_open',0),(13.5,'gufron_point',0),
    (17.6,'gufron_arms',1),(19.8,'gufron_point',0),(21.5,'gufron_open',0),(25.3,'gufron_arms',1),(28.2,'gufron_point',0),
    (31.0,'gufron_open',0),(34.8,'gufron_point',0),(39.4,'gufron_arms',1),(41.65,'gufron_point',0),(44.2,'gufron_think',0),
    (46.5,'gufron_open',0),(50.0,'gufron_arms',1),(52.2,'gufron_point',0),(54.9,'gufron_open',0),(59.15,'gufron_point',0),
    (62.3,'gufron_arms',1),(65.0,'gufron_open',0),(68.9,'gufron_point',0),(72.9,'gufron_arms',1),(75.4,'gufron_point',0),
    (78.4,'gufron_open',0)])
LCUES=mk_cues([(0.0,'rino_think',1),(2.6,'rino_point',1),(17.6,'baim_point',1),(18.6,'baim_think',1),(25.3,'rino_think',1),
    (39.4,'rino_point',1),(50.0,'santri_think',1),(62.3,'rino_open',1),(72.9,'napi_point',1)])
REACT=[(4.4,'laugh'),(20.0,'laugh'),(28.3,'shock'),(42.0,'sparkle'),(59.3,'jump'),(67.9,'sparkle'),(75.5,'sparkle'),(78.6,'jump')]
LREACT=[(0.3,'confused'),(3.2,'shock'),(18.0,'confused'),(25.7,'confused'),(39.7,'sparkle'),(50.4,'confused'),(62.7,'confused'),
        (73.3,'laugh')]
PUNCH=[(4.7,0.04),(20.0,0.035),(28.3,0.045),(46.6,0.04),(59.3,0.04),(75.5,0.04)]   # >= 6 s apart
VIDS={}

# ------------------------------------------------------------------ 15: pieces
IMG={}
def img(name):
    if name not in IMG: IMG[name]=Image.open(C.IN+name).convert('RGB')
    return IMG[name]
P_REPO=C.IN+'github_repos.png'; P_ORG=C.IN+'github_org_profile.png'; P_ERD=C.IN+'readme_database_erd.png'
P_PDFR=C.IN+'readme_kamus_pdf.png'; P_COVER=C.IN+'cover_kamus_pdf.webp'; P_REL=C.IN+'github_release_pdf_v8.png'
def hlpic(im,rect,ks,box,g,t0,t1=None,col=YEL):
    """gold box on a picwin() picture around a SOURCE rect (from ui(): OCR, never eyeballed); pops at t0, leaves at t1"""
    if g<t0 or (t1 is not None and g>t1+0.25): return
    a=pic_pt((rect[0],rect[1]),ks,box,g); b=pic_pt((rect[2],rect[3]),ks,box,g)
    p=eb((g-t0)/0.35); q=1.0 if t1 is None or g<t1 else 1-eoe((g-t1)/0.25); grow=(1-cl(p))*30
    d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle((a[0]-8-grow,a[1]-8-grow,b[0]+8+grow,b[1]+8+grow),radius=12,
        outline=col+(int(255*cl(p*2)*q),),width=6)
    if 0<=g-t0<0.4: cue(t0,'tick',-6)
def hook_draw(im,g,t0):
    """frame 0 / loop-back: Rino's laptop with code, a code disc orbiting, 'dipajang' sticker blinking"""
    prop(im,'laptop',540,760,500,g,t0,sfx=None)
    d=ImageDraw.Draw(im,'RGBA'); a=g*2.2
    for k in range(3):
        x=540+int(math.cos(a+k*2.1)*300); y=650+int(math.sin(a+k*2.1)*110)
        d.ellipse((x-34,y-34,x+34,y+34),fill=(14,26,72,235),outline=YEL+(255,),width=5); icon(d,'code',x,y,17,YEL)
def word_tiles(im,g,t0,cx,cy,n=9,spread=430,seed=4):
    """generic word cards (yellow line + grey lines, no real lemma) bursting out of a point and settling around it"""
    if g<t0: return
    rr=random.Random(seed)
    for i in range(n):
        a=-math.pi*0.95+math.pi*0.9*i/(n-1)+rr.uniform(-0.1,0.1); r_=spread*rr.uniform(0.6,1.0); dl=i*0.04
        u=eoe((g-t0-dl)/0.7)
        if u<=0: continue
        x=cx+math.cos(a)*r_*u; y=cy+math.sin(a)*r_*u*0.75+6*math.sin(g*2.5+i)
        L=glass(150,90,18).copy(); dd=ImageDraw.Draw(L)
        dd.rounded_rectangle((18,20,18+60+(i*13)%50,34),radius=7,fill=YEL); dd.rounded_rectangle((18,48,132-(i*17)%40,58),radius=5,fill=(150,160,190))
        dd.rounded_rectangle((18,66,110-(i*11)%30,74),radius=4,fill=(110,120,150))
        L=L.rotate(rr.uniform(-12,12),expand=True,resample=Image.BICUBIC); pa_sh(im,L,int(x-L.width/2),int(y-L.height/2),cl(u*2))
def crossed(im,g,t0,kind,txt,cx,cy,t_x):
    """an icon disc that gets a red strike at t_x ('tidak ikut')"""
    disc(im,cx,cy,64,g,t0,kind,txt,col=WHITE,ring=(150,160,190),lab_sz=28)
    if g>=t_x:
        u=eoe((g-t_x)/0.25); d=ImageDraw.Draw(im)
        d.line((cx-60,cy-60,cx-60+120*u,cy-60+120*u),fill=RED2,width=12)
        if 0<=g-t_x<0.3: cue(t_x,'tick',-5)
STATIONS=[('Download dataset',220),('Build PDF',540),('Publish GitHub release',860)]   # step names as in the run (pipeline png)
def pipeline(im,g,t0,checks,y=640):
    """GitHub Actions run redrawn: pipe with three stations; each spins (gear ring) then turns green with a check at
    checks[i]; word dots flow along the pipe while it runs"""
    if g<t0: return
    p=eb((g-t0)/0.45); d=ImageDraw.Draw(im,'RGBA'); al=int(255*cl(p*2))
    d.rounded_rectangle((180,y-16,900,y+16),radius=16,fill=(40,56,110,al),outline=(96,130,225,al),width=4)
    if g<checks[-1]+0.3:
        for k in range(6):
            x=180+((g-t0)*260+k*120)%720; d.ellipse((x-9,y-9,x+9,y+9),fill=YEL+(al,))
    for i,(nm,x) in enumerate(STATIONS):
        ti=t0+i*0.12
        if g<ti: continue
        u=eb((g-ti)/0.4); r=int(74*cl(u,0.05,1.1)); ok=g>=checks[i]
        d.ellipse((x-r,y-r,x+r,y+r),fill=(GREEN if ok else (14,26,72))+(255,),outline=(GREEN if ok else (150,160,190))+(255,),width=6)
        if ok:
            v=eb((g-checks[i])/0.35); glyph(d,'check',x,y,int(34*min(1.0,v)),WHITE,GREEN)
            if 0<=g-checks[i]<0.4: cue(checks[i],'tick',-3)
        elif r>30:
            a=(g-ti)*5.0
            for k in range(3): d.arc((x-r+14,y-r+14,x+r-14,y+r-14),math.degrees(a)+k*120,math.degrees(a)+k*120+70,fill=YEL,width=8)
        f=_fit(nm,28,250,'Bold'); d.text((x,y+r+40),nm,font=f,fill=WHITE if ok else SOFT,anchor='mm')
def page_card(im,g,t0,cx,cy,w=330,h=420,rot=0.0,al=1.0):
    """a printed dictionary page (two columns of lines with bold heads), slides up out of the printer"""
    if g<t0: return
    p=eb((g-t0)/0.6); L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((0,0,w-1,h-1),radius=14,fill=(250,250,247),outline=(24,19,18),width=4)
    for c in range(2):
        for r in range(9):
            x=24+c*(w//2-6); yy=30+r*42; d.rounded_rectangle((x,yy,x+46+(r*19)%40,yy+12),radius=5,fill=(24,40,90))
            d.rounded_rectangle((x,yy+18,x+w//2-50-(r*13)%30,yy+26),radius=4,fill=(170,176,190))
    L=L.rotate(rot,expand=True,resample=Image.BICUBIC)
    pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2+(1-cl(p))*200),cl(p*2)*al)

# ------------------------------------------------------------------ S0  0 - 4.2  RINO: "Ketua, kode SambasKu dipajang di internet? Nanti dicolong orang!"
T_COLONG=wt('dicolong',3)
def S0(g):
    im=bg4(g,'navy')
    htxt(im,'Dipajang di internet?',540,HY,62,g,-0.6)
    hook_draw(im,g,-0.5)
    if g>=0.6: sticker(im,'DIPAJANG',820,560,g,0.6,8,YEL if int(g*3)%2 else WHITE,INK,40,sfx=False)
    if g>=T_COLONG-0.5:                          # a gloved thief's hand creeps in from the left toward the laptop
        u=eio3((g-T_COLONG+0.5)/1.1); L=PR.get('hand',300); pa_sh(im,L,int(-320+520*u),860-L.height//2+int(6*math.sin(g*9)),1.0)
        if g>=T_COLONG-0.4: cue(T_COLONG-0.4,'alarm',-10)
    say(im,'Ketua, kode SambasKu dipajang di internet? Nanti dicolong orang!',g,-0.45,4.05,w=600,sz=36)
    return im
# ------------------------------------------------------------------ S1  4.2 - 8.8  "Justru sengaja! Namanya open source."
T_OPEN=wt('open',7)
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    htxt(im,'Justru sengaja!',540,HY,66,g,ts+0.1) if g<wt('namanya',6)-0.1 else htxt(im,'Namanya:',540,HY,62,g,wt('namanya',6)-0.1)
    prop(im,'laptop',540,760,500,g,-9,sfx=None)
    if g<5.6:                                    # the hand is slapped away (spins up and out)
        v=eio3((g-4.45)/0.7) if g>=4.45 else 0.0
        L=PR.get('hand',300).rotate(v*200,expand=True,resample=Image.BICUBIC)
        pa(im,L,int(200-L.width/2-v*500),int(860-L.height/2-v*700),1-cl(v*1.3-0.3))
        if g>=4.45: cue(4.45,'boing',-3)
    if g>=T_OPEN-0.3: prop(im,'padlock',820,620,150,g,T_OPEN-0.3,open_=True,sfx='success')
    if g>=T_OPEN: bigchip(im,'open source',980,g,T_OPEN,72)
    teaser(im,'nanti ada kamus PDF-nya',g,5.0,7.5)
    return im
# ------------------------------------------------------------------ S2  8.8 - 17.72  resep warung di dinding; boleh baca, masak, memperbaiki
T_RESEP=wt('resep',10.5); T_TEMPEL=wt('ditempel',12); T_DINDING=wt('dinding',12.6)
def recipe(im,g,t0,cx=540,cy=700):
    """a recipe sheet pinned on the warung wall; its lines write themselves in"""
    if g<t0: return
    p=eb((g-t0)/0.5); w,h=400,430; L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((0,0,w-1,h-1),radius=10,fill=(252,246,226),outline=(24,19,18),width=5)
    d.text((w//2,62),'RESEP',font=font(52,'Bold'),fill=(170,60,40),anchor='mm')
    for r in range(6):
        u=cl((g-t0-0.4-r*0.25)/0.3)
        if u<=0: continue
        yy=130+r*52; d.rounded_rectangle((40,yy,40+(w-80-(r*37)%120)*u,yy+16),radius=8,fill=(90,80,70))
    tp=T_TEMPEL; k=(g-tp); wob=6*math.exp(-k*3.5)*math.sin(k*14) if k>0 else 0.0   # 'ditempel': the sheet swings on its pin
    L=L.rotate(-3+1.5*math.sin(g*1.3)+wob,expand=True,resample=Image.BICUBIC)
    pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2+(1-cl(p))*120),cl(p*2))
    if g>=tp-0.25:                               # the pin drops in from above at 'ditempel'
        u=eb((g-tp+0.25)/0.3); py=int(cy-h//2+4-(1-cl(u))*260)
        dd=ImageDraw.Draw(im); dd.ellipse((cx-20,py-18,cx+20,py+22),fill=RED2,outline=(24,19,18),width=4)
        if 0<=g-tp<0.3: cue(tp,'thump',-4)
def S2(g):
    ts=BND[2]; im=bg4(g,'navy')
    htxt(im,'Muridku sekalian,',540,HY,60,g,ts+0.1) if g<T_RESEP-0.2 else htxt(im,'Resep di dinding',540,HY,62,g,T_RESEP-0.2)
    d=ImageDraw.Draw(im,'RGBA')                  # the warung wall: wooden planks
    a=int(255*cl((g-ts)/0.4))
    for k in range(6): d.rectangle((90,480+k*95,990,480+k*95+88),fill=(120,84,52,int(a*0.55)),outline=(70,48,30,int(a*0.7)),width=3)
    recipe(im,g,ts+0.2,540,710)
    if g>=T_DINDING and g<wt('baca',14)-0.1: label(im,'dinding warung',540,1000,g,T_DINDING,'c',36,YEL,INK)
    for t,kind,txt,x in ((wt('baca',14),'eye','baca',240),(wt('masak',15),'wajan','masak',540),(wt('memperbaiki',16.5),'wrench','perbaiki',800)):
        disc(im,x,990,60,g,t,kind,txt)
    return im
# ------------------------------------------------------------------ S3  17.72 - 21.39  BAIM: "Resep sambal mamaku juga, Ketua?" "Itu tetap rahasia!"
T_RAHASIA=wt('rahasia',20)
def S3(g):
    ts=BND[3]; im=bg4(g,'navy')
    htxt(im,'Resep sambal?',540,HY,64,g,ts+0.05) if g<wt('itu',19.5) else htxt(im,'Tetap rahasia!',540,HY,66,g,wt('itu',19.5))
    prop(im,'jar',640,760,300,g,ts+0.15)
    if g>=wt('itu',19.5): prop(im,'padlock',640,860,170,g,wt('itu',19.5),sfx='thump')
    if g>=T_RAHASIA: sticker(im,'RAHASIA',640,600,g,T_RAHASIA,-10,RED2,WHITE,56)
    say(im,'Resep sambal mamaku juga, Ketua?',g,17.83,19.63,w=440)
    return im
# ------------------------------------------------------------------ S4  21.39 - 25.38  "Kode aplikasi, web, sampai servernya terbuka di GitHub."
ROW_M=ui(P_REPO,'mobile Public'); ROW_A=ui(P_REPO,'api Public'); ROW_W=ui(P_REPO,'web Public')
KS_REPO=[(21.4,(260,190,1.4)),(wt('web',22.4)-0.35,(260,200,1.4)),(wt('web',22.4)+0.15,(260,520,1.4)),(25.4,(260,535,1.45))]; BOX_REPO=(160,600,870,1120)
def S4(g):
    ts=BND[4]; im=bg4(g,'navy')
    htxt(im,'Terbuka di GitHub',540,HY,62,g,ts+0.1)
    picwin(im,img('github_org_profile.png'),g,[(ts,(336,72,1.07)),(25.4,(336,72,1.1))],(160,505,870,575),ts+0.05,rad=18)
    picwin(im,img('github_repos.png'),g,KS_REPO,BOX_REPO,ts+0.2)
    for rect,t,t1 in ((ROW_M,wt('aplikasi',21.6),wt('web',22.4)-0.45),(ROW_W,wt('web',22.4)+0.15,None),(ROW_A,wt('servernya',23.4),None)):
        hlpic(im,rect,KS_REPO,BOX_REPO,g,t,t1)   # mobile scrolls off when the camera pans down to web/api
    if g>=wt('terbuka',24): sticker(im,'publik, GPL v3',640,1040,g,wt('terbuka',24),-6,YEL,INK,42)
    return im
# ------------------------------------------------------------------ S5  25.38 - 28.1  RINO: "Tapi data kamusnya pasti dikunci, kan?"
def S5(g):
    ts=BND[5]; im=bg4(g,'navy')
    htxt(im,'Data dikunci?',540,HY,64,g,ts+0.05)
    prop(im,'safe',640,760,420,g,ts+0.05)
    prop(im,'padlock',640,560,150,g,ts+0.35,sfx='thump')
    if g>=ts+0.5: label(im,'Kamus',640,1000,g,ts+0.5,'c',34,YEL,INK)
    say(im,'Tapi data kamusnya pasti dikunci, kan?',g,25.57,27.99,w=460)
    return im
# ------------------------------------------------------------------ S6  28.1 - 30.85  INAMA SYUDUDU! (crowd: ooh)
T_INAMA=wt('inama',28)
def S6(g):
    ts=BND[6]; im=bg4(g,'navy')
    op=cl((g-T_INAMA-0.2)/0.6)
    prop(im,'safe',540,780,420,g,-9,sfx=None,open_=round(op*5)/5)
    if g<T_INAMA+0.15: prop(im,'padlock',540,580,150,g,-9,sfx=None)
    else:                                        # the padlock snaps open and flies off
        v=eio3((g-T_INAMA-0.15)/0.6); L=PR.get('padlock',150,open_=True).rotate(v*-160,expand=True,resample=Image.BICUBIC)
        pa(im,L,int(540-L.width/2+v*420),int(580-L.height/2-v*380+v*v*200),1-cl(v*1.2-0.2))
    word_tiles(im,g,T_INAMA+0.5,540,760)
    bigchip(im,'INAMA SYUDUDU!',HY+10,g,T_INAMA,78)
    crowd(im,g,[29.75],1000)
    return im
# ------------------------------------------------------------------ S7  30.85 - 39.47  kosakata dibagikan, database SQLite; isinya kata, makna, contoh; tanpa akun, tanpa email
T_DB=wt('database',32.5); T_ISI=wt('isinya',34.5); T_TANPA=wt('tanpa',37)
H_ERD=ui(P_ERD,'SambasKu Database (public dataset)')
KS_ERD=[(30.85,(410,190,0.95)),(T_DB,(410,190,0.97)),(T_ISI-0.2,(442,560,1.0)),(39.5,(442,600,1.05))]; BOX_ERD=(150,520,870,880)
def S7(g):
    ts=BND[7]; im=bg4(g,'navy')
    if g<T_DB: htxt(im,'Kosakata dibagikan',540,HY,60,g,ts+0.1)
    elif g<T_TANPA: htxt(im,'Database SQLite',540,HY,62,g,T_DB)
    else: htxt(im,'Tanpa data pribadi',540,HY,58,g,T_TANPA)
    picwin(im,img('readme_database_erd.png'),g,KS_ERD,BOX_ERD,ts+0.1)
    hlpic(im,H_ERD,KS_ERD,BOX_ERD,g,T_DB,T_ISI-0.3)
    if g<T_TANPA-0.1:
        for k,(w,t) in enumerate((('kata',wt('kata',35)),('makna',wt('makna',35.5)),('contoh',wt('contoh',36.5)))):
            if g>=t: ychip(im,w,250+k*275,930,g,t,48,YEL,INK)
    else:
        for k,(kind,txt) in enumerate((('person','akun'),('mail','email'))):
            crossed(im,g,T_TANPA-0.1+k*0.12,kind,txt,340+k*400,975,(wt('tanpa',37)+0.2,wt('email',38.5))[k])
    return im
# ------------------------------------------------------------------ S8  39.47 - 44.06  RINO: "Aku bisa bikin aplikasi sendiri, dong!" "Boleh! Asal sebut sumbernya."
T_BOLEH=wt('boleh',41.5); T_SUMBER=wt('sumbernya',42.5)
def mini_app(im,g,t0,cx,cy):
    """Rino's own little app (drawn, generic) popping out of his laptop: title + three word rows"""
    if g<t0: return
    p=eb((g-t0)/0.5); w,h=300,420; L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((0,0,w-1,h-1),radius=36,fill=(16,18,20,255)); d.rounded_rectangle((10,10,w-11,h-11),radius=28,fill=(9,9,11,255))
    d.text((w//2,56),'Aplikasi Rino',font=font(28,'Bold'),fill=WHITE,anchor='mm')
    for j in range(4):
        yy=100+j*74; d.rounded_rectangle((26,yy,w-26,yy+60),radius=14,fill=(24,24,27))
        d.rounded_rectangle((42,yy+14,120+j*20,yy+28),radius=6,fill=YEL); d.rounded_rectangle((42,yy+36,200-j*16,yy+44),radius=4,fill=(80,80,88))
    s=max(0.05,cl(p,0,1.08)); L=L.resize((max(1,int(w*s)),max(1,int(h*s))),Image.BILINEAR)
    pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2-(1-cl(p))*-80),cl(p*2))
def S8(g):
    ts=BND[8]; im=bg4(g,'navy')
    htxt(im,'Bikin aplikasi sendiri?',540,HY,58,g,ts+0.05) if g<T_BOLEH else htxt(im,'Boleh!',540,HY,72,g,T_BOLEH)
    chibi(im,'rino','laptop',330,1040,330,g,ts+0.1)
    mini_app(im,g,ts+0.8,700,760)
    if g>=T_SUMBER: ychip(im,'asal sebut sumbernya',520,1060,g,T_SUMBER,44)
    say(im,'Aku bisa bikin aplikasi sendiri, dong!',g,39.58,41.46,w=440)
    return im
# ------------------------------------------------------------------ S9  44.06 - 50.11  "Nah, ini paling seru." pipeline -> "Kamus Bahasa Sambas versi PDF juga sudah rilis, gratis."
T_KAMUS=wt('kamus',46.3); T_RILIS=wt('rilis',48)
KS_COV=[(44,(691,1000,0.217)),(51,(691,1000,0.225))]; BOX_COV=(150,540,450,975)
KS_REL=[(44,(287,256,0.7)),(51,(287,270,0.73))]; BOX_REL=(480,540,880,900)
H_LATEST=ui(P_REL,'Latest'); H_ASSET=ui(P_REL,'Kamus-Bahasa-Sambas-v8.pdf')
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    if g<T_KAMUS-0.15:
        htxt(im,'Nah, ini paling seru',540,HY,60,g,ts+0.1)
        pipeline(im,g,ts+0.1,[44.75,45.35,45.95],y=700)
        if g>=45.95: label(im,'otomatis',540,900,g,45.95,'c',34,YEL,INK)
    else:
        htxt(im,'Kamus PDF sudah rilis',540,HY,58,g,T_KAMUS-0.15)
        picwin(im,img('cover_kamus_pdf.webp'),g,KS_COV,BOX_COV,T_KAMUS-0.15,rad=18)
        picwin(im,img('github_release_pdf_v8.png'),g,KS_REL,BOX_REL,T_RILIS-0.6,rad=22)
        hlpic(im,H_LATEST,KS_REL,BOX_REL,g,T_RILIS)
        hlpic(im,H_ASSET,KS_REL,BOX_REL,g,T_RILIS+0.4)
        loupe(im,img('github_release_pdf_v8.png'),H_ASSET,g,T_RILIS+0.5,DUR,630,1000,scale=1.9,src=pic_pt(((H_ASSET[0]+H_ASSET[2])/2,(H_ASSET[1]+H_ASSET[3])/2),KS_REL,BOX_REL,g))
        if g>=wt('gratis',49): ychip(im,'gratis',300,890,g,wt('gratis',49),46,GREEN,WHITE)
        chibi(im,'rino','cheer',300,1130,170,g,T_RILIS+0.2)
    return im
# ------------------------------------------------------------------ S10 50.11 - 54.8  SANTRI: "Bisa dicetak buat nenek, Ketua?" "Bisa! Teksnya bisa dicari."
T_BISA=wt('bisa',52); T_CARI=wt('dicari',53.5)
def S10(g):
    ts=BND[10]; im=bg4(g,'navy')
    htxt(im,'Dicetak buat nenek?',540,HY,58,g,ts+0.05) if g<T_BISA else (htxt(im,'Bisa!',540,HY,72,g,T_BISA) if g<T_CARI-0.4 else htxt(im,'Teks bisa dicari',540,HY,60,g,T_CARI-0.4))
    page_card(im,g,ts+0.6,700,720,w=300,h=380,rot=3)
    prop(im,'printer',700,960,340,g,ts+0.1,sfx=None)
    if 0<=g-ts-0.6<0.4: cue(ts+0.6,'paper',-4)
    if g>=T_CARI-0.4:                            # magnifier slides over the page, one entry lights up
        u=eio3((g-T_CARI+0.4)/0.6); x=int(560+180*u); y=int(640+40*u); d=ImageDraw.Draw(im,'RGBA')
        d.rounded_rectangle((610,680,800,712),radius=8,fill=YEL+(int(150*cl(u*2)),))
        d.ellipse((x-62,y-62,x+62,y+62),outline=WHITE,width=12); d.line((x+44,y+44,x+100,y+100),fill=WHITE,width=18)
    if g>=T_BISA: chibi(im,'rino','laptop',260,1120,170,g,T_BISA+0.2,sfx=None)
    say(im,'Bisa dicetak buat nenek, Ketua?',g,50.22,52.0,w=440)
    return im
# ------------------------------------------------------------------ S11 54.8 - 59.05  "Dua ribu enam ratus lebih entri, hasil kontribusi nyata warga." BETUL APA BETUL? -> BETULLL!
H_ENTRI=ui(P_COVER,'2685 entri')
KS_COV2=[(54.8,(691,1000,0.21)),(59.0,(691,1050,0.22))]; BOX_COV2=(390,540,690,970)
def S11(g):
    ts=BND[11]; im=bg4(g,'navy')
    htxt(im,'Hasil kontribusi warga',540,HY,56,g,ts+0.05)
    person_dots(im,g,ts+0.3,26,540,760,330)
    picwin(im,img('cover_kamus_pdf.webp'),g,KS_COV2,BOX_COV2,ts+0.05,rad=16)
    loupe(im,img('cover_kamus_pdf.webp'),H_ENTRI,g,ts+0.4,wt('kontribusi',57)-0.1,540,1050,scale=3.4,src=pic_pt(((H_ENTRI[0]+H_ENTRI[2])/2,(H_ENTRI[1]+H_ENTRI[3])/2),KS_COV2,BOX_COV2,g))
    counter(im,2685,540,470,56,g,ts+0.5,dur=2.0,suffix=' entri',col=YEL)
    if g>=wt('kontribusi',57): ychip(im,'kontribusi nyata warga',540,1010,g,wt('kontribusi',57),46)
    return im
# ------------------------------------------------------------------ S12 59.05 - 62.45  BETUL APA BETUL? -> crowd: BETULLL!
def S12(g):
    ts=BND[12]; im=bg4(g,'navy')
    betul(im,g,wt('betul',59),BETUL_T)
    return im
# ------------------------------------------------------------------ S13 62.45 - 68.87  RINO: "Terus, nama kita dapat tempat, Ketua?" "Di halaman kredit, satu nama bersama: Warga Sambas."
H_KREDIT=ui(P_PDFR,'Halaman kredit: satu baris kolektif "Warga Sambas" saja. Daftar nama per user (API /users/contributors'); T_WARGA=wt('warga',67.5)
KS_PDFR=[(62.45,(443,330,0.95)),(wt('halaman',65)-0.1,(443,330,0.95)),(wt('halaman',65)+0.6,(443,540,0.95)),(69,(443,560,0.98))]; BOX_PDFR=(90,500,880,880)
def S13(g):
    ts=BND[13]; im=bg4(g,'navy')
    if g<wt('halaman',65)-0.1: htxt(im,'Nama kita?',540,HY,64,g,ts+0.05)
    elif g<T_WARGA-0.1: htxt(im,'Halaman kredit',540,HY,62,g,wt('halaman',65)-0.1)
    else: htxt(im,'Satu nama bersama',540,HY,58,g,T_WARGA-0.1)
    picwin(im,img('readme_kamus_pdf.png'),g,KS_PDFR,BOX_PDFR,ts+0.1)
    hlpic(im,H_KREDIT,KS_PDFR,BOX_PDFR,g,wt('kredit',65.3))
    if g>=T_WARGA:
        bigchip(im,'Warga Sambas',950,g,T_WARGA,64)
        if g<T_WARGA+0.7: burst(im,540,1000,g,T_WARGA,16,300)
    if g<64.95: qbubble(im,880,600,g,63.0,46)
    say(im,'Terus, nama kita dapat tempat, Ketua?',g,62.54,64.8,w=460)
    return im
# ------------------------------------------------------------------ S14 68.87 - 78.27  wajib sebut sumber, lisensi sama; NAPI: "Jadi nggak bisa diaku-aku, ya!" "Tepat! Bahasa kita milik bersama."
T_SUM=wt('sumber',70); T_LIS=wt('lisensi',71.5); T_DIAKU=wt('diaku',73.5); T_TEPAT=wt('tepat',75.3); T_BERSAMA=wt('bersama',77)
KS_COV3=[(68.8,(691,1000,0.2)),(78.3,(691,1000,0.21))]; BOX_COV3=(400,520,680,920)
def S14(g):
    ts=BND[14]; im=bg4(g,'navy')
    if g<T_DIAKU-0.4: htxt(im,'Sebut sumber, bagi sama',540,HY,54,g,ts+0.05)
    elif g<T_TEPAT: htxt(im,'Nggak bisa diaku-aku',540,HY,56,g,T_DIAKU-0.4)
    else: htxt(im,'Milik bersama',540,HY,64,g,T_TEPAT)
    picwin(im,img('cover_kamus_pdf.webp'),g,KS_COV3,BOX_COV3,ts+0.05,rad=16)
    disc(im,220,660,74,g,T_SUM,'person','sebut sumber')
    disc(im,860,660,74,g,T_LIS,'book','lisensi sama')
    if g>=T_LIS+0.4: label(im,'CC BY-SA 4.0',540,486,g,T_LIS+0.4,'c',36,YEL,INK)
    if T_DIAKU-0.2<=g<T_TEPAT+0.6:               # a 'PUNYAKU' stamp slams onto the cover, then bounces off
        u=(g-(T_DIAKU-0.2)); fall=max(0.0,u-0.9)
        sticker(im,'PUNYAKU',540+int(fall*500),720-int(fall*300)+int(fall*fall*900),g,T_DIAKU-0.2,-12+fall*200,RED2,WHITE,54,sfx=False)
        if 0<=u<0.3: cue(T_DIAKU-0.2,'stamp',-2)
        if 0.9<=u<1.2: cue(T_DIAKU+0.7,'boing',-3)
    if g>=T_BERSAMA-0.2: ychip(im,'milik bersama',540,1050,g,T_BERSAMA-0.2,52,GREEN,WHITE)
    say(im,'Jadi nggak bisa diaku-aku, ya!',g,73.09,75.23,w=420)
    return im
# ------------------------------------------------------------------ S15 78.27 - end  KEPROK ATUH! -> CTA (unduh PDF di GitHub, tambah kata) + adu pilihan; loops to the hook laptop
CTA=dict(screen=lambda: screen4(img('github_release_pdf_v8.png'),(287,60,1.0)),confetti_t=wt('keprok',78.3),title='Unduh PDF di GitHub',
         title_t=wt('unduh',80.3),chip='github.com/sambasku',chip_t=wt('github',81),
         comment=(wt('kamu',85.8),wt('tulis',88.5),'Game tebak kata atau','stiker WhatsApp?'),loop=dict(draw=hook_draw))
def S15(g): return keprok(g,BND[15],wt('keprok',78.3))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14,S15]

TRANS={1:'zoom',2:'sweep',3:'whip',4:'stack',5:'cut',6:'glitch',7:'match',8:'whip',9:'dip',10:'sweep',11:'zoom',12:'cut',13:'whip',14:'stack',15:'cut'}
SFX=[
    [4.4,'crowd_laugh',-8],                                # "Justru sengaja!" (laughs)
    [T_OPEN,'impact',-4],                                  # open source
    [T_RAHASIA,'stamp',-2],                                # RAHASIA
    [T_INAMA,'chime',0],                                   # "INAMA SYUDUDU!"
    [29.75,'crowd_ooh',0],                                 # penonton: Ooooh!
    [T_INAMA+0.5,'whoosh',-6],                             # word cards burst out of the safe
    [T_BOLEH,'success',-3],
    [T_RILIS,'success',-1],                                # PDF sudah rilis
    [T_BISA,'chime',-4],
    [BETUL_T,'crowd_betul',0],                             # penonton: BETULLL!
    [T_WARGA,'sparkle',-2],                                # Warga Sambas
    [T_TEPAT,'chime',-2],                                  # "Tepat!"
    [wt('keprok',78.3)-0.05,'claps',0],                    # "KEPROK ATUH!"
    [wt('keprok',78.3)+0.2,'crowd_cheer',0],
    [CTA_T+0.35,'swell',0],
]
COVER=dict(title=['Kode dipajang','di internet?'],chip='sengaja: open source',bg='navy',
           screen=lambda: screen4(img('github_repos.png'),(407,40,1.0)),pose='gufron_point',t=7.9)

kit(globals(), 'scene_main')
