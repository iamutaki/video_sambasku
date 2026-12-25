"""Episode 36_follow_warga: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / card_look.py / card_draw.py / scene_main.py: read their docstrings, do not copy them here).
Run from videos/36_follow_warga/:
  python work/scripts/render_video.py frames 3.5 12.0 --guides --marks     stills + safe-zone audit + indicator check
  python work/scripts/render_video.py hook                                 the first 3 s: who, which face, words, motion
  python work/scripts/render_video.py all                                  full render (parallel)
Every time below hangs on a dialogue line: lt(line, fraction, seconds) or lw(line, 'word', seconds), so a real take only
needs speakers.json (25 lines), asr.json and targets.json. SAMBASKU_PREVIEW=1 adds Gufron's text for the voiceless preview."""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')
kit(globals(), 'card_look')
kit(globals(), 'card_draw')

CTA_T=DUR+1                      # the closing question keeps the characters on screen
TONES=['maroon','plum','navy','teal','maroon','navy','plum','teal','maroon','plum','navy','teal','plum','maroon','sun','sun']
SMOOTH_MOTION=True; ACTING=True; CROWD='stadium'; REACTION_MARKS=False
if len(BND)!=17: raise SystemExit('targets.json needs the 15 cuts of the 16 scenes')
SUN={14,15}
PIP={5,10,11}
# Napi and Santri share the left seat: they only swap while it is empty (0.5 s or more)
DUO=[(0,BND[2]-.42),(BND[3],BND[4]-.42),(lt(8,0,-.35),BND[5]-.42),(BND[6],lt(13,1,-.1)),(lt(16,0,-.35),BND[10]-.42),
     (BND[12],BND[14]-.3),(lt(24,0,-.35),DUR+1)]
CUES=mk_cues([(t,'gufron_'+p,0) for t,p in [
    (0,'think'),(lt(1),'point'),(lt(2),'arms'),(lt(3),'open'),(lt(4),'point'),(lt(5),'open'),(lt(6),'think'),(lt(7),'arms'),(lw(7,'Gelar'),'point'),
    (lt(8),'think'),(lt(9),'point'),(lt(10),'open'),(lt(11),'arms'),(lt(12),'arms'),(lt(13),'open'),(lt(14),'point'),(lt(15),'arms'),
    (lt(16),'think'),(lt(17),'open'),(lw(17,'ketuk'),'point'),(lt(18),'open'),(lt(19),'think'),(lt(20),'open'),(lw(20,'bukan'),'point'),
    (lt(21),'think'),(lt(22),'arms'),(lt(23),'open'),(lt(24),'arms')]])
LCUES=mk_cues([(t,p,1) for t,p in [
    (0,'napi_arms'),(lt(1),'napi_think'),(lt(2),'napi_point'),(lt(3),'napi_open'),(lt(6),'napi_think'),(lt(8,0,-.6),'santri_open'),
    (lt(9,.9),'napi_open'),(lt(12),'napi_arms'),(lt(15),'santri_think'),(lt(17,.9),'napi_think'),(lt(21),'napi_point'),(lt(24,0,-.6),'napi_open'),(lw(24,'Jawab'),'napi_point')]])
LREACT=[(-.7,'shock'),(lt(0,.5),'worried',1.6),(lt(1,.3),'sheepish',2.0),(lt(2),'proud',2.2),(lt(2,1),'sheepish',1.2),(lt(6),'confused'),(lt(6,1),'cheeky',1.2),
        (lt(11),'shock'),(lt(12),'jump'),(lt(16,0,.1),'confused'),(lt(19),'worried',2.2),(lt(20,.4),'relieved',2.4),(lt(21,.1),'proud',2.2),(lt(24,0,.5),'cheeky',2.4)]
REACT=[(lt(0,.45),'confused'),(lt(1,.4),'cheeky',1.8),(lt(2,1),'laugh'),(lt(5,.4),'proud',1.6),(lt(6,1),'laugh'),(lt(11,.5),'laugh'),(lt(12),'jump'),
       (lt(13,.5),'proud',1.6),(lt(15),'jump'),(lt(20,.1),'proud',1.6),(lt(21,.7),'proud',1.4),(lt(22),'jump'),(lt(24,.4),'cheeky',2)]
MUSIC_DIP=[(lt(2,.6),lt(2,1,.1)),(lt(6,.3),lt(6,1,.1)),(lt(20,.6),lt(20,1))]
READ=[(lt(5,.4),lt(5,1)),(lt(10,.2),lt(10,1)),(lt(17,.55),lt(17,1)),(lt(24,.2),lt(24,.7))]
PUNCH=[(0.05,.05),(lt(12,0,.05),.05),(lt(22,0,.05),.05)]
CAP_KEEP=[lt(i,.5) for i in range(25) if line(i)['role']=='lawan']      # no speech bubbles in the card look: every line keeps its caption
SFX_MAX_PM=36
SFX=[[0.08,'boing',-6],[lw(0,'satu'),'impact',-8],[lt(1,0,.1),'paper',-6],[lw(2,'nol'),'boing',-5],[lt(2,1,.12),'crowd_laugh',-5],[lw(3,'luput'),'scratch',-8],
     [lw(5,'Ahli'),'chime',-6],[lt(6,0,.1),'pop',-6],[lt(6,1,.05),'scratch',-6],[lt(6,1,.14),'crowd_laugh',-5],[lt(11,.4),'crickets',-9],
     [lt(12,0,.42),'impact',-7],[lt(12,1,.1),'crowd_wow',-5],[lw(13,'segudang'),'thump',-5],[lt(15,1,.1),'crowd_betul',-5],[lt(16,.3),'blip',-7],
     [lw(18,'tulisannya',.1),'whoosh',-9],[lt(19,.2),'crickets',-10],[lw(20,'karyanya'),'chime',-6],[lw(20,'utang',.15),'paper',-3],[lw(21,'satu'),'chime',-5],
     [lt(22,1),'claps',-6],[lt(22,1,.12),'crowd_cheer',-6],[lw(24,'artis'),'pop',-5],[lw(24,'tetangga'),'pop',-5],[DUR-.45,'whoosh',-8]]
TRANS={1:'whip',2:'stack',3:'match',4:'zoom',5:'iris',6:'stack',7:'zoom',8:'match',9:'whip',10:'iris',11:'match',12:'stack',13:'whip',14:'zoom',15:'stack'}
GOLD=(240,170,40); WOOD=(176,112,70)
SCRIPT=[line(i)['text'] for i in range(25)]
if [l.strip() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','script.txt'),encoding='utf-8') if l.strip()]!=SCRIPT:
    raise SystemExit('speakers.json and script.txt differ: align the 25 dialogue lines first')

# ------------------------------------------------------------------ drawings of this episode
@lru_cache(None)
def shield(n,w=220):
    """the level badge of the app, filled"""
    k=3; q=w*k; h=round(q*1.14); L=Image.new('RGBA',(q,h)); d=ImageDraw.Draw(L)
    low=[(.5+.48*math.cos(a),.52+.46*math.sin(a)**.8) for a in [math.pi*j/40 for j in range(41)]]; pts=[(.5,.02),(.74,.12),(.98,.16)]+low+[(.02,.16),(.26,.12)]
    d.polygon([(x*q,y*h) for x,y in pts],fill=RUST); d.line([(q*(.5+(x-.5)*.84),h*(.5+(y-.5)*.84)) for x,y in pts+pts[:1]],fill=PAPER,width=round(q*.028),joint='curve')
    d.text((q/2,h*.49),str(n),font=font(round(q*.46)),fill=PAPER,anchor='mm'); return L.resize((w,round(w*1.14)),Image.LANCZOS)
@lru_cache(None)
def _resident():
    L=flat(780,390,PAPER,44); d=ImageDraw.Draw(L); d.text((172,338),'Level',font=font(52),fill=INK,anchor='mm')
    d.rounded_rectangle((360,58,640,100),21,fill=(206,196,176)); d.rounded_rectangle((360,114,540,144),15,fill=(224,214,194)); d.text((486,284),'pengikut',font=font(56),fill=INK,anchor='lm'); return L
def resident(sl=1.0,sn=1.0):
    """the recurring object: level 11, 1 follower, and a name nobody can read"""
    L=_resident().copy(); S_=shield(11); S_=S_.resize((round(S_.width*sl),round(S_.height*sl)),Image.BICUBIC) if abs(sl-1)>.01 else S_; L.alpha_composite(S_,(round(172-S_.width/2),round(166-S_.height/2)))
    N=tl('1',round(196*sn),RUST,'Bold'); L.alpha_composite(N,(round(416-N.width/2),round(262-N.height/2))); return L
@lru_cache(None)
def star(r):
    k=3; L=Image.new('RGBA',(2*r*k,2*r*k)); d=ImageDraw.Draw(L); c=r*k; d.ellipse((0,0,2*c-1,2*c-1),fill=GOLD)
    d.polygon([(c+c*(.66 if j%2==0 else .28)*math.sin(math.pi*j/5),c-c*(.66 if j%2==0 else .28)*math.cos(math.pi*j/5)) for j in range(10)],fill=PAPER); return L.resize((2*r,2*r),Image.LANCZOS)
@lru_cache(None)
def chair():
    k=3; L=Image.new('RGBA',(150*k,190*k)); d=ImageDraw.Draw(L); R=lambda a,b,c,e,f,r=4: d.rounded_rectangle((a*k,b*k,c*k,e*k),r*k,fill=f)
    for x in (22,114): R(x,4,x+14,186,WOOD)
    for y in (14,44,74): R(22,y,128,y+16,(214,146,92))
    R(10,104,140,124,(214,146,92),8); R(14,124,28,188,WOOD); R(122,124,136,188,WOOD); return L.resize((150,190),Image.LANCZOS)
def house(d,x,y,u,col,door):
    d.polygon([(x-u*1.15,y-u*.1),(x,y-u),(x+u*1.15,y-u*.1)],fill=col); d.rectangle((x-u*.82,y-u*.15,x+u*.82,y+u*.8),fill=col); d.rounded_rectangle((x-u*.22,y+u*.18,x+u*.22,y+u*.8),6,fill=door)
WORKS=(('Kata','book'),('Arti','pencil'),('Contoh','chat'),('Foto','camera'))
@lru_cache(None)
def work(k,ask=False):
    """one piece of work; ask = its back, with a question mark"""
    L=flat(186,186,CARD_SUN if ask else PAPER,30); d=ImageDraw.Draw(L); name,kind=WORKS[k%4]
    if ask: d.text((93,96),'?',font=font(130),fill=INK,anchor='mm'); return L
    icon10(d,kind,93,72,44,RUST+(255,),bg=PAPER+(255,)); d.text((93,150),name,font=font(42),fill=INK,anchor='mm'); return L
@lru_cache(None)
def gudang():
    """a warehouse full of work"""
    k=2; L=Image.new('RGBA',(560*k,400*k)); d=ImageDraw.Draw(L); R=lambda a,b,c,e,f,r=0: d.rounded_rectangle((a*k,b*k,c*k,e*k),r*k,fill=f)
    R(40,130,520,398,(222,160,104),6); d.polygon([(p*k,q*k) for p,q in ((0,140),(280,4),(560,140))],fill=RUST); d.polygon([(p*k,q*k) for p,q in ((60,130),(280,24),(500,130))],fill=(204,82,62))
    R(150,82,410,156,INK,14); d.text((280*k,120*k),'KARYA',font=font(56*k),fill=CARD_SUN,anchor='mm'); R(140,184,420,398,(70,34,30),8)
    for x in (60,440): R(x,196,x+60,256,(255,236,190),6)
    return L.resize((560,400),Image.LANCZOS)
def pill(im,txt,x,y,s=1.0,sz=46,col=PAPER,fg=INK):
    f=font(sz); L=flat(round(f.getlength(txt))+52,sz+38,col,(sz+38)//2); ImageDraw.Draw(L).text((L.width/2,L.height/2),txt,font=f,fill=fg,anchor='mm'); put(im,L,x,y,1,s)
def split(im,g,t,n,zero,up=None):
    """200 stars on the left, one chair on the right; zero = when its number shows, up = when somebody sits down"""
    for k,x in enumerate((276,668)):
        p=eb((g-t+.12-.12*k)/.45); y=912+6*math.sin(g*2.6+k*2)+70*(1-p); L=flat(376,400,PAPER,42); d=ImageDraw.Draw(L)
        if k==0:
            u=1 if n is None else cl((g-t)/(n-t)); d.text((188,72),str(max(1,round(200*u))),font=font(112),fill=RUST if u<1 else INK,anchor='mm')
            for j in range(12):
                q=eb((u*13-j)/2.2) if u<1 or n else 1
                if u*13>j: put(L,star(33),68+(j%4)*80,160+(j//4)*62+3*math.sin(g*5+j*1.7),1,q)
        else:
            num='1' if up and g>=up else '0'; s=1+.35*math.sin(math.pi*cl((g-(up if num=='1' else zero or -9))/.35)); z=cl((g-zero)*8) if zero else 1
            if z>0: put(L,tl(num,112,LEAF if num=='1' else RUST,'Bold'),188,76,z,s)
            put(L,chair(),188,226,1,1,2.5*math.sin(g*6)*math.exp(-1.2*max(0,g-zero-.2)) if zero and g>zero else 0)
            if up and g>up-.3: v=cl((g-up+.3)/.3); put(L,nobody(60,LEAF),188,192-150*(1-v*v)-14*math.sin(math.pi*cl((g-up)/.3)),cl(v*2))
        d.text((188,356),('Artis','Tetangga')[k],font=font(50),fill=INK,anchor='mm'); put(im,L,x,y,cl(p*2),.7+.3*p)
        if k and up: badge(im,'check',x+150,y-172,g,up+.1,LEAF,42)
    LY.note('card','Artis / Tetangga',(88,712,856,1112),g)

# ------------------------------------------------------------------ scenes
LABEL=['Kok bisa?','Daftar follow','Yang luput','Ilustrasi','Soal gelar','Ilustrasi','Grup keluarga','Gudang karya','Lihat dulu','Cara follow',
       'Ilustrasi','Ilustrasi','Follow balik','Tambah satu','Tepuk tangan','Giliran kamu']
BEATS=(-.06,.42,.90,1.38,1.9,2.4)
def pulse(g,t,a=.35,d=.35): return 1+a*math.sin(math.pi*cl((g-t)/d))
def s0(im,g,t,c):
    """level 11 with one follower; then: and whom does Napi follow?"""
    q=lt(1,0,-.05); card_text(im,g,[(-1,['Level 11,',('pengikut 1?',c)],''),(q,['Kamu sendiri',('follow siapa?',c)],'')])
    shake=sum(.13*math.sin(24*(g-a))*math.exp(-3.4*(g-a)) for a in BEATS if g>=a); hopy=sum(32*math.sin(math.pi*cl((g-a)/.3)) for a in BEATS); u=eio3((g-q)/.4)
    L=resident(pulse(g,.42,.16),pulse(g,lw(0,'satu'),.4,.45)); put(im,L,472+260*shake*(1-u),916-hopy*(1-u)+(794-916)*u,1,1-.44*u,57*shake*(1-u)); LY.note('card','Level 11, 1 pengikut',(82,694,862,1112),g)
    for x,yq,a,z in ((116,726,-.3,150),(850,722,.42,170),(100,1086,.9,130),(560,716,1.38,140)):
        if g<q: bang(im,'?',x,yq,g,a,c if z>145 else CARD_SUN,z)
    if u>0:
        N=flat(780,196,PAPER,42); d=ImageDraw.Draw(N); N.alpha_composite(face('napi','smile',76),(24,22)); d.text((198,98),'Mengikuti',font=font(60),fill=INK,anchor='lm')
        d.text((650,100),str(int(200*abs(math.sin(g*23.7)))),font=font(104),fill=RUST,anchor='mm'); put(im,N,472,1020+130*(1-u),cl(u*2),1,1.4*math.sin(g*14)); LY.note('card','Napi mengikuti ...',(82,922,862,1118),g)
def s1(im,g,t,c):
    """two hundred celebrities, no neighbour"""
    card_text(im,g,[(t-.2,['200 artis,',('0 tetangga!',c)],'')]); split(im,g,t,lw(2,'Ketua',-.1),lw(2,'nol'))
    if g>lt(2,1): x=cl((g-lt(2,1))/1.2); put(im,_CB.setdefault('weed',_weed()),560+240*x,1052-abs(math.sin(x*9))*26,cl(x*8)*cl((1-x)*8),1,-700*x)
def _weed():
    L=Image.new('RGBA',(140,140)); d=ImageDraw.Draw(L)
    for j in range(9): a=j*40; d.arc((14+j*4,14,126,126-j*5),a,a+250,fill=WOOD,width=5)
    return L.resize((70,70),Image.LANCZOS)
@lru_cache(None)
def fan():
    L=flat(236,280,PAPER,34); d=ImageDraw.Draw(L); L.alpha_composite(star(74),(44,26)); d.rounded_rectangle((44,196,192,216),10,fill=(206,196,176)); d.rounded_rectangle((70,230,166,246),8,fill=(224,214,194)); return L
def s2(im,g,t,c):
    """the neighbour behind the row of celebrities; then his card grows into his profile"""
    op=lt(4,0,-.05); lost=lw(3,'luput'); go=eio3((g-op)/.45)
    card_text(im,g,[(t-.2,['Warga rajin',('sering luput.',c)],''),(op,['Buka profilnya',('di SambasKu.',c)],'')])
    if g<op+.5:
        h=abs(math.sin((g-t)*2.6)); y=960-205*h if g<lost else 960-205*h*(1-eoe((g-lost)/.3)); y+=(905-y)*go
        N=_CB.get('peek')
        if N is None: N=flat(520,240,(214,240,226),40); N.alpha_composite(nobody(74,LEAF),(26,26)); d=ImageDraw.Draw(N); d.text((196,72),'1 pengikut',font=font(54),fill=INK,anchor='lm'); d.rounded_rectangle((196,118,430,144),13,fill=(170,206,186)); _CB['peek']=N
        put(im,N,472,y,cl((op+.4-g)*5),1+.35*go)
        for k in range(6):
            x=(k*296-(g-t)*180)%1776-220; side=-1 if x<472 else 1
            if x<1150: put(im,fan(),x+side*1100*go,975+7*math.sin(g*3+k),1,1.13,2.5*math.sin(g*2.3+k*1.7))
        LY.note('card','deretan artis',(64,710,880,1125),g)
        if t+.5<g<op: bang(im,'!',800,748,g,t+1.0,c,110) if g<lost else bang(im,'?',800,748,g,lost,CARD_SUN,120)
    if g>=op+.12: phone(im,g,sshot('warga',vk(g,[(t,(540,317,1.0)),(BND[3],(540,380,1.0))]),(),(),g),op+.12,472,fade=(1010,1132))
@lru_cache(None)
def will():
    L=flat(250,300,WHITE,16); d=ImageDraw.Draw(L); d.text((125,52),'WARISAN',font=font(44),fill=RUST,anchor='mm')
    for k,w in enumerate((190,170,196,140)): d.rounded_rectangle((28,98+k*32,28+w,110+k*32),6,fill=(196,190,184))
    d.ellipse((160,222,222,284),fill=RUST); d.ellipse((174,236,208,270),outline=PAPER,width=5); return L
@lru_cache(None)
def cloud():
    k=2; L=Image.new('RGBA',(800*k,400*k)); d=ImageDraw.Draw(L)
    for x,y,r in ((130,210,120),(290,140,130),(470,130,126),(640,170,126),(690,260,104),(540,280,116),(340,290,108),(190,280,104)): d.ellipse(((x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k),fill=PAPER)
    return L.resize((800,400),Image.LANCZOS)
def s3(im,g,t,c):
    """the title on his profile; Napi pictures an inheritance"""
    a=lw(5,'gelarnya'); th=lt(6,0,-.05); no=lt(6,1,.08)
    card_text(im,g,[(t-.2,['Level 11,',('gelarnya Ahli.',c)],''),(th,['Dia ahli',('waris siapa?',c)],'')])
    if g<th+.4:
        v=vk(g,[(t,(540,380,1.0)),(a,(540,390,1.0)),(a+.6,(330,600,1.75)),(th,(330,606,1.8))]); phone(im,g,sshot('warga',v,(),(),g),-9,472,fade=(1010,1132),out=th)
        if g<th-.06: mark(im,g,lw(5,'Ahli',-.1),th-.12,(66,716,520,846),'box',col=c)
    if g>=th:
        p=eb((g-th-.1)/.5); y=906+7*math.sin(g*2.4)
        for k,(x,yy,r) in enumerate(((214,1128,13),(236,1094,20))): _blot(im,x,yy,r*cl(p),PAPER,1.0)
        put(im,cloud(),472,y,cl(p*3),.6+.4*p); LY.note('card','bayangan warisan',(84,706,860,1118),g)
        for k,(L,x) in enumerate(((will(),250),(None,490),(PR.get('banknote',190),712))):
            q=eb((g-th-.3-.22*k)/.4); yy=y-4+8*math.sin(g*4+k*2)
            if g<th+.3+.22*k: continue
            if L is None: house(ImageDraw.Draw(im),x,yy+8,104*q,(18,98,110),PAPER); continue
            for j in range(3 if k==2 else 1): put(im,L,x-10*j,yy+(j-1)*58*(k==2),1,q*(.92 if k==0 else 1),5*math.sin(g*3+j+k))
        cross(im,472,y,g,no,150)
STAGE=((1,'Pemula'),(4,'Penyumbang'),(7,'Andalan'),(10,'Ahli'),(11,'Ahli'))
def s4(im,g,t,c):
    """approved work fills the bar and raises the title; Santri wants to know what work"""
    q=lt(8,0,-.05); a=lw(7,'Gelar',.1); step=(lt(7,1,-.35)-a)/4; card_text(im,g,[(t-.2,['Gelar naik dari',('karya disetujui.',c)],''),(q,['Karyanya',('apa aja?',c)],'')])
    done=[a+step*(k+1)-.1 for k in range(4)]; n=sum(g>=x for x in done); x0=lambda k:166+k*204; last=done[n-1] if n else -9
    L=flat(780,186,PAPER,42); d=ImageDraw.Draw(L); L.alpha_composite(shield(STAGE[n][0],118),(28,24)); d.text((180,60),STAGE[n][1],font=font(66),fill=INK,anchor='lm')
    f=(n-1+eoe((g-last)/.35))/4 if n else 0; d.rounded_rectangle((180,116,740,152),18,fill=(224,214,194)); d.rounded_rectangle((180,116,180+max(36,560*f),152),18,fill=LEAF)
    put(im,L,472,1028+5*math.sin(g*2.6),1,1+.05*math.sin(math.pi*cl((g-last)/.3))); LY.note('card','bilah gelar',(82,930,862,1124),g)
    for k in range(4):
        p=eb((g-t+.05-.1*k)/.4); go=done[k]-.38; u=cl((g-go)/.38); hopy=18*abs(math.sin(g*4+k*.9))
        if u<1: put(im,work(k),x0(k)+(472-x0(k))*u*u*.7,804-hopy*(1-u)+(1030-804)*u*u,cl(p*2)*(1-cl((u-.75)*4)),(.6+.4*p)*(1-.6*u*u),-20*u); badge(im,'check',x0(k)+74+(472-x0(k))*u*u*.7,726-hopy*(1-u)+300*u*u,g,go-.32,LEAF,34) if u<.6 else None
        if k==0 and done[3]<=g<q: bang(im,'Naik!',472,804,g,done[3],c,150)
        if g>=q+.1*k: s=eb((g-q-.1*k)/.4); cue(q+.1*k,'pop',-8); put(im,work(k,True),x0(k),804-26*abs(math.sin(g*4.4+k*.8)),1,s,5*math.sin(g*5+k))
    for k in range(4): cue(done[k],'tick',-5)
ROW1=(160,1664,985,1790); ROW2=(160,1986,770,2066)
def s5(im,g,t,c):
    """what he did lately: checking words, adding work"""
    a,b=lw(10,'memeriksa'),lw(10,'menambahkan')
    card_text(im,g,[(t-.2,['Gulir ke',('Aktivitas terbaru.',c)],''),(lt(10,0,-.05),['Memeriksa',('usulan kata,',c)],''),(b-.05,['menambahkan',('karya.',c)],'')])
    v=vk(g,[(t,(540,500,1.0)),(t+.25,(540,520,1.0)),(t+1.05,(540,1330,1.0)),(lt(10,0,-.1),(540,1345,1.0)),(a+.05,(566,1500,1.25)),(b-.25,(566,1510,1.25)),(b+.2,(566,1812,1.25)),(BND[6],(566,1822,1.25))])
    phone(im,g,sshot('warga',v,(),(),g),-9)
    if g<a: mark(im,g,t+1.1,lt(10,0,-.15),(20,1360,360,1430),'box',col=c)
    mark(im,g,a+.1,b-.35,ROW1,'box',col=c); mark(im,g,b+.25,BND[6]-.4,ROW2,'box',col=c)
def s6(im,g,t,c):
    """his list keeps running, the family chat sleeps"""
    card_text(im,g,[(t-.2,['Lebih sibuk dari',('grup keluargaku!',c)],'')])
    for k,x in enumerate((276,668)):
        p=eb((g-t+.12-.12*k)/.45); L=flat(376,400,PAPER,42); d=ImageDraw.Draw(L)
        if k==0:
            A=Image.new('RGBA',(348,284)); e=ImageDraw.Draw(A)
            for j in range(6): yy=(j*92-(g-t)*210)%552-90; e.rounded_rectangle((2,yy,346,yy+78),20,fill=(214,240,226)); glyph(e,'check',32,yy+39,18,LEAF); e.text((58,yy+39),('Periksa kata','Tambah karya')[j%2],font=font(38),fill=INK,anchor='lm')
            L.alpha_composite(A,(14,22))
        else:
            d.rounded_rectangle((26,60,300,146),26,fill=(206,238,190)); d.text((163,103),'Pagi semua',font=font(42),fill=INK,anchor='mm')
            for j in range(3): u=((g-t)*.8+j/3)%1; put(L,tl('z',round(48+44*u),GREY,'Bold'),210+90*u+10*math.sin(g*4+j),300-140*u,1-cl((u-.7)/.3))
        d.text((188,350),('Warga rajin','Grup keluarga')[k],font=font(46),fill=INK,anchor='mm'); put(im,L,x,912+(12 if k==0 else 4)*math.sin(g*(9 if k==0 else 1.6))+70*(1-p),cl(p*2),.7+.3*p)
    LY.note('card','Warga rajin / Grup keluarga',(88,712,856,1112),g)
HEAP=[(x,y) for y,xs in ((1088,(180,276,372,468,564,660,756)),(1016,(228,324,420,516,612,708))) for x in xs]
def heap(im,g,t0):
    for k,(x,y) in enumerate(HEAP):
        u=cl((g-t0-.035*k)/.42)
        if u>0: put(im,work(k),472+(x-472)*u,1010+(y-1010)*u-190*math.sin(math.pi*u)*(1-.3*u),1,.25+.25*u,(k*47%30-15)*u+(1-u)*200)
def s7(im,g,t,c):
    """one follower, a warehouse full of work"""
    one=lw(13,'satu'); full=lw(13,'karyanya',.12); card_text(im,g,[(t-.15,['JAH',('GAJAH!',c)],'',150),(lt(13,0,-.05),['Pengikutnya satu,',('karya segudang!',c)],'')])
    jolt=sum(18*math.sin(math.pi*cl((g-x)/.3)) for x in (t+.05,t+.5,lt(12,1,.12),lt(12,1,.6),full)); sh=.0 if g<full else 3*math.sin(40*(g-full))*math.exp(-5*(g-full)); p=eb((g-t+.1)/.5)
    put(im,gudang(),472,912-jolt+80*(1-p),1,.6+.4*min(p,1.04),sh); LY.note('card','gudang karya',(82,706,862,1125),g)
    for k in range(24):
        u=(g-t-.25-.2*k)/.62; x0=-60 if k%2 else 1000
        if 0<u<1 and t+.25+.2*k<full-.3: put(im,work(k),x0+(472-x0)*u,820+(1010-820)*u-150*math.sin(math.pi*u),1-cl((u-.85)/.15),.62-.32*u,(1-u)*(-160 if k%2 else 160))
    if g>=full: heap(im,g,full)
    if g>=lt(13,0,.1): pill(im,'1 pengikut',226,744+4*math.sin(g*3),eb((g-lt(13,0,.1))/.4)*pulse(g,one,.12))
def s8(im,g,t,c):
    """first his work, then the button; the audience agrees"""
    ask=lt(15,0,-.06); see=lw(14,'lihat'); card_text(im,g,[(t-.1,['Sebelum follow,',('lihat karyanya!',c)],''),(ask,['BETUL',('APA BETUL?',c)],''),(lt(15,1,.05),[('BETULLL!',c)],'',196)])
    w=eio3((g-ask+.25)/.3); u=eio3((g-t-.05)/.5)
    if w<1:
        for k,x in enumerate((276,668)):
            on=(k==0 and g>=see) or False; p=u if k==0 else eb((g-t-.5)/.45); L=flat(376,400,CARD_SUN if on else PAPER,42); d=ImageDraw.Draw(L); d.ellipse((24,22,92,90),fill=RUST); d.text((58,57),str(k+1),font=font(46),fill=WHITE,anchor='mm')
            d.text((188,350),('Lihat karya','Baru follow')[k],font=font(48),fill=INK,anchor='mm')
            if k: B=flat(270,106,INK if g<see+.9 else LEAF,53); ImageDraw.Draw(B).text((135,53),'Ikuti',font=font(50),fill=WHITE,anchor='mm'); put(L,B,188,206,1,1+.05*math.sin(g*6))
            if p>0: put(im,L,x,912+6*math.sin(g*2.6+k*2)-14*math.sin(math.pi*cl((g-see)/.3))*(k==0)+330*w,cl(p*2)*(1-w),.7+.3*p)
        put(im,gudang(),472-196*u,912+(884-912)*u+6*math.sin(g*2.6)*u-14*math.sin(math.pi*cl((g-see)/.3))+330*w,1-w,1-.5*u); LY.note('card','Lihat karya / Baru follow',(88,712,856,1112),g)
        if u<1: [put(im,work(k),x+(276-x)*u,y-60*u,1-u,.5*(1-.6*u),(k*47%30-15)) for k,(x,y) in enumerate(HEAP)]; pill(im,'1 pengikut',226,744,1-u) if u<.9 else None
        if g>t+.5: P=vk(g,[(t+.5,(742,880,0)),(see-.5,(742,880,0)),(see-.1,(300,862,0)),(99,(300,862,0))]); hand(im,P[0]+5*math.sin(g*4),P[1]+3*math.sin(g*5)+240*w,tapped(g,see),140,cl((g-t-.5)*4)*(1-w)); cue(see,'tap') if 0<=g-see<.1 else None
    e=lt(15,1); crowd(im,g,[e+.1,e+.72,e+1.35],y=962,t_in=ask)
def s9(im,g,t,c):
    """where is that button? a magnifier wanders over his card"""
    card_text(im,g,[(t-.2,['Tombol follow',('di mana?',c)],'')]); p=eb((g-t+.1)/.45); put(im,resident(),472,914+6*math.sin(g*2.4)+70*(1-p),cl(p*2),.7+.3*p,1.5*math.sin(g*3)); LY.note('card','cari tombol',(82,700,862,1120),g)
    a=(g-t)*3.1; put(im,PR.get('magnifier',250),520+250*math.sin(a),930+92*math.sin(a*1.7+.6),cl((g-t-.1)*5),1,10*math.sin(a))
    for x,y,at in ((820,744,.5),(118,760,1.1)): bang(im,'?',x,y,g,t+at,c if x>400 else CARD_SUN,130)
FOLLOW=(549,1233,1044,1353)
def s10(im,g,t,c):
    """one tap: Ikuti becomes Mengikuti, one follower becomes two"""
    tap=lw(17,'ketuk',.42); card_text(im,g,[(t-.25,['Masuk ke',('akunmu,',c)],''),(lw(17,'ketuk',-.05),['lalu ketuk',('Ikuti.',c)],'')])
    v=vk(g,[(t,(540,700,1.0)),(t+.3,(540,720,1.0)),(tap-.5,(676,934,1.34)),(tap+.25,(676,934,1.34)),(tap+.7,(540,900,1.0)),(BND[11],(540,904,1.0))])
    phone(im,g,sshot('warga' if g<tap+.07 else 'diikuti',v,(),[(tap,((FOLLOW[0]+FOLLOW[2])/2,(FOLLOW[1]+FOLLOW[3])/2))],g),-9)
    if g<tap-.05: mark(im,g,tap-.8,tap-.28,FOLLOW,'box',col=c)
    if g>=tap+.75: mark(im,g,tap+.75,BND[11]-.35,(290,972,500,1036),'box',col=c); pill(im,'Jadi 2 pengikut!',600,1094,eb((g-tap-.75)/.4),50,c)
def arrive(u):
    """the Bekesah page while his post pushes in on top (u 0..1)"""
    B=V2.src('bekesah')
    if u>=1: return B
    o=B.copy(); o.paste((10,10,10),(0,285,1080,1300)); o.paste(B.crop((0,690,1080,1200)),(0,round(690-390*(1-u))))
    if u>.05: q=B.crop((0,285,1080,640)); o.paste(Image.blend(Image.new('RGB',q.size,(10,10,10)),q,cl(u*1.6-.6)),(0,285))
    return o
def s11(im,g,t,c):
    """he writes; it lands on your page"""
    fly=lw(18,'tulisannya',.1); land=fly+.42; card_text(im,g,[(t-.2,['Dia menulis',('Bekesah,',c)],''),(lw(18,'tulisannya',-.05),['muncul di',('Bekesah-mu.',c)],'')])
    v=vk(g,[(t,(540,105,1.0)),(land,(540,108,1.0)),(land+.6,(540,136,1.04)),(BND[12],(540,142,1.04))]); phone(im,g,screen4(arrive(eio3((g-land+.12)/.4)),v,(),(),g),-9,top=712-16*math.sin(math.pi*cl((g-land)/.3)))
    if g<land+.1:
        p=eb((g-t-.15)/.45); u=eio3((g-fly)/.42); L=flat(570,250,PAPER,38); d=ImageDraw.Draw(L); L.alpha_composite(nobody(46,LEAF),(26,26)); d.rounded_rectangle((140,52,340,80),14,fill=(206,196,176)); w=cl((g-t-.4)/(fly-t-.5))
        for k,full in enumerate((500,460,300)):
            r=cl(w*3-k)
            if r>0: d.rounded_rectangle((36,132+k*36,36+full*r,132+k*36+20),10,fill=GREY)
            if 0<r<1: d.rectangle((42+full*r,126+k*36,47+full*r,158+k*36),fill=RUST)
        if g>t+.15: put(im,L,566+(540-566)*u,1010+(905-1010)*u+4*math.sin(g*4),1-cl((g-land+.12)/.2),(.6+.4*p)*(1-.12*u),2*math.sin(g*3)*(1-u)); LY.note('card','tulisan baru',(281,885,851,1135),g)
    mark(im,g,land+.65,BND[12]-.42,(30,306,1054,590),'box',col=c)
@lru_cache(None)
def nota():
    L=flat(560,400,WHITE,14); d=ImageDraw.Draw(L); d.text((280,62),'NOTA',font=font(68),fill=RUST,anchor='mm'); d.text((280,128),'utang budi',font=font(54),fill=INK,anchor='mm')
    for x in range(36,524,28): d.line((x,172,x+14,172),fill=GREY,width=4)
    d.text((36,226),'Follow',font=font(48,'Medium'),fill=INK,anchor='lm'); d.text((524,226),'1x',font=font(48),fill=INK,anchor='rm'); d.text((36,304),'Wajib balas',font=font(48,'Medium'),fill=INK,anchor='lm'); d.text((524,304),'!!!',font=font(56),fill=RUST,anchor='rm'); return L
@lru_cache(None)
def torn(side):
    """left or right half of the note, with a ragged edge"""
    L=nota().copy(); m=Image.new('L',L.size,0); e=[(280+(16 if j%2 else -14),j*25) for j in range(17)]; ImageDraw.Draw(m).polygon(([(0,0)]+e+[(0,400)]) if side<0 else ([(560,0)]+e+[(560,400)]),fill=255)
    a=np.asarray(L).copy(); a[...,3]=np.minimum(a[...,3],np.asarray(m)); return Image.fromarray(a)
def arrow(d,x0,x1,y,col,w=16,dash=0,ph=0.0):
    s=1 if x1>x0 else -1; h=34
    if dash:
        x=x0+s*(ph%dash)
        while (x1-s*h-x)*s>0: d.line((x,y,x+s*min(dash*.55,abs(x1-s*h-x)),y),fill=col,width=w); x+=s*dash
    else: d.line((x0,y,x1-s*h,y),fill=col,width=w)
    d.polygon([(x1,y),(x1-s*(h+12),y-h),(x1-s*(h+12),y+h)],fill=col)
def s12(im,g,t,c):
    """follow for his work, not to be owed something"""
    ok=lt(20,0,-.05); why=lw(20,'karyanya'); bill=lw(20,'bukan',-.05); rip=lw(20,'utang',.15)
    card_text(im,g,[(t-.2,['Nggak di-follow',('balik?',c)],''),(ok,['Follow karena',('karyanya,',c)],''),(bill,['bukan karena',('utang budi!',c)],'')]); out=eio3((g-bill)/.25)
    if out<1:
        p=eb((g-t+.1)/.45); y=842+330*out; put(im,face('napi','smile' if g>=ok else 'shock',128),204,y+5*math.sin(g*3),1-out,.6+.4*p); put(im,nobody(128,LEAF),736,y+5*math.sin(g*3+2),1-out,(.6+.4*p)*pulse(g,why,.12)); d=ImageDraw.Draw(im)
        if out<.1:
            q=eoe((g-t-.15)/.5); arrow(d,346,346+246*q,y-44,CARD_SUN,20) if q>.35 else None; b=1-cl((g-ok)/.3)
            if b>0 and g>t+.5: arrow(d,592,350,y+54,tuple(round(150*b+v*(1-b)) for v in CARD_BASE['plum'][0]),14,46,(g*60)%46); bang(im,'?',470,y+56,g,t+.7,c,130) if b>.9 else None
        for k in range(4):
            a=ok+.25+.28*k
            if g>=a: cue(a,'pop',-8); put(im,work(k),184+k*192,1060-8*abs(math.sin(g*5+k))+330*out,1-out,.8*eb((g-a)/.35)*pulse(g,why+.05*k,.14))
        LY.note('card','Napi dan warga',(88,716,860,1125),g)
    if g>=bill+.08:
        s=1+.5*(1-eoe((g-bill-.08)/.25)); u=cl((g-rip)/max(.85,BND[13]+.1-rip)); LY.note('card','nota utang budi',(192,706,752,1106),g)
        if g<rip: put(im,nota(),472+(5*math.sin(g*50) if g>rip-.25 else 0),906,cl((g-bill-.08)*8),s,-4)
        else:
            for sd in (-1,1): put(im,torn(sd),472+sd*(26+92*eoe(u*1.6)),894+30*u*u-34*math.sin(math.pi*cl(u*1.5)),1,1,-4-sd*(9*eoe(u*1.6)+3*math.sin(g*6)*u))
def s13(im,g,t,c):
    """the split again: somebody sits on the chair now"""
    up=lw(21,'satu',.05); card_text(im,g,[(t-.2,['Artisnya tetap,',('tetangganya +1!',c)],'')]); split(im,g,t,None,None,up)
def s14(im,g,t,c):
    e=lt(22,1); card_text(im,g,[(t-.2,['KEPROK',('ATUH!',c)],'',140)]); crowd(im,g,[e+.1,e+.7,e+1.3],y=962,t_in=t-.06,claps=(e-.1,BND[15]))
@lru_cache(None)
def book():
    L=flat(620,250,(18,98,110),26); d=ImageDraw.Draw(L); d.rounded_rectangle((14,226,606,244),8,fill=PAPER); d.rectangle((46,0,54,222),fill=(12,70,82)); d.text((336,76),'Kamus',font=font(74),fill=PAPER,anchor='mm'); d.text((336,160),'Sambas',font=font(74),fill=CARD_SUN,anchor='mm'); return L
FOUR=(('santri',214),('baim',386),('enggar',558),('rino',730))
def s15(im,g,t,c):
    """the people behind the dictionary; artists or neighbours? and back to the first card"""
    q=lt(24,0,-.1); a,b,say=lw(24,'artis'),lw(24,'tetangga'),lw(24,'Jawab',-.05); end=eio3((g-DUR+.5)/.4)
    card_text(im,g,[(t-.25,['Kenalan dengan',('warga Sambas.',c)],'Bersama SambasKu.'),(q,['Banyak artis',('atau tetangga?',c)],''),(say,['Jawab di',('komentar!',c)],'')]); out=eio3((g-q+.1)/.35)
    if out<1:
        for k,(who,x) in enumerate(FOUR):
            p=eb((g-t-.25-.3*k)/.5); cue(t+.25+.3*k,'pop',-7)
            if g>t+.25+.3*k: put(im,face(who,'laugh' if int(g*1.1+k)%2 else 'smile',88,((94,160,176),RUST,LEAF,GOLD)[k]),x,1010-172*p-16*abs(math.sin(g*4+k))+430*out,1-out,1,5*math.sin(g*3+k))
        p=eb((g-t+.1)/.45); put(im,book(),472,1002+60*(1-p)+430*out,1-out,.7+.3*p); LY.note('card','Kamus Sambas',(120,740,824,1127),g)
    if g<q+.05: return
    p=eb((g-q-.05)/.45); put(im,resident(),472,784+(916-784)*end,cl(p*2),(.48*(.6+.4*p))*(1-end)+end,2*math.sin(g*4)*(1-end))
    for k,(x,at) in enumerate(((276,a),(668,b))):
        p=eb((g-q-.15-.14*k)/.45)
        if g<q+.15+.14*k: continue
        on=(k==0 and a<=g<b) or (k==1 and b<=g<say) or (g>=say and int((g-say)/.45)%2==k); s=(.7+.3*p)*(1.05 if on else 1); L=flat(376,206,CARD_SUN if on else PAPER,42); d=ImageDraw.Draw(L)
        if k: house(d,76,108,42,RUST,PAPER); d.text((138,106),'Tetangga',font=font(43),fill=INK,anchor='lm')
        else: L.alpha_composite(star(54),(34,48)); d.text((168,106),'Artis',font=font(60),fill=INK,anchor='lm')
        put(im,L,x,1032+5*math.sin(g*2.7+k*2)-(14 if on else 0)+330*end,cl(p*2)*(1-end),s,1.5*math.sin(g*3+k))
    LY.note('card','Artis / Tetangga',(80,694,866,1125),g)
SCN=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14,s15]
def play(g,i): im=card_scene(g,i,LABEL[i]); SCN[i](im,g,BND[i],hi(i)); return im
SC4=[lambda g,i=i:play(g,i) for i in range(16)]
def cover_art(im): L=resident(); L=L.resize((L.width*3,L.height*3),Image.BICUBIC).rotate(4,Image.BICUBIC,expand=True); put(im,L.resize((L.width//3,L.height//3),Image.LANCZOS),472,916)      # turned at 3x: clean edges
COVER=dict(title=['Level 11,',('pengikut 1?',CARD_CORAL)],label='Follow warga',bg='maroon',art=cover_art,pose='napi_arms',cues=LCUES,react=[(0,'shock')],t=.35)
kit(globals(),'scene_main')
