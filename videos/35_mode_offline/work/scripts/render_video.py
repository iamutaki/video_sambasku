"""Episode 35_mode_offline: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/35_mode_offline/:
  python work/scripts/render_video.py frames 3.5 12.0 --guides --marks     stills + safe-zone audit + indicator check
  python work/scripts/render_video.py hook                                 the first 3 s: who, which face, words, motion
  python work/scripts/render_video.py all                                  full render (parallel)
The shot timings are a draft. After recording, align the 26 lines in speakers.json,
then retime the targets, poses and internal beats. SAMBASKU_PREVIEW=1 enables
the temporary presenter text only in the separate, silent preview workspace."""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')
kit(globals(), 'card_look')      # Tuan, 2026-12-25: flat card layout, one background colour per act, sunset closing

# The final question keeps both characters on screen.
CTA_T=DUR+1
TONES=['maroon','plum','teal','teal','maroon','teal','plum','navy','teal','plum','sun','sun']      # one mood per scene
SMOOTH_MOTION=True               # subpixel framing, one camera accent, sliding sheets and eased stack
ACTING=True                      # a dialog in DUO from 0 fills frame 0, the silent character listens (turns, leans, nods)
CROWD='stadium'                  # the BETUL / KEPROK audience: big, hops run through it as a wave
# Editorial time codes in seconds. Replace with measured cues once the take arrives.
from functools import lru_cache
PROOF = os.environ.get('SAMBASKU_PREVIEW') == '1'
REACTION_MARKS=False
if PROOF:
    GRADE=dict(grain=0,sat=1.0,warm=0)
    MBLUR=1
SUN={10,11}
PIP={2,3,7}
DUO=[(0,12.15),(28.6,46.7),(61.45,71.8),(78.45,DUR+1)]
CUES=mk_cues([(t,'gufron_'+pose,0) for t,pose in [
    (0,'think'),(2.9,'open'),(6,'arms'),(9.3,'point'),(12.75,'open'),(16.6,'point'),
    (23.7,'think'),(26.9,'point'),(30.65,'open'),(34.6,'think'),(37.8,'arms'),
    (42.95,'think'),(45.7,'point'),(49.1,'open'),(54.7,'point'),(58.3,'open'),
    (62,'arms'),(65.5,'think'),(68.6,'point'),(72.1,'open'),(75.1,'point'),(79,'open')]])
LCUES=mk_cues([(t,'baim_'+pose,1) for t,pose in [
    (0,'think'),(2.95,'open'),(5.35,'point'),(9.3,'arms'),(28,'think'),(30.7,'open'),
    (34.6,'point'),(38.1,'arms'),(42.9,'open'),(45.7,'think'),(61,'open'),
    (65.5,'think'),(68.2,'arms'),(78,'point'),(82.4,'open')]])
LREACT=[(0,'worried',2.6),(5.42,'confused'),(9.75,'sheepish',2),(29.18,'shock'),
        (34.6,'relieved',2.9),(39.25,'sheepish',2),(43.1,'cheeky',2.4),
        (62.1,'proud',2.9),(66,'worried',1.8),(68.2,'sheepish',2.6),(80.2,'cheeky',2.5)]
REACT=[(1.5,'confused'),(9.35,'laugh'),(14.0,'proud',2),(30.75,'jump'),
       (36.42,'shock'),(40.4,'laugh'),(45.9,'relieved',1.7),(58.32,'jump'),
       (65.52,'shock'),(69.7,'laugh'),(72.23,'jump'),(76.2,'proud',2.2)]
MUSIC_DIP=[(9.1,11.6),(32.45,35.1),(39.4,42),(67.85,70.65)]
READ=[(18.4,21.25),(24.25,26.8),(28.4,30.6),(46.2,48.9),(55,58.1)]
PUNCH=[(1.22,0.04),(34.68,0.05),(68.4,0.04)]
SFX_MAX_PM=36
SFX=[[2.94,'paper',-5],[9.45,'boing',-5],[11.53,'crowd_laugh',-6],[22.42,'blip',-5],
     [25.8,'pop',-6],[29.3,'blip',-5],[34.68,'chime',-6],[38.3,'scratch',-6],
     [41.74,'crowd_laugh',-6],[46.4,'blip',-5],[55.82,'pop',-5],
     [60.02,'crowd_betul',-5],[68.92,'boing',-4],[70.68,'crowd_laugh',-6],
     [73.4,'claps',-6],[73.52,'crowd_cheer',-6],[80.1,'paper',-6]]
TRANS={1:'match',2:'stack',3:'cut',4:'match',5:'iris',6:'zoom',7:'stack',
       8:'cut',9:'whip',10:'zoom',11:'match'}
PAPER=(255,246,221)
RUST=(179,59,43)
DARK=(13,20,43)
HOME=Image.open(os.path.join(_d,'asset_library/images/26_kata_hari_ini_home.png')).convert('RGB')     # real Beranda, until the ep 35 recording
HOME_TILE=(18,161,87,231)        # source px of the Cari Kata tile (locate.py check)
ICON=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','icon_cari_kata.png')).convert('RGBA')     # the app's own home_icons/cari_kata.svg
with open(os.path.join(os.path.dirname(__file__),'..','script.txt'),encoding='utf-8') as fp:
    SCRIPT=fp.read().splitlines()
with open(SP+'speakers.json',encoding='utf-8') as fp:
    LINES=json.load(fp)
if len(LINES)!=len(SCRIPT):
    raise SystemExit('Align the speaker timing to the 26 dialogue lines first.')

# The grocery slip, shop canopy, egg carton and omelette belong to Baim's errand.
@lru_cache(None)
def slip(which):
    art=Image.new('RGBA',(724,336))
    d=ImageDraw.Draw(art)
    d.rounded_rectangle((8,8,716,324),26,fill=PAPER)
    for x in range(26,714,24):
        d.ellipse((x-6,319,x+6,331),fill=(0,0,0,0))
    for i in range(10):
        x=8+i*71
        c=(237,97,66) if i%2==0 else (255,213,137)
        d.rounded_rectangle((x,9,x+70,75),24,fill=c)
        d.rectangle((x,8,x+70,40),fill=c)
    d.text((45,102),'TITIPAN EMAK',font=font(30),fill=RUST,anchor='lt')
    d.text((670,102),'WARUNG',font=font(30,'Medium'),fill=RUST,anchor='rt')
    d.line((45,153,674,153),fill=(213,193,158),width=3)
    d.text((42,224),'talok',font=font(87),fill=INK,anchor='lm')
    d.rounded_rectangle((474,175,675,283),20,fill=YEL)
    d.text((574,229),which,font=font(72),fill=INK,anchor='mm')
    return art

def shopping(im,g,amount,turn,y=900,kick=0.0):
    angle=turn+1.45*math.sin(g*2.9)
    a=slip(amount).rotate(angle,Image.BICUBIC,expand=True); k=1.04+0.05*kick
    a=a.resize((round(a.width*k),round(a.height*k)),Image.BICUBIC)
    y+=6*math.sin(g*3)
    pa(im,a,472-a.width//2,int(y-a.height/2))
    LY.note('grocery','talok '+amount,(90,y-190,854,y+190),g)

@lru_cache(None)
def shell(i):
    # Pear-shaped eggs. Each has a different position of the pale shell markings.
    size=3
    a=Image.new('RGBA',(120*size,144*size))
    d=ImageDraw.Draw(a)
    def oval(x,y,w,h,col):
        d.ellipse(((x-w)*size,(y-h)*size,(x+w)*size,(y+h)*size),fill=col)
    cream=(245,198,142) if i%3 else (255,229,184)
    for x,y,s,col in [(60,77,1.0,(206,128,77)),(57,74,.966,cream)]:
        pts=[(size*(x+54*s*math.cos(t)*(1+.18*math.sin(t))),size*(y+65*s*math.sin(t))) for t in np.arange(0,6.29,.05)]
        d.polygon(pts,fill=col)
    oval(39,46,9,16,(255,245,214))
    rng=random.Random(i+300)
    for j in range(8):
        oval(rng.randint(48,92),rng.randint(64,109),1.5,2,(195,126,74))
    return a.resize((120,144),Image.LANCZOS)

def carton(im,g,t,missing=False,top=712,hop=None):
    # The last slot stays empty on the return trip, until Baim shows the omelette. hop: the eggs jump one by one.
    d=ImageDraw.Draw(im)
    h=round(top+6*math.sin(g*2.7))
    pa(im,glass(746,346,42,(129,182,174,255),(129,182,174,255)),99,h); pa(im,glass(746,328,42,(205,235,211,255),(205,235,211,255)),99,h-4)
    LY.note('carton','telur',(99,h-4,845,h+346),g)
    for i in range(10):
        x,y=192+(i%5)*140,h+80+158*(i//5)
        d.ellipse((x-61,y-68,x+61,y+72),fill=(88,135,131))
        if missing and i==9:
            d.text((x,y),'?',font=font(73),fill=WHITE,anchor='mm')
            continue
        p=eb((g-t-.128*i)/.52)
        if p>0:
            img=shell(i).rotate(4*math.sin(g*2+i),Image.BILINEAR)
            v=(g-hop-.13*i)/.42 if hop else -1
            jump=42*math.sin(math.pi*v) if 0<v<1 else 0
            pa(im,img,x-60,round(y-74-75*(1-p)-jump),cl(p*1.6))

@lru_cache(None)
def breakfast():
    a=Image.new('RGBA',(480,340))
    d=ImageDraw.Draw(a)
    d.ellipse((12,10,469,335),fill=(210,237,230))
    d.ellipse((21,10,460,320),fill=(255,252,234))
    d.ellipse((41,24,440,306),outline=(40,113,130),width=9)
    d.ellipse((56,34,425,296),outline=(40,113,130),width=3)
    for dy,c in [(7,(186,82,20)),(0,(235,133,24)),(-4,(255,194,53))]:
        pts=[(240+(160+6*math.sin(13*t))*math.cos(t),164+dy+(107+7*math.cos(16*t))*math.sin(t)) for t in np.arange(0,6.3,.03)]
        d.polygon(pts,fill=c)
    rng=random.Random(35)
    for i in range(52):
        t=rng.random()*6.28
        r=rng.random()**.5
        x,y=238+145*r*math.cos(t),164+92*r*math.sin(t)
        d.rounded_rectangle((x,y,x+10,y+6),3,fill=[(231,125,29),(72,129,54),(255,227,108),(212,67,32)][i%4])
    return a
# The search and word pages are drawn extracts of the app until the ep 35 recording arrives, labelled "Ilustrasi".
APP=(10,10,12); FIELD=(38,38,42)
def search_page(n,found):
    """in-app search with the first n letters of talok typed; found = 0..1, the result row sliding in"""
    scr=Image.new('RGB',(SW,SH),APP); d=ImageDraw.Draw(scr)
    d.text((26,52),'Cari Kata',font=font(34),fill=WHITE,anchor='lm')
    pa(scr,glass(SW-44,84,22,FIELD+(255,),accent(3)+(255,)),22,92)
    d.text((46,134),'talok'[:n],font=font(42),fill=WHITE,anchor='lm')
    if n<5: x=50+font(42).getlength('talok'[:n]); d.line((x,112,x,156),fill=accent(3),width=4)
    if found>0:
        y=212+round(26*(1-found)); L=glass(SW-44,112,22,PAPER+(255,),PAPER+(255,)).copy(); e=ImageDraw.Draw(L)
        e.text((26,56),'talok',font=font(42),fill=INK,anchor='lm')
        e.line((SW-86,38,SW-70,56,SW-86,74),fill=INK,width=6,joint='curve'); pa(scr,L,22,y,cl(found*1.5))
    return scr

def beranda(g,taps=()):
    """the real home screen: a short look down (the blurred stories below row 835 stay under the fade) and back up"""
    top=vk(g,[(15.0,(294,88,1)),(16.6,(294,126,1)),(19.2,(294,126,1)),(20.7,(294,88,1))])
    return screen4(HOME,top,taps=taps,g=g)

def phone_in(im,g,scr,ts):
    x=540+7*math.sin(g*1.45); top=712+6*math.sin(g*2.15)+560*(1-eoe((g-ts)/.7))
    phone_crop(im,scr,x,top,LY.PHONE_S_WIDE,.03*math.sin(g*1.9),0,.006*math.cos(g*1.3),cl((g-ts)*5),fade=(1310,1490))

def magnify(im,g,t0,t1,cx=690,cy=972,r=152):
    """the tapped tile again, big enough to read on a phone: its own icon and name in a disc"""
    if not t0<=g<=t1+.2: return
    s=eb((g-t0)/.42)*(1-eio3((g-t1)/.2) if g>t1 else 1)
    if s<.06: return
    if 'mag' not in _CB:
        L=Image.new('RGBA',(2*r+22,2*r+22),(0,0,0,0)); m,_,_=_circle(r+11,r+11,r+9); n=m.shape[0]
        L.paste(accent(3)+(255,),(0,0),Image.fromarray(m)); m,x,y=_circle(r+11,r+11,r); L.paste(FIELD+(255,),(x,y),Image.fromarray(m))
        ic=ICON.resize((208,208),Image.LANCZOS); L.alpha_composite(ic,(r+11-104,18)); ImageDraw.Draw(L).text((r+11,r+86),'Cari Kata',font=font(46),fill=WHITE,anchor='mm'); _CB['mag']=L
    L=_CB['mag']; w=max(2,round(L.width*s)); pa(im,L.resize((w,w),Image.BICUBIC),round(cx-w/2),round(cy-w/2+4*math.sin(g*3)),cl(s*2))
    LY.note('card','Cari Kata',(cx-r-9,cy-r-9,cx+r+9,cy+r+9),g)

def plate(im,g,t0,h,col,y=716,w=780):
    """flat hero card, slides up at t0; returns its layer to draw on, x and y (or None before t0)"""
    p=eb((g-t0)/.5)
    if g<t0: return None
    return glass(w,h,44,col+(255,),col+(255,)).copy(),82,round(y+5*math.sin(g*2.9)+90*(1-p))

def captions(im,g):
    # Baim's words are the titles. Gufron's lines get a karaoke pill: a timing guide in the silent
    # preview only, capt.py supplies the final track.
    for j,s in enumerate(LINES):
        start,end=s['t0'],s['t1']
        if not PROOF or s['role']=='lawan' or not start-.05<=g<end+.06: continue
        words=SCRIPT[j].split(); pos=min(len(words)-1,int(cl((g-start)/(end-start))*len(words)))
        for phrase in _wrap(SCRIPT[j],font(44),704):
            ws=phrase.split()
            if pos<len(ws): break
            pos-=len(ws)
        f=font(44); w=f.getlength(phrase); x=390-w/2
        layer=glass(round(w)+46,82,30,(6,11,33,246),(6,11,33,246)).copy(); d=ImageDraw.Draw(layer); x=23
        for i,word in enumerate(ws):
            d.text((x,41),word,font=f,fill=YEL if i==pos else WHITE,anchor='lm'); x+=f.getlength(word+' ')
        pa(im,layer,round(472-layer.width/2),1151)
        break

_card_presenter=presenter
def presenter(im,g,cues):
    # The captions go on last, like capt.py in the final video: no camera zoom, no hat over them.
    _card_presenter(im,g,cues); captions(im,g)

LABEL=['Di warung','Di warung','Kamus offline','Kamus offline','Ilustrasi','Kosakata Sambas','Ilustrasi','Kamus lokal',
       'Tanya jawab','Di warung','Tepuk tangan','Kosakata Sambas']
def lesson(g,i):
    t=BND[i]; u=g-t; c=hi(i)
    im=card_scene(g,i,'Ilustrasi' if i==3 and g>=24 else LABEL[i]); d=ImageDraw.Draw(im)
    if i==0:
        # Signal, word, quantity. The answer stays hidden; the slip swings in from the shop shelf.
        card_line(im,'Sinyal hilang!',CARD_X,471,108,g,-1); card_line(im,'Talok itu apa?',CARD_X,585,108,g,.95,col=c)
        shopping(im,g,'?',-3-15*math.cos(4.6*u)*math.exp(-1.25*u),kick=2.2*math.sin(math.pi*cl((g-3.3)/.7)))
    elif i==1:
        card_text(im,g,[(t-.3,[('Sepuluh talok.',c)],'Aku sudah tiga kali keliling warung!'),(9.25,['Yang jual',('ikut pusing!',c)],'')])
        shopping(im,g,'10',2*math.sin(5*u)*math.exp(-.45*u)+(7*math.sin(13*(g-9.3))*math.exp(-1.6*(g-9.3)) if g>9.3 else 0),y=860)
        # one stop on the walk round the shop per lap
        d.line((292,1092,652,1092),fill=(112,84,150),width=8)
        for k in range(3):
            on=g>=t+1.5+.98*k; s=eb((g-t-1.5-.98*k)/.4) if on else 1
            _blot(im,292+180*k,1092,36*max(.3,s),c if on else (112,84,150),1.0)
            d.text((292+180*k,1093),str(k+1),font=font(42),fill=INK if on else (178,158,206),anchor='mm')
    elif i==2:
        card_text(im,g,[(t-.3,['Coba buka',('SambasKu.',c)],''),(15.2,['Tanpa internet',('tetap bisa.',c)],'Asal data kamus sudah di HP.')])
        phone_in(im,g,beranda(g),t-.1)
        if g>=16.7: ctag(im,'Data tersimpan',540,1068+4*math.sin(g*3),g,16.7,fill=c,sz=44)
    elif i==3:
        card_text(im,g,[(t-.15,['Ketuk',('Cari Kata.',c)],''),(24.0,['Ketik',('talok.',c)],'')])
        tap=(52.5,199); n=min(5,max(0,int((g-24.35)*6)))
        phone_in(im,g,vnav(g,23.75,lambda:beranda(g,[(22.95,tap)]),lambda:search_page(n,eoe((g-25.45)/.4)),'push',.3),0)
        if g<23.7: mark(im,g,22.05,23.45,HOME_TILE,'box',col=c)
        magnify(im,g,22.25,23.5)
    elif i==4:
        card_text(im,g,[(t-.15,['Baca tulisan',('di atas.',c)],''),(29.1,[('Mode offline!',c)],''),(32.45,['Sekarang,',('apa arti talok?',c)],'')])
        P=plate(im,g,t-.1,392,PAPER)
        if P:
            L,x,y=P; e=ImageDraw.Draw(L); e.text((48,196),'talok',font=font(104),fill=INK,anchor='lm'); e.line((48,268,732,268),fill=(213,193,158),width=3)
            e.text((48,330),'Artinya',font=font(46,'Medium'),fill=RUST,anchor='lm')
            # the badge drops in, then calls again when Baim reads it aloud
            b=eb((g-t-.55)/.45); k=1+.10*math.sin(math.pi*cl((g-29.15)/.5)); B=glass(330,76,38,RUST+(255,),RUST+(255,)).copy()
            ImageDraw.Draw(B).text((165,39),'Mode offline',font=font(40),fill=WHITE,anchor='mm'); B=B.resize((round(330*k),round(76*k)),Image.BICUBIC)
            if g>t+.55: pa(L,B,48,round(42-60*(1-b)),cl(b*2))
            q=1+.16*math.sin(math.pi*cl((g-32.6)/.6)); Q=glass(150,92,24,YEL+(255,),YEL+(255,)).copy()
            ImageDraw.Draw(Q).text((75,48),'?',font=font(64),fill=INK,anchor='mm'); Q=Q.resize((round(150*q),round(92*q)),Image.BICUBIC); pa(L,Q,732-Q.width,330-Q.height//2)
            pa(im,L,x,y,cl((g-t+.1)*4)); LY.note('card','talok',(x,y,x+780,y+392),g)
    elif i==5:
        card_line(im,'Talok',CARD_X,548,206,g,t-.25,col=c); card_line(im,'artinya telur.',CARD_X,656,88,g,t-.05,wt='Medium')
        carton(im,g,t+.04,hop=39.0)
        card_line(im,'Untung belum beli sepuluh ayam!',CARD_X+35,1122,44,g,t+1.0,37.8,wt='Medium',step=.04)
    elif i==6:
        card_text(im,g,[(t-.3,['Aku mau komentar,',('“Ayamnya selamat!”',c)],''),(45.7,['Komentar',('perlu internet.',c)],'')])
        P=plate(im,g,t+.55,250,PAPER)
        if P:
            L,x,y=P; e=ImageDraw.Draw(L); glyph(e,'chat',92,120,46,RUST,bg=PAPER)
            for k,line in enumerate(['Komentar tidak tersedia','di mode offline']): e.text((166,92+66*k),line,font=font(46),fill=INK,anchor='lm')
            pa(im,L,x,y,cl((g-t-.55)*4)); LY.note('card','Komentar tidak tersedia di mode offline',(x,y,x+780,y+250),g)
        # the signal climbs back bar by bar while Gufron asks her to wait
        if g>45.9:
            for k in range(4):
                on=g>=46.7+.5*k; hh=34+26*k; v=eb((g-46.7-.5*k)/.35) if on else 1; hh=round(hh*(v if on else 1))
                if hh>14: pa(im,glass(56,hh,14,(c if on else (92,74,136))+(255,),(c if on else (92,74,136))+(255,)),350+k*72,1122-hh,cl((g-45.9)*4))
    elif i==7:
        # Internet back, then one new step at a time. No made-up update success.
        card_text(im,g,[(t-.3,['Sudah online?',('Perbarui kamus.',c)],'')])
        items=['Profil','Pengaturan','Kamus lokal','Perbarui kamus']; starts=[3.45,4.5,5.6,7.0]; active=sum(u>=a for a in starts)-1
        for k,txt in enumerate(items):
            v=eoe((u-.35-.32*k)/.5)
            if v<=0: continue
            on=k==active; s=1+.035*math.sin(math.pi*cl((u-starts[k])/.45)); fill=c if on else (38,60,112) if k>active else (30,48,94)
            L=glass(660,92,28,fill+(255,),fill+(255,)).copy(); e=ImageDraw.Draw(L); col=INK if on else CARD_CREAM
            e.text((40,48),str(k+1),font=font(40),fill=col,anchor='lm'); e.text((108,48),txt,font=font(46),fill=col,anchor='lm')
            L=L.resize((round(660*s),round(92*s)),Image.BICUBIC) if s>1.001 else L
            x=542+round(6*math.sin(g*2.2)) if on else 542; y=712+104*k+46
            pa(im,L,round(x-L.width/2+90*(1-v)),round(y-L.height/2),cl(v*2)); LY.note('step',txt,(x-330,y-46,x+330,y+46),g)
    elif i==8:
        card_text(im,g,[(t-.1,['BETUL',('APA BETUL?',c)],''),(t+1.5,[('BETULLL!',c)],'',196)])
        crowd(im,g,[t+1.55,t+2.18,t+2.86],y=962,t_in=t-.06)
    elif i==9:
        # A visible gap in the carton, a beat to guess, and the omelette payoff.
        card_text(im,g,[(t-.3,['Sekarang',('tinggal sembilan!',c)],'Ketua, telurnya sudah kubeli.'),(65.5,['Yang satu',('ke mana?',c)],''),(68.2,['Sudah jadi',('telur dadar!',c)],'')])
        if g<68.15: carton(im,g,t-.42,True,top=726)
        else:
            v=eb((g-68.15)/.54); a=breakfast().rotate(6*math.sin(g*3),Image.BICUBIC,expand=True)
            pa(im,a,round(472-a.width/2+360*(1-v)),round(906-a.height/2+4*math.sin(g*4)),cl(v*3))
    elif i==10:
        card_text(im,g,[(t-.2,['KEPROK',('ATUH!',c)],'',140)])
        crowd(im,g,[t+1.55,t+2.18,t+2.86],y=962,t_in=t-.06,claps=(t+1.26,t+3.1))
    else:
        # Return to the first grocery slip. Leave a blank for a local name.
        card_text(im,g,[(t-.3,['Sinyal hilang?',('Buka SambasKu.',c)],'Cari kata di kamus offline.'),(78.95,['Di kampungmu,',('telur disebut apa?',c)],'')])
        card_line(im,'Talok, atau ada sebutan lain?',CARD_X,674,47,g,79.5,83.2,wt='Medium',step=.04); card_line(im,'Tulis di komentar!',CARD_X,674,47,g,83.3,wt='Medium',step=.04)
        shopping(im,g,'10' if g<79 else '?',2*math.sin(g*2.2),y=912,kick=math.sin(math.pi*cl((g-79)/.6))+math.sin(math.pi*cl((g-83.3)/.6)))
    return im

SC4=[lambda g,i=i:lesson(g,i) for i in range(12)]
COVER=dict(title=['Sinyal hilang!',('Talok itu apa?',CARD_CORAL)],label='Di warung',bg='maroon',
           art=lambda im:shopping(im,0,'?',-3),pose='baim_think',cues=LCUES,react=LREACT,t=1.1)
kit(globals(),'scene_main')
