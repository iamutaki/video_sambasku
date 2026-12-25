"""Episode 34_ikuti_bekesah: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / card_look.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/34_ikuti_bekesah/:
  python work/scripts/render_video.py frames 3.5 12.0 --guides --marks     stills + safe-zone audit + indicator check
  python work/scripts/render_video.py hook                                 the first 3 s: who, which face, words, motion
  python work/scripts/render_video.py all                                  full render (parallel)
Every time below hangs on a dialogue line: lt(line, fraction, seconds) or lw(line, 'word', seconds), so a real take only
needs speakers.json (26 lines), asr.json and targets.json. SAMBASKU_PREVIEW=1 adds Gufron's text for the voiceless preview."""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')
kit(globals(), 'card_look')
from functools import lru_cache
import mocks                     # the redrawn app screens (work/scripts/mocks.py), for the text typed letter by letter

CTA_T=DUR+1                      # the closing question keeps the characters on screen
TONES=['maroon','plum','teal','navy','maroon','teal','plum','navy','plum','teal','maroon','navy','plum','sun','sun']
SMOOTH_MOTION=True; ACTING=True; CROWD='stadium'; REACTION_MARKS=False
PROOF=os.environ.get('SAMBASKU_PREVIEW')=='1'
if PROOF: GRADE=dict(grain=0,sat=1.0,warm=0); MBLUR=1
if len(BND)!=16: raise SystemExit('targets.json needs the 14 cuts of the 15 scenes')
SUN={13,14}
PIP={3,5,7,11}
# Arman and Ibnul share the left seat: they only swap while it is empty (0.5 s or more)
DUO=[(0,lt(2,1,-.24)),(BND[4],BND[5]-.42),(BND[6],BND[7]-.42),(BND[8],lt(13,1,.05)),(lt(15,0,-.3),BND[9]-.1),
     (BND[10],BND[11]-.42),(BND[12],lt(21,1,-.24)),(lt(25,0,-.35),DUR+1)]
CUES=mk_cues([(t,'gufron_'+p,0) for t,p in [
    (0,'arms'),(lt(1),'open'),(lt(2),'think'),(lt(3),'arms'),(lt(4),'open'),(lt(5),'point'),(lt(6),'open'),(lw(6,'ketuk'),'point'),
    (lt(7),'arms'),(lt(8),'open'),(lt(9),'point'),(lt(10),'arms'),(lt(11),'open'),(lt(12),'point'),(lt(13),'think'),(lt(14),'open'),
    (lt(15),'arms'),(lt(16),'point'),(lt(17),'open'),(lt(18),'arms'),(lt(19),'open'),(lt(20),'point'),(lt(21),'think'),(lt(22),'arms'),
    (lt(23),'open'),(lt(24),'point'),(lt(25),'arms')]])
LCUES=mk_cues([(t,p,1) for t,p in [
    (0,'arman_open'),(lt(1),'arman_think'),(lt(2),'arman_point'),(lt(4),'arman_open'),(lt(10),'arman_point'),(lt(12),'arman_think'),
    (lt(14,.5),'ibnul_open'),(lt(17),'arman_open'),(lt(19),'arman_think'),(lt(21,.55),'arman_open'),(lt(23),'ibnul_point'),(lw(25,'Adu'),'ibnul_open')]])
LREACT=[(-.7,'worried',2.6),(lt(2),'proud',2.2),(lt(7,0,.1),'sheepish',2.2),(lt(10),'shock'),(lt(10,.55),'sheepish',1.6),(lt(13),'sheepish',2.2),
        (lt(15,0,.05),'worried',2.0),(lt(18,0,.1),'proud',2.0),(lt(21,0,.1),'worried',2.2),(lt(25,0,.5),'cheeky',2.2)]
REACT=[(lt(0,.5),'confused'),(lt(2,.55),'shock'),(lt(3,1),'laugh'),(lt(5,.1),'proud',2),(lt(7,.4),'laugh'),(lt(8),'jump'),(lt(10,.3),'cheeky',1.8),
       (lt(13,.35),'confused'),(lt(15,.4),'laugh'),(lt(17),'jump'),(lt(18,.3),'proud',1.8),(lt(21,.4),'worried',1.8),(lt(22,1),'laugh'),(lt(23),'jump'),(lt(25,.3),'cheeky',2)]
MUSIC_DIP=[(lt(3,0,-.1),lt(3,1,.1)),(lt(7,.6),lt(8,0,.1)),(lt(22,0,-.1),lt(22,1,.1))]
READ=[(lt(1,.3),lt(1,1)),(lt(10,.1),lt(10,1)),(lt(14,.2),lt(14,1)),(lt(25,.35),lt(25,.8))]
PUNCH=[(0.05,.05),(lt(8,0,.05),.05),(lt(22,0,.05),.05)]
SFX_MAX_PM=36
SFX=[[0.08,'boing',-6],[lw(1,'baca'),'paper',-5],[lt(2,1),'pop',-5],[lt(3,0,.12),'scratch',-6],[lt(3,1,.12),'crowd_laugh',-5],[lw(5,'kamu'),'chime',-6],
     [lt(7,.45),'boing',-6],[lt(8,0,.42),'impact',-7],[lt(8,1,.1),'crowd_wow',-5],[lw(10,'aku'),'boing',-6],[lt(12,.5,.1),'chime',-6],[lw(15,'ditinggal',.2),'crickets',-9],
     [lt(17,1,.1),'crowd_betul',-5],[lw(18,'cerita'),'blip',-5],[lt(20,.25),'chime',-6],[lt(22,0,.04),'thump',-5],[lt(22,1,.12),'crowd_laugh',-5],
     [lt(23,1),'claps',-6],[lt(23,1,.12),'crowd_cheer',-6],[lw(25,'tetangga'),'pop',-5],[lw(25,'teman'),'pop',-5],[lw(25,'Adu'),'paper',-6]]
TRANS={1:'whip',2:'stack',3:'match',4:'zoom',5:'iris',6:'match',7:'stack',8:'whip',9:'zoom',10:'cut',11:'match',12:'whip',13:'zoom',14:'stack'}
PAPER=(255,246,221); RUST=(179,59,43); DARKC=(24,24,28); GREY=(122,116,124)
SCRIPT=[line(i)['text'] for i in range(26)]
if [l.strip() for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','script.txt'),encoding='utf-8') if l.strip()]!=SCRIPT:
    raise SystemExit('speakers.json and script.txt differ: align the 26 dialogue lines first')

# ------------------------------------------------------------------ drawing: people, story cards, the pointing hand
@lru_cache(None)
def face(c,kind,r,ring=None):
    """a character's head in a circle, like the app's avatar"""
    k=3; n=2*r; a=Image.new('RGBA',(n,n),(94,160,176,255)); h=_head(c,kind,round(n*1.12),False,1.0); a.alpha_composite(h,((n-h.width)//2,round(n*.04))) if h.width<=n else a.paste(h,((n-h.width)//2,round(n*.04)),h)
    m=Image.new('L',(n*k,n*k)); ImageDraw.Draw(m).ellipse((0,0,n*k-1,n*k-1),fill=255); a.putalpha(m.resize((n,n),Image.LANCZOS))
    if ring:
        o=Image.new('RGBA',((n+20)*k,(n+20)*k)); ImageDraw.Draw(o).ellipse((0,0,(n+20)*k-1,(n+20)*k-1),fill=ring+(255,)); o=o.resize((n+20,n+20),Image.LANCZOS); o.alpha_composite(a,(10,10)); return o
    return a
def put(im,L,cx,cy,al=1.0,s=1.0,rot=0.0):
    if s<.03 or al<=.01: return
    if abs(s-1)>.004: L=L.resize((max(1,round(L.width*s)),max(1,round(L.height*s))),Image.BICUBIC)
    if rot: L=L.rotate(rot,Image.BICUBIC,expand=True)
    pa(im,L,round(cx-L.width/2),round(cy-L.height/2),al)
def flat(w,h,col,rad=36): return glass(w,h,rad,col+(255,),col+(255,)).copy()
@lru_cache(None)
def mini(c,name,on):
    """one neighbour with a story: the bars stand for the text; on = you follow this one"""
    L=flat(376,186,PAPER,32); d=ImageDraw.Draw(L); L.alpha_composite(face(c,'smile',56),(22,37)); d.text((152,56),name,font=font(42),fill=INK,anchor='lm')
    for y,w in ((92,196),(120,150)): d.rounded_rectangle((152,y,152+w,y+14),7,fill=(206,192,164))
    if on: d.rounded_rectangle((3,3,372,182),30,outline=RUST+(255,),width=8)
    return L
@lru_cache(None)
def story(who,name,when,rows,sz=52,h=372,hint=False):
    L=flat(780,h,PAPER,44); d=ImageDraw.Draw(L); L.alpha_composite(face(who,'smile',52),(38,32)); d.text((164,84),name,font=font(50),fill=INK,anchor='lm')
    if when: d.text((742,84),when,font=font(36,'Medium'),fill=GREY,anchor='rm')
    for k,r in enumerate(rows): d.text((42,184+k*66),r,font=font(sz,'Medium' if hint else 'Bold'),fill=GREY if hint else INK,anchor='lm')
    return L
def hand(im,x,y,press=0.0,h=168,al=1.0):
    """the shared glove with its fingertip on (x,y); press 0..1 = pushed down"""
    f=_finger_sprite(h); s=1-.09*press; f=f.resize((round(f.width*s),round(h*s)),Image.LANCZOS) if press>.01 else f
    pa(im,f,round(x-f.width*FG_TIP),round(y+4+10*(1-press)),al)
def tapped(g,t): return max(0.0,1-abs(g-t)/.13)
def badge(im,kind,x,y,g,t,col,r=44,fg=WHITE):
    """a round check / cross that pops at t"""
    if g<t: return
    s=eb((g-t)/.4); _blot(im,x,y,r*s,col,1.0); d=ImageDraw.Draw(im); u=r*.55*s
    if u<4: return
    if kind=='check': glyph(d,'check',x,y,u*1.15,fg)
    else:
        for a in (1,-1): d.line((x-u*.75,y-a*u*.75,x+u*.75,y+a*u*.75),fill=fg,width=max(3,round(u*.42)))
def phone(im,g,scr,ts,x=540,top=712,rz=0.0,fade=(1310,1490),out=None):
    y=top+6*math.sin(g*2.15)+560*(1-eoe((g-ts)/.7)); al=cl((g-ts)*5)
    if out and g>out: x-=900*eio3((g-out)/.34)
    phone_crop(im,scr,x+7*math.sin(g*1.45),y,LY.PHONE_S_WIDE,.03*math.sin(g*1.9),0,rz+.006*math.cos(g*1.3),al,fade=fade)
DP=3                                                     # mock px per dp
def dp(*r): return tuple(v*DP for v in r)

# ------------------------------------------------------------------ the walk to the market
@lru_cache(None)
def stall():
    k=2; L=Image.new('RGBA',(300*k,330*k)); d=ImageDraw.Draw(L); R=lambda x0,y0,x1,y1,c,r=0: d.rounded_rectangle((x0*k,y0*k,x1*k,y1*k),r*k,fill=c)
    for x in (22,264): R(x,90,x+14,326,(126,82,58))
    R(14,214,286,326,(176,112,70),10); R(14,214,286,232,(214,146,92),8)
    for i,(c,n) in enumerate((((240,96,66),4),((255,206,82),4),((116,190,92),4))):
        for j in range(n): d.ellipse(((26+i*88+j*18)*k,(188-(j%2)*10)*k,(26+i*88+j*18+28)*k,(216-(j%2)*10)*k),fill=c)
    for i in range(6): R(6+i*48,74,54+i*48,128,(237,97,66) if i%2==0 else PAPER,0); d.pieslice(((6+i*48)*k,108*k,(54+i*48)*k,150*k),0,180,fill=(237,97,66) if i%2==0 else PAPER)
    R(60,8,240,72,INK,14); d.text((150*k,41*k),'PASAR',font=font(44*k),fill=CARD_SUN,anchor='mm'); return L.resize((300,330),Image.LANCZOS)
@lru_cache(None)
def tree(h):
    k=2; L=Image.new('RGBA',(150*k,h*k)); d=ImageDraw.Draw(L); d.rounded_rectangle((66*k,h*k*.5,84*k,h*k),6*k,fill=(110,66,74))
    for x,y,r,c in ((75,58,56,(84,60,142)),(48,78,38,(98,72,160)),(100,84,40,(72,50,126))): d.ellipse(((x-r)*k,(y-r)*k,(x+r)*k,(y+r)*k),fill=c)
    return L.resize((150,h),Image.LANCZOS)
GROUND=1098
def road(im,g,way,stall_x=None):
    """ground, trees sliding by (way = px walked), the market stall at stall_x"""
    for k,(x,h) in enumerate(((60,250),(420,210),(760,270),(1080,230))): pa(im,tree(h),round((x-way*.55)%1320-170),GROUND-h+4)
    if stall_x is not None and stall_x<1080: pa(im,stall(),round(stall_x-150),GROUND-326)
    d=ImageDraw.Draw(im); d.rectangle((0,GROUND,W,GROUND+44),fill=(28,12,56))
    for k in range(9): x=(k*150-way)%1350-120; d.rounded_rectangle((x,GROUND+18,x+72,GROUND+26),4,fill=(150,124,196))
def walker(im,c,kind,x,h,g,step=1.0,flip=False,hop=0.0):
    """a chibi on the road: bouncing steps while it walks (step 0..1), hop = extra height"""
    chibi(im,c,kind,round(x),round(GROUND+12-abs(math.sin(g*8.5+x*.004))*13*step-hop),h,g,-9,flip=flip,bob=False,sfx=None)
def bang(im,txt,x,y,g,t,col=CARD_SUN,sz=120):
    if g<t: return
    s=eb((g-t)/.35); L=_CB.setdefault(('bang',txt,col,sz),tl(txt,sz,col,'Bold')); put(im,L,x,y+4*math.sin(g*7),1,s,6*math.sin(g*9))

# ------------------------------------------------------------------ captions of the voiceless preview (capt.py makes the real ones)
def captions(im,g):
    if not PROOF: return
    for j in range(26):
        s=line(j); start,end=s['t0'],s['t1']
        if s['role']=='lawan' or not start-.05<=g<end+.06: continue
        words=SCRIPT[j].split(); pos=min(len(words)-1,int(cl((g-start)/(end-start))*len(words)))
        for phrase in _wrap(SCRIPT[j],font(44),704):
            ws=phrase.split()
            if pos<len(ws): break
            pos-=len(ws)
        f=font(44); w=f.getlength(phrase); layer=flat(round(w)+46,82,(6,11,33),30); d=ImageDraw.Draw(layer); x=23
        for i,word in enumerate(ws): d.text((x,41),word,font=f,fill=YEL if i==pos else WHITE,anchor='lm'); x+=f.getlength(word+' ')
        pa(im,layer,round(472-layer.width/2),1151); break
_card_presenter=presenter
def presenter(im,g,cues): _card_presenter(im,g,cues); captions(im,g)

# ------------------------------------------------------------------ scenes
LABEL=['Ilustrasi','Di jalan','Isi Bekesah','Ilustrasi','Cara mengikuti','Ilustrasi','Ilustrasi','Ilustrasi','Ilustrasi','Tanya jawab','Tulis Bekesah',
       'Ilustrasi','Ilustrasi','Tepuk tangan','Giliran kamu']
EMPTY=dict(lines=['Ikuti seseorang dulu','supaya Bekesah-nya','muncul di sini'])
def s0(im,g,t,c):
    """the empty page, shaken like a broken TV; then its own small print, big"""
    card_text(im,g,[(-1,['Kosong!',('Bekesah-ku rusak?',c)],''),(lt(1,0,-.08),['Bukan rusak.',('Coba baca!',c)],'')])
    shake=sum(.135*math.sin(24*(g-a))*math.exp(-3.2*(g-a)) for a in (-.06,.42,.90,1.38,1.9) if g>=a); r=lw(1,'baca'); u=eio3((g-r)/.4)
    hopy=sum(34*math.sin(math.pi*cl((g-a)/.3)) for a in (.42,.90,1.38,1.9))
    phone(im,g,sshot('kosong',(540,110,1.05),(),(),g),-9,472+520*shake,712-26*u-hopy,shake,(1010,1132))
    for x,yq,a,z in ((112,770,-.3,150),(938,770,.42,170),(96,960,.9,120),(850,960,1.38,130)):
        if g<lt(1,0,.1): bang(im,'?',x,yq,g,a,c if z>125 else CARD_SUN,z)
    if g>=r:
        p=eb((g-r)/.45); L=flat(780,284,PAPER,40); d=ImageDraw.Draw(L); m=eoe((g-lw(1,'ikuti'))/.4)
        if m>0: d.rounded_rectangle((34,26,34+round(m*(font(58).getlength(EMPTY['lines'][0])+24)),104),14,fill=YEL)
        for k,x in enumerate(EMPTY['lines']): d.text((46,66+k*76),x,font=font(58),fill=INK if k==0 else GREY,anchor='lm')
        put(im,L,472,968+5*math.sin(g*2.9)+70*(1-p),cl((g-r)*5),.92+.08*p); LY.note('card','Ikuti seseorang dulu',(82,826,862,1110),g)
def s1(im,g,t,c):
    """Arman really follows Ibnul, to the market; Ibnul turns round"""
    stop=lt(2,1); turn=lt(3,0,.12); flee=lt(3,1,.18); way=250*(min(g,stop)-t)+60
    card_text(im,g,[(t-.25,['Ibnul kuikuti',('sampai ke pasar!',c)],''),(lt(3,0,-.08),['Pantas ada yang',('buntutin aku!',c)],'')])
    road(im,g,way,1270-520*eio3((g-t-.5)/(stop-t-.5))); go=cl((stop-g)*5)
    j=(g-turn)/.4; hop=60*math.sin(math.pi*j) if 0<j<1 else 0; f=cl((g-flee)/1.0)
    if g<flee: walker(im,'arman','walk',226-34*cl(j),300,g,go,flip=g>turn+.25,hop=hop)
    else: chibi(im,'arman','run',192,GROUND,300,g,-9,flip=True,sfx=None,al=0); L=_CHIBI['arman','run',300,True]; pa(im,L,round(192-L.width/2-460*f*f),round(GROUND+12-300-abs(math.sin(g*11))*20))      # runs out of the picture
    walker(im,'ibnul','walk',520,330,g,go,flip=g>=turn,hop=18*math.sin(math.pi*cl((g-turn)/.25)))
    if turn<=g<flee: bang(im,'!',206,728,g,turn+.05)
    if g>=flee: bang(im,'?!',560,716,g,flee,sz=96)
PEOPLE=(('baim','Baim'),('santri','Santri'),('enggar','Enggar'),('ibnul','Ibnul'))
def s2(im,g,t,c):
    """four neighbours, four stories: only the one you follow stays lit, then his face flies to where the phone shows it"""
    pick=lw(5,'kamu'); go=BND[3]-.5
    card_text(im,g,[(t-.2,['Tempat warga',('berbagi cerita.',c)],''),(lt(5,0,-.08),['Yang muncul cuma',('yang kamu ikuti.',c)],'')])
    order=[0,1,2,3]
    for k in order:
        cc,name=PEOPLE[k]; x,y=276+(k%2)*396,790+(k//2)*212; a=t+.05+.42*k; p=eb((g-a)/.45)
        if g<a: continue
        cue(a,'pop',-7); on=k==3; q=eio3((g-pick)/.45); y+=6*math.sin(g*2.6+1.7*k); z=eio3((g-go)/.42)
        if on:
            s=(.7+.3*p)*(1+.10*q); x+=(472-x)*q*.0; L=mini(cc,name,q>.5)
            put(im,L,x,y,cl(p*2)*(1-z),s); badge(im,'check',x+176*s,y-88*s,g,pick+.3,RUST,38) if z<.5 else None
            if z>0: put(im,face('ibnul','smile',56),x-110*s+(301-x+110*s)*z,y+(989-y)*z,1,1+.08*z)
        else: put(im,mini(cc,name,False),x,y,cl(p*2)*(1-.72*q)*(1-z),(.7+.3*p)*(1-.07*q))
    LY.note('card','cerita warga',(82,694,866,1100),g)
FOLLOW=dp(183,286,348,326)
def s3(im,g,t,c):
    """his profile, one tap on Ikuti"""
    look=lw(6,'Buka'); tap=lw(6,'ketuk',.32)
    card_text(im,g,[(t-.2,['Cukup dari',('HP kamu.',c)],'Masuk akun dulu, ya.'),(look-.05,['Buka',('profilnya.',c)],''),(lw(6,'ketuk',-.05),['Ketuk',('Ikuti.',c)],'')])
    v=vk(g,[(t,(540,285,1.0)),(look+.2,(540,300,1.03)),(tap-.35,(690,560,1.32)),(tap+.2,(690,560,1.32)),(BND[4],(690,545,1.26))])
    phone(im,g,sshot('profil' if g<tap+.07 else 'mengikuti',v,(),[(tap,((FOLLOW[0]+FOLLOW[2])/2,(FOLLOW[1]+FOLLOW[3])/2))],g),-9)
    if g<tap-.05: mark(im,g,tap-.75,tap-.3,FOLLOW,'box',col=c)
def s4(im,g,t,c):
    """two ways to follow someone"""
    leg=lw(7,'Betisku'); card_text(im,g,[(t-.2,[('Cuma diketuk?',c)],'',118),(leg-.05,['Betisku telanjur',('pegal!',c)],'')])
    for k,(x,txt) in enumerate(((276,'Dibuntuti'),(668,'Diketuk'))):
        p=eb((g-t+.1-.14*k)/.45); sh=8*math.sin(40*(g-leg))*math.exp(-4*(g-leg)) if k==0 and g>leg else 0; L=flat(376,400,PAPER if k else (240,205,196),40)
        ImageDraw.Draw(L).text((188,352),txt,font=font(48),fill=INK,anchor='mm'); put(im,L,x+sh,912+6*math.sin(g*2.7+k*2)+60*(1-p),cl(p*2))
    LY.note('card','Dibuntuti / Diketuk',(88,712,856,1112),g); y=912+6*math.sin(g*2.7)
    limp=6*math.sin(g*9) if g>leg else 0
    chibi(im,'arman','run' if g<leg else 'walk',266+round(10*math.sin(g*5)),round(y+118-abs(math.sin(g*(9 if g<leg else 5)))*12),262,g,-9,bob=False,sfx=None)
    badge(im,'x',434,y-176,g,leg+.12,RUST,46); tap=t+.62+(0 if g<leg else 1.0); y2=912+6*math.sin(g*2.7+2); pr=tapped(g,tap); B=flat(290,104,INK if g<t+.62 else (38,122,92),52)
    ImageDraw.Draw(B).text((145,52),'Ikuti' if g<t+.62 else 'Mengikuti',font=font(46),fill=WHITE,anchor='mm'); put(im,B,668,y2-92,1,1-.06*pr+.05*math.sin(math.pi*cl((g-tap)/.3)))
    hand(im,690+40*cl((tap-g)/.4),y2-70+34*cl((tap-g)/.4),pr,136); badge(im,'check',826,y2-176,g,t+.8,(38,122,92),46)
ROWS=((100,204),(205,289),(290,394))      # dp: the three stories of mock_isi
def feed(g,t0,src_='isi',rows=ROWS,step=.17):
    """the Bekesah page filling up: header first, then its stories drop in one after another"""
    A=V2.src('kosong'); B=V2.src(src_)
    if g<t0: return A
    if g>=t0+step*len(rows)+.5: return B
    o=B.copy(); o.paste((10,10,10),(0,300,1080,2347))
    for k,(a,b) in enumerate(rows):
        p=eb((g-t0-step*k)/.42)
        if p>0: q=B.crop((0,a*3,1080,b*3)); o.paste(q,(0,round(a*3+150*(1-p))))
    return o
def hearts(im,g,t0,t1,cx=130,y0=965,sway=38,n=9):
    """hearts rising beside the phone, never over the text"""
    d=ImageDraw.Draw(im)
    for k in range(n):
        u=(g-t0-k*.27)/1.7
        if 0<u<1 and t0+k*.27<t1: glyph(d,'heart',cx+sway*math.sin(k*2.4+u*3),y0-290*u,(26+7*(k%3))*(1-cl((u-.8)/.2)),[(255,128,118),CARD_SUN,CARD_MINT][k%3])
def s5(im,g,t,c):
    """the empty page fills up"""
    fill=t+.42; look=lt(9,.45)
    card_text(im,g,[(t-.15,['JAH',('GAJAH!',c)],'',150),(lt(9,0,-.08),['Cerita Ibnul',('langsung muncul!',c)],'')])
    v=vk(g,[(t,(540,105,1.0)),(look,(540,105,1.0)),(look+.6,(540,262,1.0)),(BND[6],(540,266,1.0))])
    jolt=sum(16*math.sin(math.pi*cl((g-a)/.3)) for a in (fill,lt(8,1,.12),lt(8,1,.62)))
    phone(im,g,screen4(feed(g,fill),v,(),(),g),-9,top=712-jolt,rz=.03*math.sin(26*(g-t))*math.exp(-6*(g-t)))
    hearts(im,g,lt(8,1),lt(9,.4)); mark(im,g,look+.2,BND[6]-.45,dp(6,102,354,198),'box',col=c)
def s6(im,g,t,c):
    """the first story is about the reader himself"""
    a=lw(10,'cerita'); hop=lw(10,'aku')
    card_text(im,g,[(t-.2,['Lho, ini kan',('cerita tentang aku!',c)],'')])
    L=story('ibnul','Ibnul','2 jam',('Tadi ke pasar. Kok ada','yang ngikutin','dari rumah, ya?')).copy(); d=ImageDraw.Draw(L)
    for k,(x0,y,txt) in enumerate(((42+font(52).getlength('yang '),276,'ngikutin'),(42,342,'dari rumah'))):
        u=eoe((g-a-.28*k)/.35)
        if u>0: d.rounded_rectangle((x0,y,x0+font(52).getlength(txt)*u,y+9),4,fill=RUST)
    m=eoe((g-t)/.5); y=842+60*m+6*math.sin(g*2.6)*cl((g-t-.3)*3); put(im,L,540-68*m,y,1,.80+.20*m); LY.note('card','cerita Ibnul',(82,716,862,1088),g)
    p=eb((g-t-.45)/.5); j=(g-hop)/.45
    if g>t+.45: chibi(im,'arman','walk',806,round(1132+230*(1-cl(p))-(56*math.sin(math.pi*j) if 0<j<1 else 0)-abs(math.sin(g*5))*8),216,g,-9,flip=True,bob=False,sfx=None)
BELL=(332*3,72*3); SWITCH=(290*3+66,150*3)
def drawer(g,t0,on):
    """the side drawer of the bell: the page dims, the panel slides in from the right"""
    B=V2.src('notif_nyala' if on else 'notif_mati'); A=V2.src('mengikuti'); u=eoe((g-t0)/.45)
    if u<=0: return A
    if u>=.999: return B
    o=Image.blend(A,Image.blend(A,Image.new('RGB',A.size),.5),u); x=round(144+(1080-144)*(1-u)); o.paste(B.crop((144,0,144+1080-x,B.height)),(x,0)); return o
def s7(im,g,t,c):
    """bell in the profile, then the switch"""
    bell=lw(11,'lonceng',.25); sw=lt(12,.5,.1)
    card_text(im,g,[(t-.2,['Biar nggak',('ketinggalan!',c)],''),(lw(11,'ketuk',-.05),['Ketuk',('ikon lonceng.',c)],''),(lt(12,0,-.08),['Nyalakan',('Notifikasi Bekesah.',c)],'')])
    v=vk(g,[(t,(540,120,1.0)),(lw(11,'ketuk',-.3),(540,150,1.04)),(bell-.3,(720,80,1.5)),(bell+.12,(720,80,1.5)),(bell+.6,(622,118,1.18)),(sw,(622,118,1.18)),(BND[8],(622,140,1.18))])
    phone(im,g,screen4(drawer(g,bell+.12,g>=sw+.05),v,(),[(bell,BELL),(sw,SWITCH)],g),-9,top=712-14*math.sin(math.pi*cl((g-sw)/.3)))
    if g<bell-.05: mark(im,g,bell-1.0,bell-.35,dp(318,58,346,86),'ring',col=c)
    if g>=sw+.2: mark(im,g,sw+.2,BND[8]-.45,dp(60,114,350,186),'box',col=c)
def s8(im,g,t,c):
    """changed your mind: Mengikuti, Berhenti mengikuti. The finger ends up on Batal"""
    op=lw(14,'Mengikuti',.2); aim=lw(14,'Berhenti',.1); back=lt(15,.3); no=lt(15,.8)
    card_text(im,g,[(t-.2,['Kalau berubah',('pikiran?',c)],''),(lt(14,0,-.08),['Ketuk Mengikuti,',('lalu berhenti.',c)],''),(lt(15,0,-.08),['Baru diikuti,',('mau ditinggal?',c)],'')])
    u=eio3((g-op-.1)/.4); s=1-.06*tapped(g,op)
    if u<1:
        B=flat(560,140,PAPER,70); d=ImageDraw.Draw(B); d.text((330,70),'Mengikuti',font=font(64),fill=INK,anchor='mm'); glyph(d,'check',100,70,38,RUST)
        put(im,B,472,880+5*math.sin(g*3)-40*u,1-cl(u*2.6),s,3*math.sin(g*7)*cl((g-t-.4)*3)*(1-u)*cl((op-.3-g)*4)); LY.note('card','Mengikuti',(192,810,752,950),g)
    if u>0:
        L=flat(780,416,DARKC,44); d=ImageDraw.Draw(L); d.text((390,58),'Berhenti mengikuti?',font=font(52),fill=WHITE,anchor='mm'); d.text((390,118),'Kamu tidak akan lagi mengikuti Ibnul.',font=font(36,'Medium'),fill=(188,186,196),anchor='mm')
        hot=g>=aim and g<back
        for k,(txt,y0,f,tc) in enumerate((('Berhenti mengikuti',164,(226,72,72),WHITE),('Batal',286,(58,58,66),WHITE))):
            on=(k==0 and hot) or (k==1 and g>=no-.25); e=3 if on else 0; d.rounded_rectangle((36-e,y0-e,744+e,y0+102+e),28,fill=f,outline=YEL if on else None,width=6 if on else 0); d.text((390,y0+51),txt,font=font(48),fill=tc,anchor='mm')
        put(im,L,472,908+5*math.sin(g*2.6)+240*(1-u),cl((u-.3)*2.2),1-.03*tapped(g,no)); LY.note('card','Berhenti mengikuti?',(82,700,862,1116),g)
    P=vk(g,[(t+.3,(800,1070,0)),(op-.25,(520,892,0)),(op+.2,(520,892,0)),(aim,(560,930,0)),(back,(560,930,0)),(no-.2,(560,1046,0)),(99,(560,1046,0))])
    if g>t+.3: hand(im,P[0]+(5*math.sin(g*26) if aim<=g<back+.1 else 4*math.sin(g*3)),P[1],max(tapped(g,op),tapped(g,no)),150); cue(op,'tap') if 0<=g-op<.1 else None; cue(no,'tap') if 0<=g-no<.1 else None
TRIO=(('santri','Santri',190),('rino','Rino',472),('baim','Baim',754))
def s9(im,g,t,c):
    """you choose; then the audience answers"""
    ask=lt(17,0,-.06); card_text(im,g,[(t-.1,['Kamu yang pilih',('cerita siapa.',c)],''),(ask,['BETUL',('APA BETUL?',c)],''),(lt(17,1,.05),[('BETULLL!',c)],'',196)])
    picks=(lt(16,.3),lt(16,.68)); w=eio3((g-ask+.25)/.3)
    if w<1:
        for k,(who,name,x) in enumerate(TRIO):
            p=eb((g-t+.1-.12*k)/.45); on=(k==0 and g>=picks[0]) or (k==2 and g>=picks[1]); hopy=26*math.sin(math.pi*cl((g-picks[0 if k==0 else 1])/.35)) if k!=1 else 0
            y=850+7*math.sin(g*2.6+k*1.9)-hopy+320*w; put(im,face(who,'laugh' if on else 'smile',116,c if on else (38,96,108)),x,y,cl(p*2)*(1-w),.6+.4*p); T=tl(name,50,c if on else CARD_CREAM,'Bold'); pa(im,T,round(x-T.width/2),round(y+142),cl(p*2)*(1-w))
            if on: badge(im,'check',x+86,y-86,g,picks[0 if k==0 else 1],RUST,38)
        LY.note('card','pilih siapa',(64,724,880,1070),g)
        P=vk(g,[(t+.2,(330,1120,0)),(picks[0]-.1,(226,838,0)),(picks[0]+.25,(226,838,0)),(picks[1]-.1,(790,838,0)),(99,(790,838,0))]); hand(im,P[0]+4*math.sin(g*4),P[1]+240*w,max(tapped(g,x) for x in picks),130,cl((g-t-.2)*4)*(1-w))
        for x in picks: cue(x,'tap') if 0<=g-x<.1 else None
    e=lt(17,1); crowd(im,g,[e+.1,e+.72,e+1.35],y=962,t_in=ask)
def s10(im,g,t,c):
    """an empty story with his name on it"""
    card_text(im,g,[(t-.1,['Aku juga',('mau cerita!',c)],'')]); L=story('arman','Arman','',('Tulis di sini.',),hint=True).copy(); d=ImageDraw.Draw(L)
    if int(g*2.6)%2==0: d.rectangle((40,152,45,214),fill=RUST)
    y=902+6*math.sin(g*2.6); put(im,L,472,y+50*(1-eoe((g-t)/.5))); LY.note('card','Tulis di sini',(82,716,862,1088),g)
    # the pen circles over the first line, ready to start
    a=lw(18,'cerita'); u=eoe((g-t-.25)/.5); f=eio3((g-BND[11]+.4)/.4)
    if u>0:
        P=_CB.get('pen')
        if P is None: P=Image.new('RGBA',(200,200)); icon(ImageDraw.Draw(P),'pencil',100,100,86,CARD_CORAL+(255,),bg=PAPER+(255,)); _CB['pen']=P
        x,y=560+70*math.cos(g*4),970+22*math.sin(g*8)+200*(1-u); put(im,P,x+(781-x)*f,y+(804-y)*f-60*math.sin(math.pi*f),u,(1+.12*math.sin(math.pi*cl((g-a)/.4)))*(1-.72*f),8*math.sin(g*8)*(1-f))
@lru_cache(None)
def typed(n):
    return mocks.compose(' '.join(mocks.ARMAN[0][3].split()[:n])).im.convert('RGB')
PEN=(334*3,72*3); SEND=(180*3,294*3)
def s11(im,g,t,c):
    """pen, text, Kirim; then a follower's phone gets the story"""
    pen=lw(19,'pena',.15); wr=lw(19,'tulis',.1); send=lw(19,'Kirim',.2); swap=lt(20,0,.15); n=len(mocks.ARMAN[0][3].split())
    card_text(im,g,[(t-.2,['Ketuk',('ikon pena.',c)],''),(lw(19,'tulis',-.05),['Tulis',('ceritamu.',c)],''),(lw(19,'Kirim',-.12),['Lalu',('Kirim.',c)],''),(lt(20,0,-.05),['Muncul di Bekesah',('pengikutmu.',c)],'')])
    if g<swap+.34:
        v=vk(g,[(t,(640,105,1.12)),(pen-.1,(720,112,1.4)),(pen+.12,(720,112,1.4)),(pen+.45,(540,105,1.0)),(wr+.25,(540,105,1.0)),(wr+.6,(540,272,1.0)),(99,(540,272,1.0))]); k=min(n,max(0,int((g-wr)/max(.05,(send-.45-wr)/n))+1)) if g>=wr else 0
        if g<pen+.42: scr=vnav(g,pen+.12,lambda:sshot('isi',v,(),[(pen,PEN)],g),lambda:screen4(typed(0),v,(),(),g),'push',.3)
        else: scr=screen4(typed(k),v,(),[(send,SEND)],g)
        phone(im,g,scr,-9,out=swap)
        if g<pen-.05: mark(im,g,t+.35,pen-.35,dp(320,58,348,86),'ring',col=c)
    if g>=swap:
        land=swap+.55; v=vk(g,[(swap,(540,105,1.0)),(land+.6,(540,105,1.0)),(BND[12],(540,114,1.0))]); x=540+900*(1-eoe((g-swap)/.5))
        phone(im,g,screen4(feed(g,land,'teman',((100,204),)),v,(),(),g),-9,x=x,top=712-20*math.sin(math.pi*cl((g-land)/.35)))
        hearts(im,g,land+.3,BND[12]-.5); mark(im,g,lt(20,.62,.2),BND[12]-.45,dp(6,102,354,200),'box',col=c)
def s12(im,g,t,c):
    """who would follow Arman? Ibnul would, but not to the market"""
    me=lt(22,0,-.05); go=lw(22,'Tapi',-.05); no=lw(22,'pasar'); e=lt(22,1,.12)
    card_text(im,g,[(t-.2,['Siapa yang mau',('ngikutin aku?',c)],''),(me,[('Aku!',c)],'',200),(go,['Tapi nggak',('sampai ke pasar!',c)],'')])
    if g<me+.1:
        p=eoe((g-t+.1)/.5); y=900+6*math.sin(g*2.6); L=flat(780,372,PAPER,44); d=ImageDraw.Draw(L); L.alpha_composite(face('arman','smile',96),(44,90)); d.text((276,140),'Arman',font=font(76),fill=INK,anchor='lm'); d.text((276,238),'0 pengikut',font=font(62),fill=RUST,anchor='lm')
        put(im,L,472,y+80*(1-p),cl(p*2)*(1-eio3((g-me+.05)/.15))); LY.note('card','0 pengikut',(82,714,862,1086),g)
        for k in range(3):
            a=lt(21,.3+.2*k)
            if g>=a: bang(im,'?',668+72*k,806+14*(k%2),g,a,(214,150,92),84)
    closeup(im,'ibnul','laugh',g,me,go-.1,cx=472,cy=920,h=430,glow=CARD_MINT)
    if g>=go:
        cross=g>=no; q=cl((g-go)/.35); way=230*(g-go); j=[56*math.sin(math.pi*cl((g-a)/.4)) for a in (e,e+.5)]; road(im,g,way if g<e else 230*(e-go),760)
        LY.note('card','ke pasar',(82,772,880,1100),g); st=cl((e-g)*5)
        walker(im,'arman','walk',420-60*(1-q),280,g,st,hop=max(j)); walker(im,'ibnul','cheer' if g>=e else 'walk',190-90*(1-q),310,g,st,hop=j[1]*.8)
        if cross:
            s=eb((g-no)/.35); d=ImageDraw.Draw(im); r=112*s
            for a in (1,-1): d.line((760-r,920-a*r,760+r,920+a*r),fill=(255,92,82),width=max(4,round(30*s)))
def s13(im,g,t,c):
    e=lt(23,1); card_text(im,g,[(t-.2,['KEPROK',('ATUH!',c)],'',140)]); crowd(im,g,[e+.1,e+.7,e+1.3],y=962,t_in=t-.06,claps=(e-.1,BND[14]))
def house(d,x,y,u,col,door):
    d.polygon([(x-u*1.15,y-u*.1),(x,y-u),(x+u*1.15,y-u*.1)],fill=col); d.rectangle((x-u*.82,y-u*.15,x+u*.82,y+u*.8),fill=col); d.rounded_rectangle((x-u*.22,y+u*.18,x+u*.22,y+u*.8),6,fill=door)
def s14(im,g,t,c):
    """the page is full now; whose story first?"""
    q=lt(25,0,-.1); a,b,adu=lw(25,'tetangga'),lw(25,'teman'),lw(25,'Adu',-.05)
    card_text(im,g,[(t-.25,['Berbagi cerita',('di Bekesah.',c)],'Bersama SambasKu.'),(q,['Kamu ikuti',('siapa duluan?',c)],''),(adu,['Adu di',('komentar!',c)],'')])
    out=eio3((g-q+.1)/.35)
    if out<1: phone(im,g,screen4(feed(g,t+.35),vk(g,[(t,(540,105,1.0)),(t+1.6,(540,105,1.0)),(q,(540,120,1.0))]),(),(),g),-9,472,740+430*out,0,(1010,1132)); hearts(im,g,t+.9,q-.4,cx=846,y0=1060,sway=16)
    if g<q: return
    for k,(x,rows,at) in enumerate(((276,('Tetangga',),a),(668,('Teman lama',),b))):
        p=eb((g-q-.1-.14*k)/.45)
        if g<q+.1+.14*k: continue
        beat=at if g<adu else adu+.45*(2*int((g-adu-.0)/.9)+k); on=(k==0 and a<=g<b) or (k==1 and b<=g<adu) or (g>=adu and int((g-adu)/.45)%2==k); s=(.7+.3*p)*(1+(.05 if on else 0)*eoe((g-beat)/.2))
        L=flat(376,372,(PAPER if not on else CARD_SUN),42); d=ImageDraw.Draw(L)
        if k==0: house(d,132,150,74,RUST,PAPER); house(d,256,162,60,(18,98,110),PAPER)
        else: L.alpha_composite(face('santri','laugh',66),(56,82)); L.alpha_composite(face('enggar','laugh',66),(186,82))
        d.text((188,306),rows[0],font=font(50),fill=INK,anchor='mm'); put(im,L,x,900+7*math.sin(g*2.7+k*2)-(16 if on else 0)*eoe((g-beat)/.2),cl(p*2),s,1.5*math.sin(g*3+k))
    LY.note('card','Tetangga / Teman lama',(80,700,866,1100),g)
SCN=[s0,s1,s2,s3,s4,s5,s6,s7,s8,s9,s10,s11,s12,s13,s14]
def play(g,i): im=card_scene(g,i,LABEL[i]); SCN[i](im,g,BND[i],hi(i)); return im
SC4=[lambda g,i=i:play(g,i) for i in range(15)]
def cover_art(im): phone_crop(im,sshot('kosong',(540,108,1.05)),472,690,LY.PHONE_S_WIDE,0,0,.05,fade=(1010,1132))
COVER=dict(title=['Bekesah',('kosong?',CARD_CORAL)],label='Ikuti dulu',bg='maroon',art=cover_art,pose='arman_open',cues=LCUES,react=LREACT,t=1.1)
kit(globals(),'scene_main')
