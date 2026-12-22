"""Episode 13 Ajakan Periksa: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py). Run from videos/13_ajakan_periksa/:  python work/scripts/render_video.py frames 3.5 --guides --marks"""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')
# ------------------------------------------------------------------ 13_ajakan_periksa: two voices (SKILL.md "Narasi dua suara")
# Presenter (narrator voice, mamaguf) = Gufron. Lawan bicara = Ibnul, twice: the hook ("arti kate umbut itok dah batol
# ke?") and the objection ("kenape bukan tim SambasKu jak?"). speakers.py split the composed narration (lines 1 and 7).
# No recording of Periksa Kata exists (Tuan, 2026-12-22: "gambar saja"): the app screens are DRAWN below with the exact
# ARB texts (feedContributePeriksaKata, periksaKataAgree/Disagree/SkipSwipeHint, periksaKataHeroSubtitle, dict*Chip)
# and saved to work/drawn/*.png so ui()/tap_at() find every target by OCR, like a recording frame.
# Console numbers (input/*.png, Analitik 2026-12-22) are redrawn sharp with the same figures (the screenshots are 180 to
# 700 px wide, and the stats one shows the admin's name: never on screen).
CTA_T=76.35                      # iris reveal of the closing card (the pause before "Yuk, bantu verifikasi")
SUN={16,17}
PIP={9,10,11}                    # drawn app scenes: big phone, the presenter becomes the circle
HOLD=[(28.32,28.62)]             # still beat before "INAMA SYUDUDU!"
MUSIC_DIP=[(23.8,25.4),(28.3,29.4),(63.2,64.6),(72.9,75.1)]   # "baru seribu dua ratusan", INAMA, "baru 38", the crowd's BETULLL!
SFX_MAX_PM=38                    # v2: engine cap (scene_main.cap_cues) keeps the mix inside 25-40 cues/min
DUO=[(-0.5,4.15),(25.3,28.45)]   # Ibnul on screen from frame 0 (hook) and for the objection
POPOUT=[(41.85,42.95)]           # Gufron steps out of the circle when "Sudah pas" is tapped
READ=[(39.1,40.3),(42.6,43.7),(46.4,47.6)]   # the phone holds still: reading the meaning, the typo, the swipe
# presenter (Gufron): listens to Ibnul (arms, flip) in the DUO windows; numbers = open (calm); point = at the viewer
# or the screen; think = a question ("Dan umbut?", the closing question)
CUES=mk_cues([(0.0,'gufron_arms',1),(4.28,'gufron_point',0),(8.7,'gufron_open',0),(15.26,'gufron_point',0),
    (17.23,'gufron_open',0),(23.85,'gufron_arms',0),(25.4,'gufron_arms',1),(28.66,'gufron_point',0),(30.41,'gufron_open',0),
    (33.36,'gufron_point',0),(35.24,'gufron_open',0),(36.83,'gufron_point',0),(39.06,'gufron_open',0),(41.02,'gufron_point',0),
    (45.57,'gufron_open',0),(48.76,'gufron_open',0),(51.29,'gufron_point',0),(54.91,'gufron_think',0),(56.15,'gufron_point',0),
    (61.22,'gufron_open',0),(63.38,'gufron_arms',0),(65.2,'gufron_point',0),(67.9,'gufron_open',0),(72.02,'gufron_point',0),
    (75.13,'gufron_arms',0),(76.61,'gufron_open',0),(80.41,'gufron_think',0),(83.02,'gufron_point',0)])
# Ibnul: curious in the hook (think, then points at the card), skeptical on the objection (think + confused)
LCUES=mk_cues([(0.0,'ibnul_think',1),(1.6,'ibnul_point',1),(25.3,'ibnul_think',1)])
REACT=[(4.35,'sparkle'),(24.1,'sad'),(28.66,'shock'),(33.6,'jump'),(41.9,'sparkle'),(52.0,'sparkle'),(56.9,'jump'),(63.5,'shock'),
       (65.3,'jump'),(73.45,'laugh'),(75.2,'jump')]
LREACT=[(0.2,'confused'),(26.0,'confused')]
PUNCH=[(4.9,0.04),(15.5,0.04),(24.1,0.035),(41.9,0.035),(56.9,0.045),(63.4,0.04)]   # >= 6 s apart
VIDS={}

# ------------------------------------------------------------------ 13: drawn app screens (dark theme, 768 x 1696 source = 2x a 384 x 848 phone frame)
DW,DH=768,1696
A_BG=(9,9,11); A_CARD=(24,24,27); A_LINE=(44,44,48); A_FG=(250,250,250); A_MUT=(161,161,170)
A_OK=(34,197,94); A_NO=(239,68,68)
DRAWN=SP+'drawn/'
def _ico(d,kind,cx,cy,u,col,w=5):
    """small line icons in the Lucide style of the app chips (vector, never a glyph: SKILL 'Ikon vektor')"""
    if kind=='search':
        d.ellipse((cx-u*0.62,cy-u*0.62,cx+u*0.38,cy+u*0.38),outline=col,width=w); d.line((cx+u*0.28,cy+u*0.28,cx+u*0.8,cy+u*0.8),fill=col,width=w)
    elif kind=='plus':
        d.line((cx-u*0.7,cy,cx+u*0.7,cy),fill=col,width=w); d.line((cx,cy-u*0.7,cx,cy+u*0.7),fill=col,width=w)
    elif kind=='chat':
        d.rounded_rectangle((cx-u*0.8,cy-u*0.7,cx+u*0.4,cy+u*0.2),radius=int(u*0.2),outline=col,width=w)
        d.rounded_rectangle((cx-u*0.3,cy-u*0.2,cx+u*0.85,cy+u*0.7),radius=int(u*0.2),outline=col,width=w)
    elif kind=='searchx':
        _ico(d,'search',cx,cy,u,col,w); d.line((cx-u*0.42,cy-u*0.32,cx+u*0.18,cy+u*0.08),fill=col,width=w-1); d.line((cx+u*0.18,cy-u*0.32,cx-u*0.42,cy+u*0.08),fill=col,width=w-1)
    elif kind=='clipcheck':
        d.rounded_rectangle((cx-u*0.65,cy-u*0.7,cx+u*0.65,cy+u*0.85),radius=int(u*0.18),outline=col,width=w)
        d.rounded_rectangle((cx-u*0.32,cy-u*0.9,cx+u*0.32,cy-u*0.55),radius=int(u*0.1),fill=col)
        d.line((cx-u*0.35,cy+u*0.12,cx-u*0.08,cy+u*0.4,cx+u*0.38,cy-u*0.18),fill=col,width=w,joint='curve')
    elif kind=='scroll':
        d.rounded_rectangle((cx-u*0.55,cy-u*0.8,cx+u*0.65,cy+u*0.8),radius=int(u*0.2),outline=col,width=w)
        for k in (-0.35,0.0,0.35): d.line((cx-u*0.25,cy+u*k,cx+u*0.35,cy+u*k),fill=col,width=w-1)
    elif kind in ('up','down'):
        s=-1 if kind=='up' else 1; tip=cy+s*u*0.85; base=cy+s*u*0.05
        d.polygon([(cx,tip),(cx-u*0.75,base),(cx+u*0.75,base)],outline=col,width=w)
        d.line((cx-u*0.3,base,cx-u*0.3,cy-s*u*0.8,cx+u*0.3,cy-s*u*0.8,cx+u*0.3,base),fill=col,width=w,joint='curve')
    elif kind=='left':
        d.line((cx+u*0.6,cy,cx-u*0.6,cy),fill=col,width=w); d.line((cx-u*0.6,cy,cx-u*0.15,cy-u*0.45),fill=col,width=w); d.line((cx-u*0.6,cy,cx-u*0.15,cy+u*0.45),fill=col,width=w)
    elif kind=='back':
        d.line((cx+u*0.25,cy-u*0.5,cx-u*0.25,cy,cx+u*0.25,cy+u*0.5),fill=col,width=w,joint='curve')
    elif kind=='chev':
        d.line((cx-u*0.2,cy-u*0.4,cx+u*0.2,cy,cx-u*0.2,cy+u*0.4),fill=col,width=w,joint='curve')
    elif kind=='info':
        d.ellipse((cx-u*0.7,cy-u*0.7,cx+u*0.7,cy+u*0.7),outline=col,width=w); d.line((cx,cy-u*0.05,cx,cy+u*0.38),fill=col,width=w); d.ellipse((cx-w*0.6,cy-u*0.38-w*0.6,cx+w*0.6,cy-u*0.38+w*0.6),fill=col)
CHIPS=[('search','Cari','Kata'),('plus','Tambah','Kata'),('chat','Ruang','Diskusi'),('searchx','Dicari','warga'),
       ('clipcheck','Periksa','kata'),('scroll','Tutur','Adat')]
def home_img():
    """Home: wordmark, search field (dictSearchHint), the action chips row (ActionChipsRow) and the start of the feed"""
    im=Image.new('RGB',(DW,DH),A_BG); d=ImageDraw.Draw(im)
    d.text((40,120),'SambasKu',font=font(46,'Bold'),fill=A_FG,anchor='lm')
    d.rounded_rectangle((40,190,DW-40,280),radius=24,fill=A_CARD,outline=A_LINE,width=2)
    _ico(d,'search',90,235,22,A_MUT,4); d.text((128,235),'Cari kata Sambas...',font=font(30,'Regular'),fill=A_MUT,anchor='lm')
    for i,(k,l1,l2) in enumerate(CHIPS):
        cx=40+58+i*118
        d.rounded_rectangle((cx-48,320,cx+48,416),radius=26,fill=A_CARD,outline=A_LINE,width=2); _ico(d,k,cx,368,26,A_FG,4)
        d.text((cx,446),l1,font=font(23,'Medium'),fill=A_FG,anchor='mm'); d.text((cx,474),l2,font=font(23,'Medium'),fill=A_FG,anchor='mm')
    d.text((40,560),'Kata hari ini',font=font(30,'Bold'),fill=A_FG,anchor='lm')
    d.rounded_rectangle((40,600,DW-40,830),radius=28,fill=A_CARD,outline=A_LINE,width=2)
    d.text((80,670),'sunsong',font=font(52,'Bold'),fill=A_FG,anchor='lm'); d.text((80,740),'uang kembalian',font=font(30,'Regular'),fill=A_MUT,anchor='lm')
    d.text((40,900),'Aktivitas warga',font=font(30,'Bold'),fill=A_FG,anchor='lm')
    for j in range(4):
        y=950+j*150; d.rounded_rectangle((40,y,DW-40,y+128),radius=24,fill=A_CARD)
        d.ellipse((70,y+30,138,y+98),fill=A_LINE); d.rounded_rectangle((160,y+38,520-j*40,y+58),radius=10,fill=A_LINE); d.rounded_rectangle((160,y+74,640-j*30,y+90),radius=8,fill=(34,34,38))
    return im
CARD_BOX=(40,260,DW-40,830)      # the deck card (compact: card + buttons + hint fit the visible part of the big phone)
BTN_NO=(40,856,DW//2-8,1000); BTN_OK=(DW//2+8,856,DW-40,1000)
V_DECK=(DW/2,330,1.0)            # phone view on the deck: lemma, meaning, buttons and hint all above the fade
def deck_base(press=None,pa_=0.0):
    """Periksa kata page without its card: header (title + periksaKataHeroSubtitle), the vote split panel, swipe hint.
    press='ok'|'no' with strength pa_ = the tapped button lights up"""
    im=Image.new('RGB',(DW,DH),A_BG); d=ImageDraw.Draw(im)
    _ico(d,'back',60,110,30,A_FG,5); d.text((110,110),'Periksa kata',font=font(40,'Bold'),fill=A_FG,anchor='lm'); _ico(d,'info',DW-70,110,24,A_FG,4)
    d.text((40,200),'Bantu pastikan makna di kamus sudah tepat.',font=font(27,'Regular'),fill=A_MUT,anchor='lm')
    for box,col,ic,txt,key in ((BTN_NO,A_NO,'down','Perlu dicek ulang','no'),(BTN_OK,A_OK,'up','Sudah pas','ok')):
        k=0.16+(0.8*pa_ if press==key else 0.0)
        bg=tuple(int(A_BG[i]*(1-k)+col[i]*k) for i in range(3)); fg=A_FG if press==key and pa_>0.5 else col
        d.rounded_rectangle(box,radius=26,fill=bg)
        cx=(box[0]+box[2])//2; _ico(d,ic,cx,box[1]+56,26,fg,5); d.text((cx,box[1]+108),txt,font=font(30,'Bold'),fill=fg,anchor='mm')
    _ico(d,'left',DW//2-170,1050,18,A_MUT,4); d.text((DW//2+14,1050),'Geser kiri untuk lewati',font=font(26,'Medium'),fill=A_MUT,anchor='mm')
    return im
def card_img(lemma,sense,cls,nth=None):
    """VoteDeckMeaningFace: 'Makna ke-N dari M', lemma (bold, xl), the meaning (muted), the word class chip"""
    w,h=CARD_BOX[2]-CARD_BOX[0],CARD_BOX[3]-CARD_BOX[1]
    L=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.rounded_rectangle((0,0,w-1,h-1),radius=36,fill=A_CARD+(255,),outline=A_LINE+(255,),width=2)
    y=h//2-90
    if nth: d.text((w//2,y-90),nth,font=font(24,'Bold'),fill=A_MUT,anchor='mm')
    d.text((w//2,y),lemma,font=font(72,'Bold'),fill=A_FG,anchor='mm')
    d.text((w//2,y+100),sense,font=_fit(sense,36,w-90,'Regular'),fill=A_MUT,anchor='mm')
    f=font(26,'Medium'); tw=f.getlength(cls)+48
    d.rounded_rectangle((w//2-tw/2,y+170,w//2+tw/2,y+222),radius=26,outline=A_LINE,width=2); d.text((w//2,y+196),cls,font=f,fill=A_FG,anchor='mm')
    return L
# deck cards: meanings from the source dictionaries in csv/ (sunsong: misterpangalayo/pensine "kembalian", 007 "Uang
# kembalian"; besiak: 007 OCR "Pengobatan kragisional" = a real typo, the reason to tap Perlu dicek ulang; gondol: 006
# "gundul, botak"; umbut: 003 "bagian ujung kelapa yg bisa dimakan")
DECK={'sunsong':('sunsong','uang kembalian','kata benda',None),
      'besiak':('besiak','Pengobatan kragisional','kata kerja','Makna ke-1 dari 2'),
      'gondol':('gondol','gundul, tidak berambut','kata sifat','Makna ke-1 dari 3'),
      'umbut':('umbut','bagian ujung kelapa yang bisa dimakan','kata benda',None)}
_CI={}
def card_of(k):
    if k not in _CI: _CI[k]=card_img(*DECK[k])
    return _CI[k]
def deck_static(k):
    im=deck_base(); c=card_of(k); im.paste(c,CARD_BOX[:2],c); return im
os.makedirs(DRAWN,exist_ok=True)
for _n,_f in [('home',home_img)]+[('deck_'+k,(lambda k=k: deck_static(k))) for k in DECK]:
    if not os.path.exists(DRAWN+_n+'.png'): _f().save(DRAWN+_n+'.png')
D_HOME=DRAWN+'home.png'; D=lambda k: DRAWN+'deck_%s.png'%k
_HI=None
def home_src():
    global _HI
    if _HI is None: _HI=Image.open(D_HOME).convert('RGB')
    return _HI
def deck_live(g,seq):
    """the deck at time g. seq = [(card key, t_in, t_out, exit, press_t)]: exit 'ok' (flies up-right after Sudah pas),
    'no' (drops down-left after Perlu dicek ulang), 'skip' (dragged left by the finger); press_t lights the button"""
    cur=[s for s in seq if s[1]-0.01<=g<s[2]+0.45]
    press=None; pa_=0.0
    for k,ti,to,ex,pt in seq:
        if pt is not None and pt<=g<pt+0.5: press=ex; pa_=math.sin(math.pi*cl((g-pt)/0.5))
    im=deck_base(press,pa_)
    for k,ti,to,ex,pt in cur:
        c=card_of(k); u=eoe((g-ti)/0.3); v=cl((g-to)/0.4) if g>=to else 0.0
        if ex=='ok': dx,dy,rot=v*900,-v*260,-v*14
        elif ex=='no': dx,dy,rot=-v*500,v*700,v*10
        else: dx,dy,rot=-eio3(v)*1000,v*60,v*16
        s=0.94+0.06*u
        cc=c.resize((int(c.width*s),int(c.height*s)),Image.BICUBIC).rotate(rot,expand=True,resample=Image.BICUBIC)
        a=cc.getchannel('A').point(lambda p_,al=cl(u*2)*(1-v*0.6): int(p_*al)); cc.putalpha(a)
        cx=(CARD_BOX[0]+CARD_BOX[2])/2+dx; cy=(CARD_BOX[1]+CARD_BOX[3])/2+dy+(1-u)*40
        im.paste(cc,(int(cx-cc.width/2),int(cy-cc.height/2)),cc)
    return im
def dscreen(img,hls=(),taps=(),g=0.0,src=None,view=None):
    """drawn screen on the phone, full width; src (the saved file) carries the marks' source image for --marks"""
    sc=screen4(img,view or (DW/2,0,1.0),hls,taps,g)
    if src is not None: x0,y0,k,_=sc.info['src_map']; sc.info['src_map']=(x0,y0,k,Image.open(src).convert('RGB'))
    return sc
K_SC=SW/DW                        # source px -> screen px on the drawn screens

# ------------------------------------------------------------------ 13: canvas pieces (data cards, queue grid, word card)
def wcard(im,g,t0,lemma,sense,cx,cy,w=520,h=300,rot=0.0,mode='q',t_ans=None):
    """word card on the canvas (hook + answer): lemma, meaning line, a pulsing yellow '?' (mode q) that becomes a
    green check at t_ans"""
    if g<t0: return
    p=eb((g-t0)/0.55); L=glass(w,h,34).copy(); d=ImageDraw.Draw(L)
    d.text((w//2,h//2-40),lemma,font=font(78,'Bold'),fill=WHITE,anchor='mm')
    d.text((w//2,h//2+50),sense,font=_fit(sense,32,w-60,'Medium'),fill=SOFT,anchor='mm')
    L=L.rotate(rot*(1-cl(p))+rot*0.15+2.5*math.sin(g*1.9),expand=True,resample=Image.BICUBIC)   # keeps swaying (anti-diam)
    cy=cy+int(10*math.sin(g*2.3))
    sc=0.6+0.4*cl(p); L=L.resize((max(1,int(L.width*sc)),max(1,int(L.height*sc))),Image.BICUBIC)
    LY.note('card',lemma,(cx-w//2,cy-h//2,cx+w//2,cy+h//2),g)
    pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2),cl(p*2))
    bx,by=cx+int(w*0.42),cy-int(h*0.5)
    if t_ans is not None and g>=t_ans:
        q=eb((g-t_ans)/0.45); r=int(46*min(1.15,q)); d=ImageDraw.Draw(im)
        d.ellipse((bx-r,by-r,bx+r,by+r),fill=GREEN); glyph(d,'check',bx,by,int(28*min(1,q)),WHITE,GREEN)
    elif mode=='q': qbubble(im,bx,by,g,t0+0.3,44)
def statcard(im,g,t0,title,val,cx,y,w=560,h=230,col=WHITE,sub=None,dur=1.0):
    """Analitik card redrawn sharp: small title, the number rolling up, an optional line under it"""
    if g<t0: return
    if 0<=g-t0<0.6: cue(t0,'pop')
    p=eb((g-t0)/0.5); L=glass(w,h,30).copy(); d=ImageDraw.Draw(L)
    d.text((40,46),title,font=font(30,'Medium'),fill=SOFT,anchor='lm')
    v=int(round(val*eoe((g-t0-0.15)/dur))); d.text((40,128),f'{v:,}'.replace(',','.'),font=font(96,'Bold'),fill=col,anchor='lm')
    if sub: d.text((40,h-40),sub,font=font(26,'Medium'),fill=SOFT,anchor='lm')
    LY.note('card',title,(cx-w//2,y,cx+w//2,y+h),g)
    pa_sh(im,L,int(cx-w/2),int(y+(1-cl(p))*160),cl(p*2))
GCOLS,GROWS,GP=24,16,26          # queue grid: one cell = 10 makna (3.662 -> 366 cells)
GX0=540-GCOLS*GP//2; GY0=716
def qgrid(im,g,n,t_in,on=(),fade=1.0,ripple=None,shimmer=None,keep=None):
    """the queue as cells (grey). on = [(t, count, colour[, dur])] lights the first `count` cells in that colour from t
    (row by row, dur s, default 0.9), ripple=(t, colour) spreads green from the centre cell, shimmer=(t0, t1) runs a
    soft light band across the grey cells (the queue waiting, so a long hold never freezes), keep=(t, n) dims every
    cell but the first n from t (the few that made it)"""
    d=ImageDraw.Draw(im,'RGBA'); cxg,cyg=GCOLS/2,GROWS/2
    for i in range(n):
        r,c=divmod(i,GCOLS); ti=t_in+i*0.0025
        if g<ti: break
        a=cl((g-ti)/0.2)*fade; col=(70,84,128)
        lit=False
        for o in on:
            t,cnt,cc=o[:3]; du=o[3] if len(o)>3 else 0.9
            if i<cnt and g>=t+i/max(1,cnt)*du: col=cc; lit=True
        if shimmer and not lit and shimmer[0]<=g<shimmer[1]:
            w_=math.exp(-((c+r*0.6-((g-shimmer[0])*14)%(GCOLS+GROWS*0.6+12)+6)/3.0)**2)
            col=tuple(int(col[j]+(150-col[j])*0.55*w_) for j in range(3))
        if keep and g>=keep[0] and i>=keep[1]: a*=1-0.65*cl((g-keep[0])/0.5)
        if ripple and g>=ripple[0]+math.hypot(c-cxg,r-cyg)*0.07: col=ripple[1]
        x=GX0+c*GP; y=GY0+r*GP
        d.rounded_rectangle((x,y,x+GP-6,y+GP-6),radius=5,fill=col+(int(255*a),))
    LY.note('grid','antrean',(GX0,GY0,GX0+GCOLS*GP,GY0+GROWS*GP),g)
def bar_split(im,g,t0,frac,t_split,y=780,x0=150,x1=930):
    """total bar that fills, then splits: green = frac (verified), grey = the rest"""
    if g<t0: return
    d=ImageDraw.Draw(im,'RGBA'); u=eoe((g-t0)/0.6); xe=x0+(x1-x0)*u
    d.rounded_rectangle((x0,y,xe,y+56),radius=28,fill=(70,84,128,255))
    if g>=t_split:
        v=eoe((g-t_split)/0.8); xg=x0+(x1-x0)*frac*v
        d.rounded_rectangle((x0,y,max(x0+56,xg),y+56),radius=28,fill=GREEN+(255,))
    LY.note('bar','kata',(x0,y,x1,y+56),g)
LATEST=['Sunsong',"Tebajju'k",'Besiak','Kalingsame','Gondol','ratong','Lupak-lapek','Nyunyut','Umbut']   # input/latest_verif.png
def latest_list(im,g,t0,hits):
    """'Terbaru diverifikasi warga' (console list, input/latest_verif.png) redrawn: hits = [(t, lemma)] light up"""
    if g<t0: return
    if g>=t0: cue(t0,'paper')
    w,rh=600,48; h=96+rh*len(LATEST); x=540-w//2; y=560; p=eb((g-t0)/0.55)
    L=glass(w,h,30).copy(); d=ImageDraw.Draw(L)
    d.text((36,52),'Terbaru diverifikasi warga',font=font(32,'Bold'),fill=WHITE,anchor='lm')
    for j,lm in enumerate(LATEST):
        yy=96+j*rh; hit=[t for t,h_ in hits if h_==lm and g>=t]
        if hit:
            a=eoe((g-hit[0])/0.3); d.rounded_rectangle((14,yy+3,w-14,yy+rh-3),radius=14,fill=(46,170,96,int(70+120*a)))
            r=15; cx_,cy_=w-46,yy+rh//2; d.ellipse((cx_-r,cy_-r,cx_+r,cy_+r),fill=GREEN); glyph(d,'check',cx_,cy_,10,WHITE,GREEN)
        d.line((24,yy,w-24,yy),fill=(96,130,225,80),width=1)
        d.text((40,yy+rh//2),lm,font=font(30,'Bold' if hit else 'Medium'),fill=WHITE if hit else (150,190,255),anchor='lm')
    LY.note('card','terbaru',(x,y,x+w,y+h),g)
    pa_sh(im,L,x,int(y+(1-cl(p))*200),cl(p*2))
VOTER=['baim','santri','arman','napi','ibnul']
def vote_meter(im,g,t_votes,t_rej,cx=540,y=560):
    """voting rule (periksaKataGuideRule*): a meaning card with its net score; five voters +1 each -> +5 =
    Terverifikasi otomatis; then the same card swings to -5 = Ditolak otomatis"""
    w,h=640,310; L=glass(w,h,34).copy(); d=ImageDraw.Draw(L)
    d.text((w//2,70),'lestari',font=font(64,'Bold'),fill=WHITE,anchor='mm')
    d.text((w//2,128),'tetap terjaga dan bisa bertahan lama',font=font(28,'Medium'),fill=SOFT,anchor='mm')
    n=sum(1 for t in t_votes if g>=t); rej=g>=t_rej; net=-min(5,int((g-t_rej)/0.09)+1) if rej else n
    col=GREEN if net>=5 else RED2 if net<=-5 else (WHITE if not rej else RED2)
    txt=('+%d'%net) if net>0 else ('%d'%net if net<0 else '0')
    d.text((w//2,212),txt,font=font(84,'Bold'),fill=col,anchor='mm')
    d.text((w//2,276),'%d pemilih'%(5 if rej else n),font=font(26,'Medium'),fill=SOFT,anchor='mm')
    LY.note('card','lestari',(cx-w//2,y,cx+w//2,y+h),g)
    pa_sh(im,L,cx-w//2,y,1.0)
    for i,t in enumerate(t_votes):              # the five voters hop in under the card, +1 each
        if g<t: continue
        u=eb((g-t)/0.4); x=cx-2*120+i*120; yy=y+h+64
        disc(im,x,int(yy+(1-cl(u))*40),42,g,t,'person',col=WHITE,ring=GREEN if not rej else RED2,bob=False)
        if g<t+0.6: htxt(im,'+1',x,yy-80-int(30*cl((g-t)/0.6)),34,g,t,col=GREEN)
    if not rej and n>=5: ychip(im,'Terverifikasi otomatis',540,y+h+180,g,t_votes[-1]+0.25,46,GREEN,WHITE)
    if rej and g>=t_rej+0.5: ychip(im,'Ditolak otomatis',540,y+h+180,g,t_rej+0.5,46,RED2,WHITE)

# ------------------------------------------------------------------ S0  0 - 4.13  hook: Ibnul "arti kate umbut itok dah batol ke?" (card spins in from frame 0)
def hook_card(im,g,t0): wcard(im,g,max(t0,-0.2) if t0<0.5 else t0,'umbut','artinya sudah betul?',620,670,w=480,h=280,rot=-12)
def S0(g):
    im=bg4(g,'navy')
    htxt(im,'Umbut?',540,HY,66,g,-0.6)
    hook_card(im,g,-0.4)
    say(im,'Wak, arti kate umbut di SambasKu itok dah batol ke?',g,-0.45,3.9,w=560)
    return im
# ------------------------------------------------------------------ S1  4.13 - 8.52  "Pertanyaan bagus! Jawabannya ada di tangan kamu." (open loop)
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    htxt(im,'Pertanyaan bagus!',540,HY,60,g,ts+0.15) if g<6.28 else htxt(im,'Di tangan kamu',540,HY,62,g,6.28)
    k=eio3((g-6.0)/0.8); wcard(im,g,-9,'umbut','artinya sudah betul?',int(620-100*k),int(670-20*k),w=480,h=280,rot=-12)
    if g>=6.6: ychip(im,'jawabannya: kamu',540,CY,g,6.6,52)
    teaser(im,'jawaban soal umbut ada di video ini',g,5.0,8.4)
    return im
# ------------------------------------------------------------------ S2  8.52 - 13.36  "kamus SambasKu sudah punya hampir enam ribu kata"
def S2(g):
    ts=BND[2]; im=bg4(g,'navy')
    htxt(im,'Kamus SambasKu',540,HY,62,g,ts+0.15)
    statcard(im,g,wt('kamu',10)-0.1,'Kata',5834,540,560,sub='hampir enam ribu kata',dur=1.6)
    for i in range(int(cl((g-ts-0.6)/1.6)*12)):              # word cards pile up from the start: the dictionary grows
        x=230+(i%6)*124; y=880+(i//6)*72; disc(im,x,y,30,g,ts+0.6+i*0.13,'book',col=WHITE,ring=YEL)
    return im
# ------------------------------------------------------------------ S3  13.36 - 17.0  "Yang sudah terverifikasi? Baru dua ribu delapan ratusan."
def S3(g):
    ts=BND[3]; im=bg4(g,'navy')
    htxt(im,'Terverifikasi?',540,HY,62,g,ts+0.15)
    statcard(im,g,-9,'Kata',5834,540,520,w=560,h=190)
    bar_split(im,g,ts+0.1,2883/5834,wt('baru',15))
    if g>=wt('baru',15): counter(im,2883,345,880,92,g,wt('baru',15),1.0,col=GREEN)
    if g>=wt('baru',15)+0.3: label(im,'terverifikasi',345,1010,g,wt('baru',15)+0.3,'c',30,GREEN,WHITE)
    if g>=16.0: label(im,'sisanya belum',735,900,g,16.0,'c',30,(70,84,128),WHITE)
    return im
# ------------------------------------------------------------------ S4  17.0 - 20.81  "tiga ribu enam ratus lebih makna antre menunggu dicek"
def S4(g):
    ts=BND[4]; im=bg4(g,'navy')
    htxt(im,'Antre menunggu dicek',540,HY,58,g,ts+0.15)
    counter(im,3662,540,470,110,g,wt('masih',17),1.2)
    if g>=wt('makna',18): ychip(im,'makna antre',540,650,g,wt('makna',18),46,WHITE,INK)
    qgrid(im,g,366,ts+0.3,shimmer=(ts+1.3,BND[5]+0.5))
    return im
# ------------------------------------------------------------------ S5  20.81 - 25.41  "Yang pernah dapat satu vote saja, baru seribu dua ratusan."
def S5(g):
    ts=BND[5]; im=bg4(g,'navy')
    htxt(im,'Pernah dapat vote?',540,HY,60,g,ts+0.15)
    t1=wt('baru',23); tv=wt('vote',22)            # votes trickle in from "vote" and land on "seribu dua ratusan"
    if g<tv: label(im,'dari 3.662 antre',540,515,g,ts+0.2,'c',40,(70,84,128),WHITE)
    else: counter(im,1286,540,470,110,g,tv,t1+0.35-tv,col=YEL)
    qgrid(im,g,366,-9,on=[(tv,129,YEL,t1+0.35-tv)],shimmer=(-9,tv))
    if g>=t1+0.35: ychip(im,'sekitar sepertiganya',540,650,g,t1+0.35,46)
    if g>=t1+0.9: sticker(im,'belum disentuh',740,1040,g,t1+0.9,-6,(70,84,128),WHITE,40)
    return im
# ------------------------------------------------------------------ S6  25.41 - 28.52  Ibnul: "Kenape bukan tim SambasKu jak yang merikse, Wak?"
def S6(g):
    ts=BND[6]; im=bg4(g,'navy')
    htxt(im,'Tim SambasKu saja?',540,HY,58,g,ts+0.1)
    qgrid(im,g,366,-9,on=[(-9,129,YEL)],fade=0.45)
    disc(im,780,560,64,g,ts+0.4,'person',col=WHITE,ring=YEL)
    if g>=ts+0.4: label(im,'tim',780,660,g,ts+0.6,'c',28)
    if g>=26.3: qbubble(im,900,500,g,26.3,46)
    say(im,'Kenape bukan tim SambasKu jak yang merikse, Wak?',g,25.45,28.4,w=540)
    return im
# ------------------------------------------------------------------ S7  28.52 - 30.22  INAMA SYUDUDU! (crowd: oooh)
def S7(g):
    ts=BND[7]; im=bg4(g,'navy')
    bigchip(im,'INAMA SYUDUDU!',HY+10,g,28.66,78)
    crowd(im,g,[29.7],1000)
    return im
# ------------------------------------------------------------------ S8  30.22 - 35.04  "Arti kata Sambas paling tahu ya penuturnya sendiri. Itu kamu!"
WORDS=[('sunsong',230,560),('besiak',820,600),('gondol',300,760),('ratong',780,780),('umbut',540,520)]
def S8(g):
    ts=BND[8]; im=bg4(g,'navy')
    htxt(im,'Paling tahu: penuturnya',540,HY,56,g,ts+0.1) if g<33.36 else htxt(im,'Itu kamu!',540,HY,70,g,33.36)
    for i,(w_,x,y) in enumerate(WORDS):
        label(im,w_,x,y+int(8*math.sin(g*2+i)),g,wt('penuturnya')-0.4+i*0.14,'c',34,WHITE,INK)
    crowd(im,g,[33.5,33.8],1000)
    if g>=wt('kamu',33.5): bigchip(im,'itu kamu!',900,g,wt('kamu',33.5),70)
    return im
# ------------------------------------------------------------------ S9  35.04 - 38.84  "Caranya gampang. Di Home, ketuk Periksa kata."
T_TAP_HOME=wt('periksa',37)+0.15
def S9(g):
    ts=BND[9]; im=bg4(g,'navy')
    htxt(im,'Caranya gampang',540,HY,60,g,ts+0.15) if g<36.83 else htxt(im,'Di Home',540,HY,64,g,36.83)
    chip=ui(D_HOME,'Periksa',mode='box',pad=60); at=tap_at(D_HOME,'Periksa',mode='text')
    fa=lambda: dscreen(home_src(),[(37.32,38.5,[chip])],[(T_TAP_HOME,at)],g,D_HOME)
    fb=lambda: dscreen(deck_live(g,[('sunsong',38.4,99,'ok',None)]),g=g,view=V_DECK)
    mphone(im,g,ts,vnav(g,38.45,fa,fb,'push',0.32),taps=[T_TAP_HOME])
    if g>=37.32: mark(im,g,37.32,38.4,chip,'arrow','right')
    if g>=37.88: ychip(im,'ketuk Periksa kata',540,CY,g,37.88,50)
    return im
# ------------------------------------------------------------------ S10 38.84 - 45.35  "Baca maknanya. Sudah benar: Sudah pas. Keliru: Perlu dicek ulang."
T_OK=wt('pas',41.5)-0.1; T_NO=wt('perlu',44)+0.1
SEQ10=[('sunsong',38.4,T_OK+0.15,'ok',T_OK),('besiak',T_OK+0.45,T_NO+0.15,'no',T_NO),('gondol',T_NO+0.5,99,'skip',None)]
V_MEAN=(DW/2,250,1.25); V_BTN=(DW/2,560,1.3)   # v2: the camera reads the meaning, then pushes onto the buttons
def fly_card(im,g,t0,k,ex):
    """v2: the voted card leaves the phone onto the canvas (ok: up-right, green ring; no: down-left, red ring)"""
    v=(g-t0)/0.6
    if not 0<=v<1: return
    u=eio3(v); c=card_of(k); w=int(c.width*0.66*(1+0.25*u)); L=c.resize((w,int(c.height*w/c.width)),Image.BICUBIC)
    d=ImageDraw.Draw(L); d.rounded_rectangle((0,0,L.width-1,L.height-1),radius=24,outline=(A_OK if ex=='ok' else A_NO)+(255,),width=8)
    L=L.rotate((-18 if ex=='ok' else 14)*u,expand=True,resample=Image.BICUBIC)
    x=540+(780 if ex=='ok' else -760)*u; y=760+(-300 if ex=='ok' else 260)*u
    pa(im,L,int(x-L.width/2),int(y-L.height/2),1-0.3*u)
def S10(g):
    ts=BND[10]; im=bg4(g,'navy')
    view=vk(g,[(ts,V_DECK),(39.1,V_MEAN),(40.3,V_MEAN),(40.75,V_BTN),(T_OK+0.35,V_BTN),(42.75,V_MEAN),(43.6,V_MEAN),
               (43.95,V_BTN),(T_NO+0.35,V_BTN),(45.2,V_DECK)])
    if g<40.23: htxt(im,'Baca maknanya',540,HY,62,g,ts+0.1)
    elif g<42.67: htxt(im,'Benar? Sudah pas',540,HY,60,g,40.23)
    else: htxt(im,'Keliru? Perlu dicek ulang',540,HY,54,g,42.67)
    sense_ok=ui(D('sunsong'),'kembalian',mode='box',pad=14); sense_no=ui(D('besiak'),'kragisional',mode='box',pad=14)
    b_ok=ui(D('sunsong'),'Sudah pas',pad=40); b_no=ui(D('besiak'),'Perlu dicek ulang',pad=40)
    hls=[(39.1,40.2,[sense_ok]),(40.6,T_OK+0.1,[b_ok]),(42.75,43.9,[sense_no]),(43.6,T_NO+0.1,[b_no])]
    taps=[(T_OK,tap_at(D('sunsong'),'Sudah pas',mode='text')),(T_NO,tap_at(D('besiak'),'Perlu dicek ulang',mode='text'))]
    src=D('sunsong') if g<T_OK+0.3 else D('besiak')
    mphone(im,g,ts,dscreen(deck_live(g,SEQ10),hls,taps,g,src,view),slide=False,taps=[T_OK,T_NO])
    fly_card(im,g,T_OK+0.15,'sunsong','ok'); fly_card(im,g,T_NO+0.15,'besiak','no')
    if 42.8<=g<44.0 and False: loupe(im,Image.open(D('besiak')).convert('RGB'),sense_no,g,42.8,43.95,540,1000,1.6,src='phone')
    if g<42.67:
        chip_seq(im,[(T_OK,'Sudah pas')],540,CY,g,62,[(GREEN,WHITE)])
        if g>=T_OK: burst(im,540,CY,g,T_OK,10,200)
    elif g>=wt('pencet',43): ychip(im,'Perlu dicek ulang',540,CY,g,wt('pencet',43),58,RED2,WHITE)
    return im
# ------------------------------------------------------------------ S11 45.35 - 48.6  "Ragu? Geser kartu ke kiri, lewati saja."
T_SW=wt('geser',46)+0.15
def S11(g):
    ts=BND[11]; im=bg4(g,'navy')
    htxt(im,'Ragu?',540,HY,66,g,ts+0.1) if g<46.35 else htxt(im,'Geser ke kiri',540,HY,62,g,46.35)
    hint=ui(D('gondol'),'Geser kiri untuk lewati',pad=14)
    seq=SEQ10[:2]+[('gondol',SEQ10[2][1],T_SW+0.25,'skip',None),('umbut',T_SW+0.4,99,'ok',None)]
    sc=dscreen(deck_live(g,seq),[(45.6,T_SW,[hint])],(),g,D('gondol'),V_DECK)
    dt=g-T_SW                                    # the finger presses the card, drags it left, lets go
    if -0.55<=dt<1.0:
        x0=(CARD_BOX[0]+CARD_BOX[2])/2+120; y0=(CARD_BOX[1]+CARD_BOX[3])/2+60
        xx=x0-eio3(cl((dt-0.1)/0.45))*560
        finger(sc,xx*K_SC,(y0-V_DECK[1])*K_SC,dt if dt<0 else (0.1 if dt<0.55 else 0.3+(dt-0.55)))
        if g>=T_SW: cue(T_SW,'whoosh',-6)
    mphone(im,g,ts,sc,slide=False)
    if g>=T_SW+0.3: ychip(im,'Lewati',540,CY,g,T_SW+0.3,52,WHITE,INK)
    return im
# ------------------------------------------------------------------ S12 48.6 - 54.75  "+5 dari sedikitnya 5 warga = terverifikasi. Minus lima? Ditolak."
TV=[wt('dapat',48.5)+0.25+k*0.42 for k in range(5)]; T_REJ=wt('minus')
def S12(g):
    ts=BND[12]; im=bg4(g,'navy')
    htxt(im,'Plus lima, lima warga',540,HY,58,g,ts+0.15) if g<T_REJ else htxt(im,'Minus lima',540,HY,64,g,T_REJ)
    vote_meter(im,g,TV,T_REJ)
    return im
# ------------------------------------------------------------------ S13 54.75 - 60.99  "Dan umbut? Baru saja diverifikasi warga, bersama sunsong, besiak, dan gondol." (hook answered)
T_UMB=wt('umbut',55); T_STAMP=wt('diverifikasi',56.5)-0.05; T_LIST=wt('bersama',58)-0.2
def S13(g):
    """v2: the hook's card comes back big, gets the green check + a 'Diverifikasi warga' stamp (the payoff gets its
    own beat), then makes way for the console list (sunsong, besiak, gondol light up)"""
    ts=BND[13]; im=bg4(g,'navy')
    htxt(im,'Dan umbut?',540,HY,64,g,ts+0.1) if g<T_STAMP else htxt(im,'Jawabannya: sudah!',540,HY,58,g,T_STAMP)
    if g<T_LIST+0.4:
        k=eio3((g-T_LIST)/0.4) if g>=T_LIST else 0.0
        L=Image.new('RGBA',(1080,1300),(0,0,0,0))
        wcard(L,g,ts+0.05,'umbut','bagian ujung kelapa yang bisa dimakan',540,690,w=660,h=340,rot=-6,t_ans=T_STAMP)
        if g>=T_STAMP+0.1: sticker(L,'Diverifikasi warga',560,950,g,T_STAMP+0.1,-7,GREEN,WHITE,52,sfx=False)
        if g>=T_STAMP: burst(L,540,690,g,T_STAMP,16,320)
        pa(im,L,0,int(-k*260),1-k)
    if g>=T_LIST:
        latest_list(im,g,T_LIST,[(T_LIST-1,'Umbut'),(wt('sunsong'),'Sunsong'),(wt('besiak'),'Besiak'),(wt('gondol'),'Gondol')])
        chip_seq(im,[(wt('sunsong'),'sunsong'),(wt('besiak'),'besiak'),(wt('gondol'),'gondol')],540,CY,g,50,[(YEL,INK)])
    return im
# ------------------------------------------------------------------ S14 60.99 - 64.97  "Tapi yang lolos lewat voting warga baru 38 makna."
def S14(g):
    """v2: the 3.662 queue is there from the first frame (v1 opened near-empty); on "38" the grid dims to the 4 green
    cells, the counter slams from 3.662 to 38 and a ring pulses round them (the contrast is the point)"""
    ts=BND[14]; im=bg4(g,'navy')
    htxt(im,'Lewat voting warga',540,HY,60,g,ts+0.05)
    t38=wt('38')
    if g<t38: counter(im,3662,540,470,110,g,-9,col=(150,165,205))
    else:
        counter(im,38,540,470,int(110+40*math.sin(math.pi*cl((g-t38)/0.35))),g,t38,0.35,suffix=' makna',col=GREEN)   # slams in, overshoots
    qgrid(im,g,366,-9,on=[(t38,4,GREEN,0.2)],keep=(t38,4),fade=0.8)
    dt=g-t38
    if 0.1<=dt<1.6:
        d=ImageDraw.Draw(im,'RGBA'); cx_,cy_=GX0+2*GP,GY0+GP//2-3; r=30+60*eoe(((dt-0.1)%0.75)/0.75); a=int(255*(1-cl(((dt-0.1)%0.75)/0.75)))
        d.ellipse((cx_-r,cy_-r,cx_+r,cy_+r),outline=YEL+(a,),width=6)
    return im
# ------------------------------------------------------------------ S15 64.97 - 71.78  "Warga Sambas, ayo bantu verifikasi! Satu ketukan dari kamu, satu kata makin bisa dipercaya."
T_RIP=wt('ketukan')+0.1
def S15(g):
    ts=BND[15]; im=bg4(g,'navy')
    htxt(im,'Warga Sambas,',540,HY,62,g,ts+0.1) if g<67.9 else htxt(im,'Satu ketukan',540,HY,64,g,67.9)
    if g<67.9: bigchip(im,'Ayo bantu verifikasi!',560,g,wt('ayo'),68)
    else:
        qgrid(im,g,366,-9,on=[(-9,4,GREEN)],ripple=(T_RIP+0.3,GREEN),fade=0.9)
        cx_,cy_=GX0+GCOLS//2*GP,GY0+GROWS//2*GP; dt=g-T_RIP
        if 0<=dt<0.9:
            d=ImageDraw.Draw(im,'RGBA'); r=18+110*eoe(dt/0.8); a=int(255*(1-cl(dt/0.8)))
            d.ellipse((cx_-r,cy_-r,cx_+r,cy_+r),outline=YEL+(a,),width=7); cue(T_RIP,'tap')
        if g>=wt('kata',69.4): ychip(im,'makin bisa dipercaya',540,650,g,wt('kata',69.4),48,GREEN,WHITE)
    return im
# ------------------------------------------------------------------ S16 71.78 - 74.95  BETUL APA BETUL? -> crowd: BETULLL!
BETUL_T=73.45                     # crowd answer: the narration leaves 2.1 s after "BETUL?"
def S16(g):
    ts=BND[16]; im=bg4(g,'sun')
    htxt(im,'Kamus kita, kita jaga',540,HY,56,g,ts+0.1)
    betul(im,g,wt('betul',71.5),BETUL_T)
    return im
# ------------------------------------------------------------------ S17 74.95 - end  KEPROK ATUH! -> CTA + ajakan berkomentar (loops to the umbut card)
CTA=dict(screen=lambda: screen4(deck_static('umbut'),V_DECK),confetti_t=wt('keprok'),title='Bantu verifikasi kamus',title_t=wt('bantu',76.5),
         chip='Sambas, bersama SambasKu',chip_t=wt('bersama',78),comment=(wt('kata',80),wt('tulis',82.5),'Kata Sambas apa yang','mau kamu periksa?'),
         loop=dict(draw=hook_card))
def S17(g): return keprok(g,BND[17],wt('keprok'))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14,S15,S16,S17]

TRANS={1:'zoom',2:'sweep',3:'match',4:'stack',5:'cut',6:'whip',7:'glitch',8:'sweep',9:'zoom',10:'match',11:'cut',12:'whip',
       13:'sweep',14:'dip',15:'zoom',16:'cut',17:'stack'}
SFX=[
    *[[wt('masih',17)+0.3*k,'tick',-2] for k in range(1,3)],   # 3.662 rolls up
    [24.3,'crickets',-8],                                 # "baru seribu dua ratusan": the grey cells stay untouched
    [28.66,'chime',0],                                    # "INAMA SYUDUDU!"
    [29.7,'crowd_ooh',0],                                 # penonton: Ooooh!
    [33.5,'warm',0],                                      # "Itu kamu!"
    [41.95,'success',0],                                  # Sudah pas
    *[[t,'tick',0] for t in TV],                          # +1 .. +5
    [TV[-1]+0.25,'chime',-3],                             # Terverifikasi otomatis
    [T_REJ+0.5,'thump',-2],                                # Ditolak otomatis
    [T_STAMP,'impact',-4],                                # umbut: the stamp lands (the hook answered)
    [T_STAMP+0.12,'success',-2],
    [wt('38'),'impact',-3],                               # 3.662 -> 38
    [wt('38')+0.4,'crowd_ooh',-3],                        # penonton: ooh (4th crowd moment, limit 5)
    [T_RIP+0.3,'warm',-2],                                # one tap, the cells turn green
    [BETUL_T,'crowd_betul',0],                            # penonton: BETULLL!
    [wt('keprok')-0.05,'claps',0],                        # "KEPROK ATUH!"
    [wt('keprok')+0.2,'crowd_cheer',0],                   # penonton bersorak
    [CTA_T+0.35,'swell',0],                               # CTA iris
]
COVER=dict(title=['Arti kata Sambas','sudah betul?'],chip='Ribuan menunggu kamu',bg='navy',
           screen=lambda: screen4(deck_static('sunsong'),V_DECK),pose='gufron_point',t=7.0)

kit(globals(), 'scene_main')
