"""Episode 14 Siapa yang bayar: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py). Run from videos/14_siapa_yang_bayar/:  python work/scripts/render_video.py frames 3.5 --guides --marks"""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')
# ------------------------------------------------------------------ 14_siapa_yang_bayar: six voices (videos/14_siapa_yang_bayar/narasi.md)
# Presenter (mamaguf) = Gufron, the teacher. Lawan bicara, one at a time, sliding in from the left (DUO):
# Ibnul (hook, "iklan yang nyelip", "sponsornya dapat apa"), Santri (apple joke, Baleho), Baim (donation), Arman (sponsor,
# "Kayak aku!"), Napi ("makin tinggi", the closing question). speakers.py split the composed narration; input/ElevenLabs_14_jeda.wav
# = input/asli/*.mp3 with 0.5 / 1.3 / 0.6 s of silence added after INAMA, BETUL APA BETUL and KEPROK for the crowd.
# Screens: input/listing_sponsor.jpg + home_komunitas.jpg (Tuan, 2026-12-22, the only sponsor is public in the app);
# input/illust-splash.png = docs/sponsor deck mockup of the splash "Didukung oleh" (no business sponsor yet: the real row is
# hidden when empty), shown with an "ilustrasi" label and today's splashTagline painted over the old one.
# Not used: usaha-badge-demo.png (five tiers incl. Perunggu and "Pendukung" labels; the app has four tiers and "Sponsor").
CTA_T=77.6                       # iris reveal of the closing card (the pause before "Yuk, jadi pendukung resmi")
SUN={17}
PIP=set()
HOLD=[(30.85,31.08)]             # still beat before "INAMA SYUDUDU!"
MUSIC_DIP=[(30.8,32.6),(50.1,52.8),(68.3,69.9),(75.9,77.7)]   # INAMA + ooh, BETULLL, "masih kosong", KEPROK
SFX_MAX_PM=38
BETUL_T=51.55                    # the crowd answers in the 1.6 s left after "BETUL?"
DUO=[(-0.5,7.3),(19.95,22.0),(29.1,30.8),(35.95,47.15),(52.8,54.75),(65.45,67.35),(71.55,73.3)]
READ=[]
# Gufron: listens (arms, flipped toward the lawan) in the DUO windows; point = a claim / at the viewer; open = explaining
CUES=mk_cues([(0.0,'gufron_arms',1),(7.45,'gufron_point',0),(9.6,'gufron_think',0),(10.85,'gufron_point',0),
    (12.25,'gufron_open',0),(16.1,'gufron_point',0),(19.9,'gufron_arms',1),(22.3,'gufron_open',0),(25.9,'gufron_point',0),
    (29.0,'gufron_arms',1),(31.0,'gufron_point',0),(32.95,'gufron_open',0),(34.75,'gufron_point',0),(35.9,'gufron_arms',1),
    (47.3,'gufron_open',0),(50.15,'gufron_point',0),(52.7,'gufron_arms',1),(55.0,'gufron_open',0),(58.85,'gufron_point',0),
    (61.1,'gufron_open',0),(65.4,'gufron_arms',1),(67.5,'gufron_point',0),(68.25,'gufron_arms',0),(71.5,'gufron_arms',1),
    (73.05,'gufron_point',0),(75.95,'gufron_open',0)])
# the lawan of each window (the character swaps on the roll-call cuts, hidden by the scene transition)
LCUES=mk_cues([(0.0,'ibnul_think',1),(1.4,'ibnul_point',1),(6.3,'ibnul_open',1),(19.9,'santri_think',1),
    (29.0,'ibnul_think',1),(35.9,'baim_point',1),(37.4,'baim_open',1),(39.82,'santri_point',1),(42.94,'arman_open',1),
    (52.7,'ibnul_think',1),(65.4,'napi_think',1),(71.5,'arman_point',1)])
REACT=[(7.5,'laugh'),(10.95,'sparkle'),(21.2,'laugh'),(31.1,'shock'),(34.9,'sparkle'),(49.4,'jump'),(67.58,'sparkle'),
       (68.35,'sad'),(73.2,'sparkle'),(76.1,'jump')]
LREACT=[(0.2,'confused'),(6.45,'shock'),(20.15,'sad'),(29.3,'confused'),(38.45,'laugh'),(44.1,'sparkle'),(53.0,'confused'),
        (65.6,'confused'),(71.65,'laugh')]
PUNCH=[(7.8,0.04),(16.2,0.035),(31.1,0.045),(38.5,0.04),(49.4,0.04),(67.6,0.04)]   # >= 6 s apart
VIDS={}

# ------------------------------------------------------------------ 14: pieces
GOLD_T=(251,191,36); TIERS=[('Perak',(148,163,184)),('Emas',(251,191,36)),('Intan',(34,211,238)),('Mustika',(167,139,250))]  # sponsorTierColor, dark
IMG={}
def img(name):
    if name not in IMG: IMG[name]=Image.open(C.IN+name).convert('RGB')
    return IMG[name]
P_LIST=C.IN+'listing_sponsor.jpg'; P_KOM=C.IN+'home_komunitas.jpg'
def splash_src():
    """dark-theme phone of the deck mockup, with today's splashTagline painted over 'Direktori digital ...'"""
    if 'splash' not in IMG:
        s=img('illust-splash.png').crop((475,122,755,742)).copy(); d=ImageDraw.Draw(s)
        bgc=s.getpixel((20,215)); d.rectangle((10,198,270,232),fill=bgc)
        d.text((140,214),'Rumah Digital Bahasa & Budaya Sambas',font=_fit('Rumah Digital Bahasa & Budaya Sambas',13,250,'Regular'),fill=(150,150,156),anchor='mm')
        IMG['splash']=s
    return IMG['splash']
def picwin(im,src,g,ks,box,t0,al=1.0,rad=34):
    """a window onto a picture: ks = [(t,(cx,cy,zoom))] source-centre camera keys (vk easing), box = canvas rect; pops in"""
    if g<t0: return
    cx,cy,z=vk(g,ks); x0,y0,x1,y1=box; bw,bh=x1-x0,y1-y0
    sw,sh=bw/z,bh/z; L=src.crop((int(cx-sw/2),int(cy-sh/2),int(cx+sw/2),int(cy+sh/2))).resize((bw,bh),Image.BICUBIC).convert('RGBA')
    m=Image.new('L',(bw,bh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,bw-1,bh-1),radius=rad,fill=255); L.putalpha(m)
    p=eb((g-t0)/0.55); s=max(0.05,0.85+0.15*cl(p))
    if s<0.999: L=L.resize((int(bw*s),int(bh*s)),Image.BILINEAR)
    LY.note('card','pic',box,g)
    pa_sh(im,L,int((x0+x1)/2-L.width/2),int((y0+y1)/2-L.height/2+(1-cl(p))*60),cl(p*2)*al)
def bill(im,g,t0,kind,title,amt,per,cx,cy,w=600,h=170,paid=None,out=None,**kw):
    """bill card: prop icon left, title, amount, period pill; paid=t: a green 'ditanggung' check lands; out=t: leaves"""
    if g<t0: return
    if out is not None and g>out+0.4: return
    p=eb((g-t0)/0.5); L=glass(w,h,30).copy(); d=ImageDraw.Draw(L)
    ic=PR.get(kind,108,**kw); L.alpha_composite(ic,(26,(h-ic.height)//2))
    d.text((158,52),title,font=_fit(title,30,w-180,'Medium'),fill=SOFT,anchor='lm')
    d.text((158,112),amt,font=font(54,'Bold'),fill=WHITE,anchor='lm')
    f=font(26,'Bold'); tw=f.getlength(per)+36; xr=w-28
    d.rounded_rectangle((xr-tw,96,xr,132),radius=18,fill=YEL); d.text((xr-tw/2,114),per,font=f,fill=INK,anchor='mm')
    q=1-eoe((g-out)/0.4) if out is not None and g>=out else 1.0
    LY.note('card',title,(cx-w//2,cy-h//2,cx+w//2,cy+h//2),g)
    by=int(8*math.sin(g*2.0+cx*0.01+cy*0.02)); L=L.rotate(1.2*math.sin(g*1.6+cy*0.01),expand=True,resample=Image.BICUBIC)   # keeps swaying (anti-diam)
    pa_sh(im,L,int(cx-L.width/2+(1-q)*700),int(cy-L.height/2+(1-cl(p))*120+by),cl(p*2)*q)
    if paid is not None and g>=paid and q>0.5:
        u=eb((g-paid)/0.4); r=int(40*min(1.15,u)); bx,by=cx+w//2-30,cy-h//2+10
        dd=ImageDraw.Draw(im); dd.ellipse((bx-r,by-r,bx+r,by+r),fill=GREEN); glyph(dd,'check',bx,by,int(24*min(1,u)),WHITE,GREEN)
BILLS=[('store',dict(col=(52,120,230)),'Akun developer Google','US$25','sekali bayar'),('store',dict(col=(40,40,48),mark='bag'),'Akun developer Apple','US$99','per tahun'),
       ('server',{},'Biaya server','Server','tiap bulan'),('globe',{},'Biaya domain','Domain','tiap tahun')]
SLOT_X=[260,540,820]; SLOT_Y=700; WHO=['baim','santri','arman']; ROLE=['Donasi','Baleho','Sponsor']
def slots(im,g,t_in,lit=(),r=110,y=SLOT_Y,labels=True,dim=1.0):
    """the three penjaga: dark numbered silhouettes (open loop) until lit=[(t,i)] puts that character's face in"""
    d=ImageDraw.Draw(im,'RGBA')
    for i,x in enumerate(SLOT_X):
        ti=t_in+i*0.15
        if g<ti: continue
        p=eb((g-ti)/0.45); rr=int(r*cl(p,0.05,1.1)); yy=y+int(6*math.sin(g*2.2+i))
        on=[t for t,k in lit if k==i and g>=t]
        ring=YEL if on else (96,130,225)
        d.ellipse((x-rr,yy-rr,x+rr,yy+rr),fill=(14,26,72,int(235*dim)),outline=ring+(int(255*dim),),width=6)
        if on:
            u=eb((g-on[0])/0.45); hd=_head(WHO[i],'laugh' if WHO[i]=='baim' and 38.4<g<39.8 else 'smile',int(r*1.55*cl(u,0.05,1.1)),0,1.0)
            pa(im,hd,x-hd.width//2,yy+int(r*0.72)-hd.height,cl(u*2)*dim)
            if labels and g>=on[0]+0.2: label(im,ROLE[i],x,yy+r+34,g,on[0]+0.2,'c',30,YEL,INK)
        else:
            d.text((x,yy),str(i+1),font=font(int(r*0.9),'Bold'),fill=(96,130,225,int(255*dim)),anchor='mm')
        if 0<=g-ti<0.5 and not on: cue(ti,'pop',-6)
def adphone(im,g,t0,ads=(),crossed=None,clean=None,cx=540,y=560,w=380,h=520):
    """a dictionary screen (drawn, generic) that fills with grey example banners 'IKLAN' (ads=[t,...]); crossed=t strikes
    them; clean=t: they are gone and the screen reads 'bersih dari iklan'"""
    if g<t0: return
    p=eb((g-t0)/0.5); L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((0,0,w-1,h-1),radius=40,fill=(16,18,20,255)); d.rounded_rectangle((12,12,w-13,h-13),radius=30,fill=(9,9,11,255))
    d.text((36,58),'SambasKu',font=font(30,'Bold'),fill=(250,250,250),anchor='lm')
    d.rounded_rectangle((32,96,w-32,146),radius=16,fill=(24,24,27)); d.text((52,121),'Cari kata Sambas...',font=font(20,'Regular'),fill=(161,161,170),anchor='lm')
    for j in range(5):
        yy=170+j*64; d.rounded_rectangle((32,yy,w-32,yy+52),radius=14,fill=(24,24,27))
        d.rounded_rectangle((52,yy+14,150+j*24,yy+26),radius=6,fill=(60,60,66)); d.rounded_rectangle((52,yy+32,240-j*18,yy+40),radius=4,fill=(44,44,48))
    gone=clean is not None and g>=clean
    if not gone:
        for k,t in enumerate(ads):
            if g<t: continue
            u=eb((g-t)/0.3); bx=[(26,150,w-26,232),(40,300,w-40,380),(20,420,w-20,500),(60,240,w-60,300)][k%4]
            bh=bx[3]-bx[1]; sy=int(bh*(1-cl(u)))
            d.rounded_rectangle((bx[0],bx[1]+sy//2,bx[2],bx[3]-sy//2),radius=10,fill=(120,124,132),outline=(200,200,206),width=3)
            d.text(((bx[0]+bx[2])//2,(bx[1]+bx[3])//2),'IKLAN',font=font(int(30*cl(u,0.1,1)),'Bold'),fill=(235,235,240),anchor='mm')
            if crossed is not None and g>=crossed:
                v=eoe((g-crossed-k*0.06)/0.25); d.line((bx[0],bx[1],bx[0]+(bx[2]-bx[0])*v,bx[1]+(bx[3]-bx[1])*v),fill=RED2,width=8)
    LY.note('card','kamus',(cx-w//2,y,cx+w//2,y+h),g)
    pa_sh(im,L,cx-w//2,int(y+(1-cl(p))*140),cl(p*2))
    if gone: ychip(im,'bersih dari iklan',cx,y+h-40,g,clean,44,GREEN,WHITE)
def tierbadge(im,name,col,cx,cy,sz,g,t0):
    """sponsor tier pill: tier-coloured handshake-style dot + 'Sponsor <tier>'"""
    if g<t0: return
    if 0<=g-t0<0.5: cue(t0,'tick',-2)
    p=eb((g-t0)/0.4); f=font(sz,'Bold'); txt='Sponsor '+name; w=int(f.getlength(txt))+sz*2+40; h=int(sz*1.9)
    L=glass(w,h,h//2,(14,26,72,236),col+(255,)).copy(); d=ImageDraw.Draw(L)
    r=int(sz*0.42); d.ellipse((h//2-r,h//2-r,h//2+r,h//2+r),fill=col)
    d.text((h-4,h//2+1),txt,font=f,fill=WHITE,anchor='lm')
    s=max(0.05,cl(p,0,1.1)); L2=L.resize((max(1,int(w*s)),max(1,int(h*s))),Image.BILINEAR) if s<0.999 else L
    LY.note('pill',txt,(cx-w//2,cy-h//2,cx+w//2,cy+h//2),g)
    pa_sh(im,L2,int(cx-L2.width/2+6*math.sin(g*1.7+cy*0.03)),int(cy-L2.height/2+7*math.sin(g*2.3+cx*0.02)),cl(p*2))
def baleho(im,g,t0,t_promo,cx=540,y=560):
    """Baleho board (balehoHeaderTitle): the 4x6 grid, a 2x2 block becomes the promotion (hero art), 'Baleho' tab pill"""
    if g<t0: return
    p=eb((g-t0)/0.5); w,h=600,520; L=glass(w,h,32).copy(); d=ImageDraw.Draw(L)
    d.text((36,52),'Baleho SambasKu',font=font(34,'Bold'),fill=WHITE,anchor='lm')
    gx,gy,cs,gp=30,96,126,8; t_cells=t0+0.25
    for r in range(4):
        for c in range(4):
            tt=t_cells+(r*4+c)*0.025
            if g<tt: continue
            x=gx+c*(cs+gp)+12; yy=gy+r*(cs*0.75+gp)
            d.rounded_rectangle((x,yy,x+cs,yy+cs*0.75),radius=12,fill=(40,56,110),outline=(96,130,225),width=2)
    LY.note('card','baleho',(cx-w//2,y,cx+w//2,y+h),g)
    pa_sh(im,L,cx-w//2,int(y+(1-cl(p))*140),cl(p*2))
    if g>=t_promo:                               # the 2x2 promotion block slides into the top-left cells
        u=eb((g-t_promo)/0.45); bw=int(2*cs+gp); bh=int(2*cs*0.75+gp)
        hero=img('baleho_weekly_hero.webp').resize((bw,int(bw*1024/1536)),Image.LANCZOS).crop((0,0,bw,bh)).convert('RGBA')
        m=Image.new('L',(bw,bh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,bw-1,bh-1),radius=14,fill=255); hero.putalpha(m)
        dd=ImageDraw.Draw(hero); dd.rounded_rectangle((0,0,bw-1,bh-1),radius=14,outline=YEL,width=5)
        x=cx-w//2+gx+12; yy=y+gy
        pa(im,hero,int(x+(1-cl(u))*260),int(yy-(1-cl(u))*120),cl(u*2))
        if g>=t_promo+0.35: label(im,'Promosi berbayar',x+bw//2,yy+bh+30,g,t_promo+0.35,'c',28,YEL,INK)
def profile_card(im,g,t0,cx=540,y=840,w=600,h=130):
    """a profile row with the purple handshake-style sponsor badge (as on the Sponsor page), name left generic"""
    if g<t0: return
    p=eb((g-t0)/0.5); L=glass(w,h,30).copy(); d=ImageDraw.Draw(L)
    d.ellipse((24,h//2-42,108,h//2+42),fill=(70,84,128)); icon(d,'person',66,h//2,30,WHITE)
    d.text((132,h//2-18),'Akun sponsor',font=font(34,'Bold'),fill=WHITE,anchor='lm'); d.text((132,h//2+24),'@sponsor_sambasku',font=font(24,'Medium'),fill=SOFT,anchor='lm')
    bx=132+int(font(34,'Bold').getlength('Akun sponsor'))+30; col=(167,139,250)
    d.rounded_rectangle((bx-18,h//2-36,bx+18,h//2),radius=10,outline=col,width=4); d.line((bx-10,h//2-18,bx-2,h//2-10,bx+10,h//2-26),fill=col,width=4)
    LY.note('card','profil',(cx-w//2,y,cx+w//2,y+h),g)
    pa_sh(im,L,cx-w//2,int(y+(1-cl(p))*120),cl(p*2))
def stores_hook(im,g,t0):
    """frame 0: the two generic store tiles spin in and keep swaying (also the loop-back frame)"""
    for k,(x,kw) in enumerate(((350,dict(col=(52,120,230))),(730,dict(col=(40,40,48),mark='bag')))):
        ti=t0+k*0.2
        if g<ti: continue
        p=eb((g-ti)/0.6); L=PR.get('store',230,**kw); s=max(0.05,cl(p,0,1.1))
        L=L.resize((max(1,int(L.width*s)),max(1,int(L.height*s))),Image.BILINEAR).rotate((1-cl(p))*-200+6*math.sin(g*1.8+k),expand=True,resample=Image.BICUBIC)
        y=700+int(10*math.sin(g*2.1+k*1.3))
        LY.note('prop','store',(x-115,y-115,x+115,y+115),g)
        pa_sh(im,L,int(x-L.width/2),int(y-L.height/2),cl(p*2))
    if g>=t0+0.5: qbubble(im,540,560,g,t0+0.5,50)

# ------------------------------------------------------------------ S0  0 - 7.4  Ibnul: "gratis, kok bisa ada di Play Store dan App Store? Siapa yang bayar? Jual sawah, ya?"
T_SAWAH=wt('jual',6)
def S0(g):
    im=bg4(g,'navy')
    htxt(im,'Siapa yang bayar?',540,HY,64,g,-0.6)
    if g<T_SAWAH: stores_hook(im,g,-0.5)
    else:                                        # thought: a rice field with a DIJUAL sign
        k=eio3((g-T_SAWAH)/0.35); L=Image.new('RGBA',(W,H),(0,0,0,0)); stores_hook(L,g,-0.5); pa(im,L,0,0,1-k)
        prop(im,'sawah',540,760,460,g,T_SAWAH,sfx='boing'); prop(im,'sign',700,640,210,g,T_SAWAH+0.25,sfx=None)
        if g>=T_SAWAH+0.35: htxt(im,'DIJUAL',700,556,46,g,T_SAWAH+0.35,col=RED2)
    say(im,'Ketua, SambasKu kan gratis. Kok bisa ada di Play Store dan App Store? Siapa yang bayar?',g,-0.45,6.0,w=600,sz=34) if g<6.15 else say(im,'Jual sawah, ya?',g,6.3,7.3,w=420)
    return im
# ------------------------------------------------------------------ S1  7.4 - 12.05  "Sawah aman! Jawabannya: tiga penjaga." (open loop)
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    htxt(im,'Sawah aman!',540,HY,66,g,ts+0.1) if g<9.6 else htxt(im,'Jawabannya:',540,HY,62,g,9.6)
    if g<9.4:                                    # the sign is pulled out and thrown away, the field stays
        prop(im,'sawah',540,760,460,g,-9,sfx=None)
        v=eio3((g-7.9)/0.6) if g>=7.9 else 0.0
        L=PR.get('sign',210); L=L.rotate(v*120,expand=True,resample=Image.BICUBIC)
        pa(im,L,int(700-L.width/2+v*600),int(640-L.height/2-v*300+v*v*400),1-cl(v*1.2-0.2))
        if g>=8.0: cue(8.0,'scratch')
        if g>=8.6: ychip(im,'aman!',540,CY,g,8.6,52,GREEN,WHITE)
    else:
        slots(im,g,9.5,labels=False)
        if g>=wt('tiga',10): bigchip(im,'tiga penjaga',900,g,wt('tiga',10),66)
    teaser(im,'tiga penjaga, satu per satu',g,9.9,12.0)
    return im
# ------------------------------------------------------------------ S2  12.05 - 15.95  "Muridku sekalian, rilis aplikasi itu ada ongkosnya."
def S2(g):
    ts=BND[2]; im=bg4(g,'navy')
    htxt(im,'Muridku sekalian,',540,HY,60,g,ts+0.1) if g<13.45 else htxt(im,'Rilis ada ongkosnya',540,HY,58,g,13.45)
    logo_w(im,540,570,210,g,ts+0.2)
    for k,(x,kw) in enumerate(((330,dict(col=(52,120,230))),(750,dict(col=(40,40,48),mark='bag')))):
        prop(im,'store',x,940,230,g,wt('rilis',13)+0.1+k*0.25,**kw)
        if g>=wt('rilis',13)+0.35+k*0.25:
            a=(540,760); b=(x,820); u=eoe((g-(wt('rilis',13)+0.35+k*0.25))/0.4)
            ImageDraw.Draw(im).line((a[0],a[1],a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u),fill=YEL,width=6)
    if g>=wt('ongkosnya',14.5): sticker(im,'ada ongkosnya',540,1040,g,wt('ongkosnya',14.5),-6,YEL,INK,50)
    return im
# ------------------------------------------------------------------ S3  15.95 - 22.2  Google sekali bayar, Apple tiap tahun; SANTRI: "Apelnya mahal juga, ya."
T_G=wt('google',16); T_A=wt('apple',18); T_APEL=wt('apple',20)
def S3(g):
    ts=BND[3]; im=bg4(g,'navy')
    htxt(im,'Akun developer',540,HY,62,g,ts+0.1)
    bill(im,g,T_G-0.15,*BILLS[0][:1],*BILLS[0][2:],540,650,w=700,h=190,**BILLS[0][1])
    bill(im,g,T_A-0.15,*BILLS[1][:1],*BILLS[1][2:],500,870,w=700,h=190,**BILLS[1][1])
    if g>=T_APEL:                                # the joke: a real apple with a giant price tag drops by the Apple card
        prop(im,'apple',900,880,170,g,T_APEL,sfx='boing')
        if g>=T_APEL+0.3: sticker(im,'mahal!',880,760,g,T_APEL+0.3,10,RED2,WHITE,46,sfx=False)
    say(im,'Apelnya mahal juga, ya.',g,20.0,21.95,w=440)
    return im
# ------------------------------------------------------------------ S4  22.2 - 29.04  server tiap bulan, domain tiap tahun
MONTHS=['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des']
T_SRV=wt('server',22); T_DOM=wt('domain',26)
def S4(g):
    ts=BND[4]; im=bg4(g,'navy')
    htxt(im,'Belum lagi...',540,HY,62,g,ts+0.1) if g<T_SRV else (htxt(im,'Server',540,HY,64,g,T_SRV) if g<T_DOM else htxt(im,'Domain',540,HY,64,g,T_DOM))
    bill(im,g,T_SRV-0.1,BILLS[2][0],BILLS[2][2],BILLS[2][3],BILLS[2][4],520,660,w=700,h=190)
    t_m=wt('bulan',24.5)-1.3
    if T_DOM>g>=t_m:                             # the month pill flips Jan -> Des, over and over: it keeps coming
        i=int((g-t_m)/0.22)%12; ychip(im,MONTHS[i],880,540,g,t_m,46,WHITE,INK)
    if g>=wt('tahun',28)-1.2:                    # the year pill rolls on: every year again
        ychip(im,str(2026+min(3,int((g-wt('tahun',28)+1.2)/0.45))),880,790,g,wt('tahun',28)-1.2,46,WHITE,INK)
    bill(im,g,T_DOM-0.1,BILLS[3][0],BILLS[3][2],BILLS[3][3],BILLS[3][4],520,900,w=700,h=190)
    return im
# ------------------------------------------------------------------ S5  29.04 - 30.95  Ibnul: "Pasti dari iklan yang nyelip, ya?"
ADS=[29.5,29.8,30.1,30.4]
def S5(g):
    ts=BND[5]; im=bg4(g,'navy')
    htxt(im,'Dari iklan?',540,HY,64,g,ts+0.05)
    adphone(im,g,ts,ADS,cx=650,y=520,h=470)
    if g>=29.6: label(im,'contoh',830,560,g,29.6,'c',26,(120,124,132),WHITE)
    say(im,'Pasti dari iklan yang nyelip, ya?',g,29.1,30.8,w=480)
    return im
# ------------------------------------------------------------------ S6  30.95 - 32.6  INAMA SYUDUDU! (crowd: ooh)
def S6(g):
    ts=BND[6]; im=bg4(g,'navy')
    adphone(im,g,-9,ADS,crossed=31.15,cx=540,y=560,h=360)
    bigchip(im,'INAMA SYUDUDU!',HY+10,g,31.1,78)
    crowd(im,g,[32.2],1000)
    return im
# ------------------------------------------------------------------ S7  32.6 - 35.95  "Kamus bersih dari iklan. Ini penjaganya."
def S7(g):
    ts=BND[7]; im=bg4(g,'navy')
    htxt(im,'Bersih dari iklan',540,HY,60,g,ts+0.1) if g<34.8 else htxt(im,'Ini penjaganya',540,HY,62,g,34.8)
    if g<34.85: adphone(im,g,-9,ADS,clean=wt('bersih',33),cx=540,y=560,h=470)
    else: slots(im,g,34.85,lit=[(35.4,0),(35.55,1),(35.7,2)],labels=False)
    return im
# ------------------------------------------------------------------ S8  35.95 - 39.82  BAIM: "Pertama, aku! Walaupun cuma seribu. Hahaha!"
T_1000=wt('seribu',37.5)
def S8(g):
    ts=BND[8]; im=bg4(g,'navy')
    htxt(im,'Penjaga 1: donasi',540,HY,58,g,ts+0.05)
    slots(im,g,-9,lit=[(ts+0.1,0)],y=600,r=80)
    if g>=T_1000-0.45:                           # a 1.000 note flies into slot 1 (generic note, not a real banknote)
        u=eio3((g-T_1000+0.45)/1.4); x=int(700-430*u); y=int(860-260*u); s=1-0.55*cl((u-0.6)/0.4)
        n=PR.get('banknote',int(300*s)); pa_sh(im,n,x-n.width//2,y-n.height//2,1-cl((u-0.85)/0.15))
        if u<0.85: htxt(im,'1.000',x+int(30*s),y,int(48*s),g,T_1000-0.45,col=GREEN_D14)
        if g>=T_1000-0.15: cue(T_1000-0.15,'kaching',-2)
    if g>=38.5: sticker(im,'sedikit tetap berarti',600,880,g,38.5,-5,YEL,INK,44)
    say(im,'Pertama, aku! Walaupun cuma seribu. Hahaha!',g,35.95,39.6,w=520)
    return im
GREEN_D14=(30,110,60)
# ------------------------------------------------------------------ S9  39.82 - 42.94  SANTRI: "Kedua, aku pasang promosi berbayar di Baleho."
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    htxt(im,'Penjaga 2: Baleho',540,HY,58,g,ts+0.05)
    baleho(im,g,ts+0.05,wt('promosi',40.5),y=540,cx=540)
    say(im,'Kedua, aku pasang promosi berbayar di Baleho.',g,39.9,42.8,w=520)
    return im
# ------------------------------------------------------------------ S10 42.94 - 47.27  ARMAN: "Ketiga, aku sponsor perorangan, buat biaya operasional tiap bulan."
def S10(g):
    ts=BND[10]; im=bg4(g,'navy')
    htxt(im,'Penjaga 3: sponsor',540,HY,58,g,ts+0.05)
    slots(im,g,-9,lit=[(-9,0),(-9,1),(ts+0.1,2)],y=600,r=80)
    if g>=wt('perorangan',44): ychip(im,'sponsor perorangan',540,780,g,wt('perorangan',44),46)
    prop(im,'calendar',820,900,170,g,wt('operasional',45.5)-0.2)
    if g>=wt('bulan',46.4): label(im,'tiap bulan',820,1010,g,wt('bulan',46.4),'c',30,YEL,INK)
    say(im,'Ketiga, aku sponsor perorangan, buat biaya operasional tiap bulan.',g,43.0,47.1,w=520,sz=34)
    return im
# ------------------------------------------------------------------ S11 47.27 - 50.07  "Berkat mereka, SambasKu tetap gratis!"
def S11(g):
    ts=BND[11]; im=bg4(g,'navy')
    htxt(im,'Berkat mereka',540,HY,62,g,ts+0.05)
    slots(im,g,-9,lit=[(-9,0),(-9,1),(-9,2)],y=560,r=70,labels=False)
    for k in range(4):                           # the four costs as tiles, each gets its green check
        b=BILLS[k]; x=190+k*200; y=800; ti=ts+0.05+k*0.12
        if g<ti: continue
        p=eb((g-ti)/0.45); L=glass(176,200,28).copy(); ic=PR.get(b[0],110,**b[1]); L.alpha_composite(ic,(33,22))
        ImageDraw.Draw(L).text((88,168),b[3],font=_fit(b[3],26,160,'Bold'),fill=WHITE,anchor='mm')
        LY.note('card',b[3],(x-88,y-100,x+88,y+100),g); pa_sh(im,L,x-88,int(y-100+(1-cl(p))*100),cl(p*2))
        tp=47.7+k*0.32
        if g>=tp:
            u=eb((g-tp)/0.4); r=int(34*min(1.15,u)); dd=ImageDraw.Draw(im); bx,by=x+70,y-92
            dd.ellipse((bx-r,by-r,bx+r,by+r),fill=GREEN); glyph(dd,'check',bx,by,int(20*min(1,u)),WHITE,GREEN)
            if 0<=g-tp<0.4: cue(tp,'tick',-4)
    if g>=wt('gratis',49): bigchip(im,'tetap gratis!',CY+10,g,wt('gratis',49),66,GREEN,WHITE)
    return im
# ------------------------------------------------------------------ S12 50.07 - 52.75  BETUL APA BETUL? -> crowd: BETULLL!
def S12(g):
    ts=BND[12]; im=bg4(g,'navy')
    htxt(im,'Tetap gratis',540,HY,60,g,ts+0.05)
    betul(im,g,wt('betul',50),BETUL_T)
    return im
# ------------------------------------------------------------------ S13 52.75 - 54.9  Ibnul: "Terus, sponsornya dapat apa, Ketua?"
def S13(g):
    ts=BND[13]; im=bg4(g,'navy')
    htxt(im,'Sponsor dapat apa?',540,HY,58,g,ts+0.05)
    picwin(im,img('sponsor.webp'),g,[(ts,(400,200,1.0)),(55.0,(400,200,1.12))],(180,540,880,890),ts+0.05)
    if g>=53.6: qbubble(im,850,560,g,53.6,48)
    say(im,'Terus, sponsornya dapat apa, Ketua?',g,52.85,54.7,w=480)
    return im
# ------------------------------------------------------------------ S14 54.9 - 61.02  empat tingkat; semuanya dapat lencana Sponsor
T_TIER=[wt('perak',55.5),wt('emas',56.5),wt('intan',57),wt('mustika',57.5)]; T_LEN=wt('lencana',59)
def S14(g):
    ts=BND[14]; im=bg4(g,'navy')
    htxt(im,'Empat tingkat',540,HY,62,g,ts+0.1) if g<T_LEN-0.3 else htxt(im,'Semua dapat lencana',540,HY,56,g,T_LEN-0.3)
    for i,((nm,col),t) in enumerate(zip(TIERS,T_TIER)):
        y=1000-i*120 if g<T_LEN-0.3 else 600+i*0
        if g<T_LEN-0.3: tierbadge(im,nm,col,540,y,34+i*7,g,t)
    if g>=T_LEN-0.3:
        for i,(nm,col) in enumerate(TIERS):
            tierbadge(im,nm,col,300+(i%2)*460,600+(i//2)*110,32,g,-9)
        profile_card(im,g,T_LEN-0.1,y=820)
    return im
# ------------------------------------------------------------------ S15 61.02 - 68.13  splash: mulai Emas, pendukung resmi; NAPI: "Makin tinggi, makin besar?" Tepat!
# splash_src() coordinates (280 x 620 crop): Mustika row y 440, Intan 497, Emas 545..586
K_FULL=(140,300,0.92); K_PANEL=(140,500,1.85); K_EMAS=(140,560,2.3); K_MUST=(140,440,2.3)
T_TEP=wt('tepat',67)
def S15(g):
    ts=BND[15]; im=bg4(g,'navy')
    if g<wt('sebagai',63.5): htxt(im,'Mulai Emas',540,HY,62,g,ts+0.1)
    elif g<65.3: htxt(im,'Pendukung resmi kami',540,HY,56,g,wt('sebagai',63.5))
    elif g<T_TEP: htxt(im,'Makin tinggi, makin besar?',540,HY,52,g,65.3)
    else: htxt(im,'Tepat!',540,HY,70,g,T_TEP)
    ks=[(ts,K_FULL),(wt('pembuka',63)-0.2,K_FULL),(wt('sebagai',63.5)+0.1,K_PANEL),(wt('makin',65.2)-0.1,K_EMAS),(66.9,K_MUST),(68.2,K_MUST)]
    picwin(im,splash_src(),g,ks,(250,550,830,1130),ts+0.05,rad=40)
    sticker(im,'ilustrasi',860,600,g,ts+0.4,8,(70,84,128),WHITE,30,sfx=False)
    if g>=T_TEP:
        d=ImageDraw.Draw(im,'RGBA'); u=((g-T_TEP)%0.7)/0.7; r=int(150+60*u)
        d.rounded_rectangle((540-r*1.6,840-r*0.55,540+r*1.6,840+r*0.55),radius=30,outline=YEL+(int(255*(1-u)),),width=7)
        if g<T_TEP+0.6: burst(im,540,840,g,T_TEP,14,300)
    say(im,'Makin tinggi, makin besar, Ketua?',g,65.5,67.3,w=460)
    return im
# ------------------------------------------------------------------ S16 68.13 - 75.88  "Sayangnya masih kosong. Sponsornya baru perorangan." ARMAN: "Kayak aku!" "Logo usahamu bisa jadi yang pertama!"
T_PER=wt('sponsornya',69.8); T_LOGO=wt('logo',72.8)
def S16(g):
    ts=BND[16]; im=bg4(g,'navy')
    if g<T_PER: htxt(im,'Masih kosong',540,HY,64,g,ts+0.1)
    elif g<T_LOGO: htxt(im,'Baru perorangan',540,HY,62,g,T_PER)
    else: htxt(im,'Logo usahamu?',540,HY,64,g,T_LOGO)
    if g<T_PER-0.1:                              # the splash panel again: every slot empty (crickets)
        picwin(im,splash_src(),g,[(ts,K_PANEL),(T_PER,K_PANEL)],(250,560,830,1040),-9,rad=40)
        d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle((250,560,830,1040),radius=40,fill=(6,12,32,int(150*cl((g-ts-0.2)/0.5))))
        if g>=ts+0.4: sticker(im,'belum ada logo',540,800,g,ts+0.4,-6,(70,84,128),WHITE,48)
    elif g<T_LOGO-0.1:                           # the real Sponsor page: one individual sponsor
        nm=ui(P_LIST,'Hairul Mahir Achmad Sood',mode='text'); row=(14,nm[1]-26,575,nm[3]+52)
        mphone(im,g,T_PER-0.1,screen4(img('listing_sponsor.jpg'),view_on(P_LIST,row,frac=0.55),[(T_PER+0.4,T_LOGO,[row])],(),g))
        mark(im,g,T_PER+0.5,T_LOGO-0.3,row,'arrow','right')
        if g>=wt('perorangan',70.5): ychip(im,'sponsor perorangan',540,CY,g,wt('perorangan',70.5),46)
    else:                                        # back to the panel: the Mustika slot glows, waiting for a business
        picwin(im,splash_src(),g,[(T_LOGO,K_PANEL),(T_LOGO+0.8,K_MUST),(76,K_MUST)],(250,560,830,1040),T_LOGO-0.1,rad=40)
        d=ImageDraw.Draw(im,'RGBA'); u=((g-T_LOGO)%0.8)/0.8
        d.rounded_rectangle((300,690-int(10*u),780,950+int(10*u)),radius=30,outline=YEL+(int(255*(1-u)),),width=8)
        if g>=T_LOGO+0.5: ychip(im,'Logo usahamu di sini?',540,CY,g,T_LOGO+0.5,46)
    say(im,'Kayak aku!',g,71.6,73.25,w=300)
    return im
# ------------------------------------------------------------------ S17 75.88 - end  KEPROK ATUH! -> CTA (Baleho atau Komunitas) + adu pilihan; loops to the store tiles
CTA=dict(screen=lambda: screen4(img('home_komunitas.jpg'),(294,150,1.0)),confetti_t=wt('keprok',75.9),title='Jadi pendukung resmi',
         title_t=wt('pendukung',78),chip='lewat Baleho atau Komunitas',chip_t=wt('baleho',79.5),
         comment=(wt('warung',81),wt('tulis',84),'Warung kopi atau toko emas,','mana duluan jadi sponsor?'),loop=dict(draw=stores_hook))
def S17(g): return keprok(g,BND[17],wt('keprok',75.9))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14,S15,S16,S17]

TRANS={1:'zoom',2:'sweep',3:'stack',4:'match',5:'cut',6:'glitch',7:'zoom',8:'whip',9:'match',10:'sweep',11:'dip',12:'cut',
       13:'whip',14:'iris',15:'stack',16:'zoom',17:'cut'}
SFX=[
    [7.5,'crowd_laugh',-8],                                # "Sawah aman!" (laughs)
    [wt('tiga',10),'impact',-4],                           # tiga penjaga
    [T_G+0.1,'kaching',-4],[T_A+0.1,'kaching',-4],         # the developer bills
    [T_SRV+0.05,'thump',-4],*[[wt('bulan',24.5)-1.3+0.66*k,'tick',-8] for k in range(4)],[T_DOM+0.05,'thump',-4],
    [31.1,'chime',0],                                      # "INAMA SYUDUDU!"
    [32.2,'crowd_ooh',0],                                  # penonton: Ooooh!
    [wt('bersih',33)+0.1,'sparkle',-3],
    [38.5,'crowd_laugh',-2],                               # Baim "hahaha": the crowd laughs with him
    [wt('promosi',40.5)+0.1,'success',-3],
    [wt('gratis',49),'success',-1],
    [BETUL_T,'crowd_betul',0],                             # penonton: BETULLL!
    [wt('lencana',59)+0.1,'sparkle',-3],
    [T_TEP,'chime',-2],                                    # "Tepat!"
    [68.5,'crickets',-8],                                  # "masih kosong"
    [71.65,'boing',-4],                                    # Arman "Kayak aku!"
    [T_LOGO+0.5,'sparkle',-2],
    [wt('keprok',75.9)-0.05,'claps',0],                    # "KEPROK ATUH!"
    [wt('keprok',75.9)+0.2,'crowd_cheer',0],
    [CTA_T+0.35,'swell',0],
]
COVER=dict(title=['Gratis,','siapa yang bayar?'],chip='tiga penjaga SambasKu',bg='navy',
           screen=lambda: screen4(img('listing_sponsor.jpg'),(294,300,1.0)),pose='gufron_point',t=11.0)

kit(globals(), 'scene_main')
