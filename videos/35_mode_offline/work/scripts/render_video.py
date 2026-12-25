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

# The final question keeps both characters on screen.
CTA_T=DUR+1
BG_GRID='lines'                  # canvas grid on the dark moods (Tuan, 16); 'dots' = the look of 03 to 15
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
TRANS={1:'match',2:'stack',3:'whip',4:'match',5:'iris',6:'zoom',7:'stack',
       8:'cut',9:'whip',10:'zoom',11:'match'}
MINT=(102,238,201)
PAPER=(255,246,221)
RUST=(179,59,43)
DARK=(13,20,43)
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

def shopping(im,g,amount,turn):
    angle=turn+1.45*math.sin(g*2.9)
    a=slip(amount).rotate(angle,Image.BICUBIC,expand=True)
    y=755+5*math.sin(g*3)
    pa(im,a,472-a.width//2,int(y-a.height/2))
    LY.note('grocery','talok '+amount,(96,y-185,847,y+185),g)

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

def carton(im,g,t,missing=False):
    # The last slot stays empty on the return trip, until Baim shows the omelette.
    d=ImageDraw.Draw(im)
    h=round(590+6*math.sin(g*2.7))
    d.rounded_rectangle((99,h,845,h+346),42,fill=(129,182,174))
    d.rounded_rectangle((99,h-4,845,h+324),42,fill=(205,235,211))
    for i in range(10):
        x,y=192+(i%5)*140,h+80+158*(i//5)
        d.ellipse((x-61,y-68,x+61,y+72),fill=(88,135,131))
        if missing and i==9:
            d.text((x,y),'?',font=font(73),fill=WHITE,anchor='mm')
            continue
        p=eb((g-t-.128*i)/.52)
        if p>0:
            img=shell(i).rotate(4*math.sin(g*2+i),Image.BILINEAR)
            pa(im,img,x-60,round(y-74-75*(1-p)),cl(p*1.6))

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
# These are illustrated extracts of the Indonesian controls, not phone captures.
# The same entry is shared by search, local word detail and the cover.
def dictionary_page(stage,g=0):
    scr=Image.new('RGB',(SW,SH),(17,22,34))
    d=ImageDraw.Draw(scr)
    d.rounded_rectangle((27,70,449,124),20,fill=(42,52,72))
    d.text((238,98),'Ilustrasi' if stage else 'SambasKu',font=font(31),anchor='mm',fill=WHITE)
    d.text((37,169),'Kamus',font=font(39),anchor='lm',fill=WHITE)
    d.rounded_rectangle((29,225,447,314),24,fill=YEL)
    d.text((238,268),'Cari Kata',font=font(38),anchor='mm',fill=INK)
    if stage:
        d.rounded_rectangle((30,347,446,442),18,outline=MINT,width=3)
        d.text((53,392),'talok',font=font(42),fill=WHITE,anchor='lm')
    return scr

def dialogue(im,g):
    # Speech from Baim remains visible in a bubble. Preview captions for Gufron
    # are visual timing guides only; capt.py supplies the final karaoke track.
    for j,s in enumerate(LINES):
        start,end=s['t0'],s['t1']
        if not start-.05<=g<end+.06: continue
        line=SCRIPT[j]
        if s['role']=='lawan':
            if j==25:
                if g<end-1.66: line=line.split('?')[0]+'?'
                else: line='Tulis di komentar!'; start=end-1.66
            say(im,line,g,start-.08,end-.10,x=97,w=750,yb=1112,sz=36,tail=188)
        elif PROOF:
            words=line.split()
            # Keep short phrases together, fitting each beneath the active diagram.
            phrases=_wrap(line,font(44),704)
            elapsed=cl((g-start)/(end-start))
            pos=min(len(words)-1,int(elapsed*len(words)))
            for phrase in phrases:
                ws=phrase.split()
                if pos<len(ws): break
                pos-=len(ws)
            layer=Image.new('RGBA',(780,84))
            d=ImageDraw.Draw(layer)
            f=font(44)
            w=f.getlength(phrase)
            x=(780-w)/2
            d.rounded_rectangle((x-23,1,x+w+23,82),30,fill=(6,11,33,246))
            for i,word in enumerate(ws):
                d.text((x,40),word,font=f,fill=YEL if i==pos else WHITE,anchor='lm')
                x+=f.getlength(word+' ')
            pa(im,layer,82,1151)
        break

def lesson(g,i):
    t=BND[i]
    u=g-t
    mode,chapter,title=[
        ('maroon','Di warung','Sinyal hilang!'),
        ('plum','Di warung','Keliling warung'),
        ('teal','Ilustrasi','Kamus di HP'),
        ('navy','Ilustrasi','Ketik kata Sambas'),
        ('maroon','Ilustrasi','Baca hasilnya'),
        ('teal','Kosakata Sambas','Talok artinya...'),
        ('plum','Ilustrasi','Mau komentar?'),
        ('navy','Ilustrasi','Kamus lokal'),
        ('teal','Tanya jawab','Masih ingat?'),
        ('plum','Di warung','Titipan Emak'),
        ('sun','Tepuk tangan','Belanja beres!'),
        ('sun','Kosakata Sambas','Di kampungmu?')][i]
    im=bg4(g,mode)
    d=ImageDraw.Draw(im)
    header(im,35,chapter,g,t-.38)
    lockw(im,g,t-.32)
    if i in (1,5,9,11):
        # Left-hand chapter leads and an inline answer shift the focus to the artwork.
        htxt(im,title,112,374,63,g,t-.26,YEL,anc='l')
    elif i in (8,10):
        htxt(im,title,540,371,60,g,t-.2,MINT if i==8 else YEL)
    else:
        htxt(im,title,540,365,77 if i==0 else 64,g,t-.3)
    if i==0:
        # Signal, word, quantity. The answer stays hidden.
        ychip(im,'Talok itu apa?',540,472,g,.46,50)
        shopping(im,g,'?',-3*math.cos(5*u)*math.exp(-.75*u))
        if g>=3.25: ctag(im,'Beli berapa?',472,1036,g,3.25,sz=42)
    elif i==1:
        shopping(im,g,'10',2*math.sin(5*u)*math.exp(-.45*u))
        lap=min(3,max(1,1+int((u-1.4)/.98)))
        ychip(im,str(lap)+' kali',219,465,g,t+.03,49)
        for j in range(3):
            cx=455+j*151
            d.rounded_rectangle((cx-56,480,cx+56,523),21,fill=YEL if j<lap else (95,82,136))
        if u>4: ctag(im,'Masih bingung...',472,1032,g,t+4.04,fill=PAPER,sz=37)
    elif i==2:
        # The phone extends into the content area, then the stored copy slides in.
        ychip(im,'Data sudah tersimpan',540,463,g,t+2.0,45)
        # Move toward Cari Kata as Baim learns that the local copy is available.
        lean=eio((u-4.2)/3.9)
        x=round(521+18*math.sin(u*1.45)-17*lean)
        top=578+13*math.sin(u*2.15)+32*(1-eoe(u/.75))-10*lean
        phone_crop(im,dictionary_page(0),x,top,1.22+.07*lean,
                   .085*math.sin(u*1.9),0,.018*math.cos(u*1.3),1.0,fade=(1020,1125))
        if u>4.65:
            ctag(im,'Tanpa internet',530,1052,g,t+4.65,fill=MINT,sz=42)
    elif i in (3,4):
        # Shared search field bridges search to detail. Delay the answer until the iris.
        focus=i==4
        cx=535 if not focus else round(535-63*eio3(u/.63))
        h=round(590+5*math.sin(g*2.9))
        if not focus:
            ychip(im,'talok',540,468,g,t+.18,51)
        slate=(41,69,108) if not focus else (77,46,79)
        d.rounded_rectangle((cx-327,h,cx+327,h+(342 if focus else 438)),34,fill=slate,outline=(140,178,195),width=4)
        d.text((cx-284,h+58),'Cari Kata' if not focus else 'Makna',font=font(36),anchor='lm',fill=SOFT)
        d.rounded_rectangle((cx-285,h+105,cx+285,h+228),22,fill=(39,52,78),outline=MINT,width=4)
        n=5 if focus else min(5,max(0,int((u-1.98)*5.5)))
        v='talok'[:n]
        d.text((cx-250,h+166),v,font=font(64),fill=WHITE,anchor='lm')
        if not focus and n<5:
            x=cx-240+round(tw(v,64))
            d.line((x,h+129,x,h+201),fill=MINT,width=5)
        if not focus and u>=3.45:
            d.rounded_rectangle((cx-285,h+265,cx+285,h+393),24,fill=PAPER)
            htxt(im,'talok',cx-250,h+291,52,g,t+3.45,INK,anc='l',dur=.32)
        if focus:
            d.text((cx,h+284),'?',font=font(60),fill=YEL,anchor='mm')
            ychip(im,'Mode offline',540,467,g,t+.66,51,fill=(180,48,53),tc=WHITE)
            if u>3.75:
                ctag(im,'Terjemahan',472,1032,g,t+4.75,sz=42)
    elif i==5:
        ychip(im,'telur',218,463,g,t-.04,55)
        carton(im,g,t+.04)
        if u>=3.7:
            ctag(im,'Telur atau ayam?',472,1030,g,t+3.7,sz=43,fill=PAPER)
    elif i==6:
        ychip(im,'Perlu internet',540,462,g,t+2.67,53)
        # Let the message take the space left by the outgoing speech bubble.
        focus=eio((u-2.7)/1.75)
        y=round(583+9*math.sin(u*2.4)+92*focus)
        d.rounded_rectangle((102,y,842,y+345),38,fill=(74,58,115),outline=(155,146,201),width=3)
        d.text((472,y+68),'talok',font=font(52),fill=WHITE,anchor='mm')
        d.line((151,y+133,793,y+133),fill=(75,84,100),width=3)
        for k,txt in enumerate(['Komentar tidak tersedia','di mode offline']):
            htxt(im,txt,472,y+161+65*k,43,g,t+1.8+.2*k,SOFT,dur=.45)
        if u>4.2:
            d.rounded_rectangle((472-202*eoe((u-4.2)/.95),y+304,472+202*eoe((u-4.2)/.95),y+312),4,fill=MINT)
    elif i==7:
        # Internet back, then one new step at a time. No made-up update success.
        ychip(im,'Saat sudah online',540,466,g,t+.28,46)
        items=['Profil','Pengaturan','Kamus lokal','Perbarui kamus']
        starts=[.43,3.02,5.12,7.02]
        active=sum(u>=a for a in starts)-1
        for k,txt in enumerate(items):
            v=eoe((u-starts[k])/.5)
            if v<=0: continue
            # The active step glides into place; earlier destinations settle behind it.
            y=round(595+k*127+24*(1-v))
            fill=YEL if active==k else (33,53,98)
            x=531
            if k==active:
                stop=starts[k+1] if k<3 else 9.2
                phase=cl((u-starts[k])/(stop-starts[k]))
                x+=round(18*math.sin(2*math.pi*phase))
                y+=round(13*math.sin(2*math.pi*phase))
            d.rounded_rectangle((x-315,y,x+315,y+107),27,fill=fill,outline=(82,108,155) if active!=k else YEL,width=3)
            d.text((x,y+55),txt,font=font(46),fill=INK if active==k else WHITE,anchor='mm')
            LY.note('step',txt,(x-315,y,x+315,y+107),g)
    elif i in (8,10):
        response=i==8
        ychip(im,'BETUL APA BETUL?' if response else 'KEPROK ATUH!',540,465,g,t,52)
        if u>1.56 and response: htxt(im,'BETULLL!',472,572,77,g,t+1.56,YEL)
        crowd(im,g,[t+1.55,t+2.18,t+2.86],y=962,t_in=t-.06,
              claps=None if response else (t+1.26,t+3.1))
    elif i==9:
        # A visible gap in the carton, a beat to guess, and the omelette payoff.
        if u<6.16:
            carton(im,g,t-.42,True)
            ychip(im,'Tinggal sembilan',370,466,g,t+1.62,49)
            if u>3.57: ctag(im,'10 dikurangi 1',472,1031,g,t+3.57,sz=39)
        else:
            ychip(im,'Sudah jadi dadar!',370,466,g,t+6.47,49)
            v=eb((u-6.16)/.54)
            a=breakfast().rotate(6*math.sin(g*3),Image.BICUBIC,expand=True)
            pa(im,a,round(472-a.width/2+360*(1-v)),round(753-a.height/2+4*math.sin(g*4)),cl(v*3))
    else:
        # Return to the first grocery slip. Leave a blank for a local name.
        shopping(im,g,'10' if u<3.9 else '?',2*math.sin(g*2.2))
        ychip(im,'talok' if u<3.9 else 'Telur disebut apa?',365,465,g,t+.24 if u<3.9 else t+3.84,49)
        if .76<u<3.63: ctag(im,'Kamus offline SambasKu',472,1034,g,t+.76,sz=37)
    dialogue(im,g)
    return im

SC4=[lambda g,i=i:lesson(g,i) for i in range(12)]
COVER=dict(title=['Talok itu apa?'],chip='Sinyal hilang!',bg='navy',
           screen=lambda:dictionary_page(1),pose='gufron_think',t=1.1)
kit(globals(),'scene_main')
