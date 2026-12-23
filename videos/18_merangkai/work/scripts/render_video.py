"""Episode 18_merangkai: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/18_merangkai/:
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

# ------------------------------------------------------------------ knobs (defaults in scene_kit.py, bottom)
# Narration = ONE ElevenLabs take with four voices (input/asli/...mp3, 74.1 s) -> input/ElevenLabs_18_jeda.wav
# (+0.8 s after "engklek" for the laugh, +0.7 s after INAMA for the ooh, +0.5 s after KEPROK; BETUL already had 2.4 s).
# asr.json: Whisper digits and mishearings rewritten to the script's words (asr_whisper.json = the original).
# speakers.py: Baim 2, 17, 20, 26; Napi 10; Santri 21 (two short pauses added by hand in pauses.json at 28.65 and
# 72.47: the takes run into each other there). Screens: two screenshots (Eksplorasi, hub Permainan; work/roles.json),
# no recording: the board, paths, flashes, toasts, mode page, timer and result cards are drawn with the ARB text
# (merangkai*) and the board geometry of hex_grid.dart (pointy-top, odd rows shifted); example words are published
# lemmas of the Sambas dictionary dataset (aku, kote, bace, kitak, makan).
BG_GRID='lines'
MOOD={0:'maroon',1:'plum',2:'navy',3:'plum',4:'navy',5:'maroon',6:'plum',7:'teal',8:'navy',9:'maroon',10:'maroon',
      11:'teal',12:'sun',13:'maroon',14:'plum',15:'sun'}   # navy/teal/plum read as one family in comp_audit: max 9/16
# layout codes per scene (audit C): 0 L1 poster, 1 L3, 2 L6, 3 L2, 4 L1, 5 L4, 6 L1, 7 L3, 8 L3 (BETUL), 9 L1,
# 10 L5, 11 L2, 12 L1, 13 L4, 14 L4, 15 L1 (CTA)
CTA_T=69.95                      # iris into the closing card: the pause before "Ayo, rangkai kata Sambas sekarang!"
SUN={12,15}
PIP={2,3,11}
BETUL_T=43.3                     # the crowd answers in the 2.4 s after "BETUL?"
HOLD=[]
MUSIC_DIP=[(31.7,32.85),(42.1,45.4),(52.9,55.05),(68.3,70.1)]   # laugh, BETULLL, INAMA + ooh, KEPROK
SFX_MAX_PM=38
CAP_KEEP=[1.0]                   # the hook line keeps its caption (poster)
DUO=[(-0.5,6.35),(26.45,28.75),(58.1,62.25)]   # Baim (hook), Napi (lompat), Baim then Santri (win, waktu habis)
READ=[(10.2,12.45)]
CROWD_FRONT=[('baim',0),('napi',1),('santri',0),('arman',1)]
CROWD_BACK=[('rino',0),('enggar',1),('ibnul',1)]
CUES=mk_cues([(0.0,'gufron_point',0),(3.8,'gufron_arms',1),(6.5,'gufron_open',0),(9.0,'gufron_point',0),(12.6,'gufron_open',0),
    (14.7,'gufron_point',0),(18.1,'gufron_open',0),(21.0,'gufron_point',0),(24.1,'gufron_think',0),(26.5,'gufron_arms',1),
    (28.7,'gufron_open',0),(32.9,'gufron_point',0),(36.1,'gufron_open',0),(39.3,'gufron_point',0),(42.1,'gufron_open',0),
    (45.5,'gufron_point',0),(50.0,'gufron_arms',1),(53.0,'gufron_point',0),(55.1,'gufron_open',0),(58.2,'gufron_arms',1),
    (62.2,'gufron_point',0),(64.7,'gufron_open',0),(68.4,'gufron_point',0),(70.2,'gufron_open',0)])
LCUES=mk_cues([(0.0,'baim_point',1),(26.4,'napi_point',1),(58.0,'baim_open',1),(60.56,'santri_think',1)])
REACT=[(4.1,'confused'),(8.1,'sparkle'),(21.1,'sparkle'),(28.75,'laugh'),(37.1,'laugh'),(53.05,'shock'),(56.0,'jump'),
       (62.5,'sparkle'),(68.5,'jump')]
LREACT=[(1.0,'sparkle'),(27.0,'laugh'),(58.4,'sparkle'),(61.2,'confused')]
PUNCH=[(1.96,0.04),(8.06,0.035),(15.56,0.03),(21.06,0.035),(31.12,0.045),(37.02,0.03),(47.94,0.035),(55.96,0.04),(63.06,0.03)]   # >= 6 s apart

# ------------------------------------------------------------------ 18: pieces (Merangkai board, drawn after hex_grid.dart / merangkai_hex_board.dart)
HEXG=['KOTESA','BACENG','MKURIL','SOATEK','KITAKL','MAKANU']   # 6 x 6 like the app; words on it: aku, kote, bace, kitak, makan
HF=(60,70,100); HO=(140,152,196); HT=(34,150,154); HG=(52,170,98); HR=(232,88,92); AMB=(245,158,11)   # cell, border, chain (teal), ok, miss, drag line
P_AKU=[(1,1),(2,1),(2,2)]                         # A-K-U: row 1 is odd, so (2,1) and (2,2) both touch (1,1)
P_KOTE=[(0,0),(0,1),(0,2),(0,3)]; P_KITAK=[(4,c) for c in range(5)]; P_MAKAN=[(5,c) for c in range(5)]; P_BACE=[(1,c) for c in range(4)]
P_SOA=[(3,0),(3,1),(3,2)]                         # adjacent, but not a word
P_JUMP=[(4,0),(4,2)]                              # skips (4,1): not adjacent
SQ3=math.sqrt(3)
def bsize(s): return SQ3*s*6.5, s*9.5
def hex_c(r,c,s): w=SQ3*s; return c*w+(w/2 if r%2 else 0)+w/2, r*s*1.5+s
def hex_pt(r,c,cx,cy,s):
    """canvas point of cell (r,c) on a board centred at (cx,cy) with hex radius s"""
    bw,bh=bsize(s); x,y=hex_c(r,c,s); return cx-bw/2+x, cy-bh/2+y
def board(im,cx,cy,s,g,grid=HEXG,st=None,path=(),pu=1.0,pcol=AMB,build=None,fall=None,empty=(),al=1.0,jump=False,glow=0.0,note=True):
    """the Merangkai board: st={(r,c): 's' chain | 'g' ok | 'r' miss}; path drawn to fraction pu (drag line);
    build = time the cells pop in from the centre outward (honeycomb); fall={(r,c): (row_from, t0, letter)} letters
    that drop into their cell (longsor); empty = cells without a letter; jump = the path line arcs (skipped hex);
    glow = 0..1 golden rim on every cell (the 'sarang lebah' moment)"""
    if al<=0.01: return
    S2=2; bw,bh=bsize(s); P=int(s*0.6)
    L=Image.new('RGBA',(int((bw+2*P)*S2),int((bh+2*P)*S2)),(0,0,0,0)); d=ImageDraw.Draw(L)
    def C(r,c): x,y=hex_c(r,c,s); return (x+P)*S2,(y+P)*S2
    ss=s*S2*0.93; st=st or {}
    for r in range(6):
        for c in range(6):
            k=1.0
            if build is not None:
                k=eb((g-build-math.hypot(r-2.5,c-2.5)*0.075)/0.35)
                if k<=0: continue
            x,y=C(r,c); rr=ss*cl(k,0,1.12); stt=st.get((r,c),'n')
            fill={'n':HF,'s':HT,'g':HG,'r':HR}[stt]
            out=HO if stt=='n' else tuple(min(255,v+60) for v in fill)
            if glow>0 and stt=='n': out=tuple(int(o+(y_-o)*glow) for o,y_ in zip(out,YEL))
            pts=[(x+rr*math.cos(math.radians(60*i-30)),y+rr*math.sin(math.radians(60*i-30))) for i in range(6)]
            d.polygon(pts,fill=fill+(255,),outline=out+(255,),width=max(3,int(s*0.07*S2)))
    if path and pu>0:
        pts=[C(r,c) for r,c in path]; n=len(pts)-1
        if jump and n==1:                        # a hop over the middle cell: an arc, drawn as far as pu
            (ax,ay),(bx,by)=pts; seg=[]
            for i in range(int(24*pu)+1):
                v=i/24; seg.append((ax+(bx-ax)*v,ay+(by-ay)*v-math.sin(v*math.pi)*s*1.4*S2))
        else:
            u=pu*n; i0=min(int(u),n); seg=pts[:i0+1]
            if i0<n: (ax,ay),(bx,by)=pts[i0],pts[i0+1]; f=u-i0; seg.append((ax+(bx-ax)*f,ay+(by-ay)*f))
        if len(seg)>1:
            d.line(seg,fill=pcol+(80,),width=int(s*0.6*S2),joint='curve')
            d.line(seg,fill=pcol+(240,),width=int(s*0.2*S2),joint='curve')
        for (px,py) in seg[:1]+seg[-1:]:
            rr=s*0.16*S2; d.ellipse((px-rr,py-rr,px+rr,py+rr),fill=pcol+(255,))
    fnt=font(int(s*0.9*S2),'Bold'); fall=fall or {}
    for r in range(6):
        for c in range(6):
            if (r,c) in empty: continue
            if build is not None and g<build+math.hypot(r-2.5,c-2.5)*0.075+0.12: continue
            x,y=C(r,c); ch=grid[r][c]; a=255
            if (r,c) in fall:
                r0,t0,ch=fall[(r,c)]
                if g<t0: continue
                v=eb((g-t0)/0.5); y0=(r0*s*1.5+s+P)*S2; y=y0+(y-y0)*cl(v,0,1.08); a=int(255*cl((g-t0)/0.2))
            d.text((x,y),ch,font=fnt,fill=(250,250,250,a),anchor='mm')
    L=L.resize((int(L.width/S2),int(L.height/S2)),Image.LANCZOS)
    pa(im,L,int(cx-bw/2-P),int(cy-bh/2-P),al)
    if note: LY.note('card','papan',(int(cx-bw/2),int(cy-bh/2),int(cx+bw/2),int(cy+bh/2)),g)
def drag(im,pts,g,t0,t1,lead=0.35):
    """the shared pointing hand dragging along canvas points from t0 to t1 (enters lead s before, lifts after t1)"""
    if not (t0-lead<=g<t1+0.5): return
    n=len(pts)-1; u=cl((g-t0)/(t1-t0))*n; i=min(int(u),n-1) if n>0 else 0
    (ax,ay)=pts[i]; (bx,by)=pts[min(i+1,n)]; f=u-i if n>0 else 0; px,py=ax+(bx-ax)*f,ay+(by-ay)*f
    off=(1-eoe((g-t0+lead)/lead)) if g<t0 else (eio3((g-t1)/0.5) if g>t1 else 0.0)
    fs=_finger_sprite(150); pa(im,fs,int(px+off*110-fs.width*FG_TIP),int(py+off*240+4),cl(1-off*1.2+0.2))
def path_pts(path,cx,cy,s): return [hex_pt(r,c,cx,cy,s) for r,c in path]
def timer_ring(im,cx,cy,r,secs,frac,g,sub=None,col=YEL,al=1.0,beat=0.0):
    """the challenge timer as a ring: track, arc for the time left (frac), a glowing head, the app's '{n}s' in the
    middle and an optional line under it (the progress '{found} / {target} kata')"""
    if al<=0.01 or r<8: return
    S2=2; R=int(r*S2); W=int(max(6,r*0.12)*S2); n=2*R+4*W
    L=Image.new('RGBA',(n,n),(0,0,0,0)); d=ImageDraw.Draw(L); o=n/2
    d.ellipse((o-R*1.02,o-R*1.02,o+R*1.02,o+R*1.02),fill=(14,22,52,215))
    d.ellipse((o-R,o-R,o+R,o+R),outline=(255,255,255,60),width=W)
    if frac>0.004:
        d.arc((o-R,o-R,o+R,o+R),-90,-90+360*cl(frac),fill=col+(255,),width=W)
        a=math.radians(-90+360*cl(frac)); hx,hy=o+R*math.cos(a),o+R*math.sin(a)
        d.ellipse((hx-W*0.9,hy-W*0.9,hx+W*0.9,hy+W*0.9),fill=WHITE+(255,))
    sz=int(r*0.6*S2*(1+0.06*beat)); d.text((o,o-(r*0.08*S2 if sub else 0)),'%ds'%max(0,int(secs)),font=font(sz,'Bold'),fill=WHITE,anchor='mm')
    if sub: d.text((o,o+r*0.45*S2),sub,font=font(int(max(28,r*0.17)*S2),'Bold'),fill=(200,210,235),anchor='mm')
    L=L.resize((n//S2,n//S2),Image.LANCZOS); pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2),al)
    LY.note('card','timer',(int(cx-r),int(cy-r),int(cx+r),int(cy+r)),g)
def toast(im,txt,cx,cy,g,t0,t1=None,kind='cross',col=RED2,w=None,sz=32):
    """the app's toast, redrawn: a glass pill with a one-colour mark and the ARB text; slides up at t0, out at t1"""
    if g<t0 or (t1 is not None and g>t1+0.25): return
    w=w or int(font(sz,'Bold').getlength(txt)+130); h=int(sz*2.6)
    p=eb((g-t0)/0.35); q=1-eio3((g-t1)/0.25) if (t1 is not None and g>t1) else 1.0
    L=glass(w,h,h//2).copy(); d=ImageDraw.Draw(L); icon(d,kind,h//2+6,h//2,int(sz*0.5),col,(14,26,72))
    d.text((h+(w-h)/2-10,h/2),txt,font=font(sz,'Bold'),fill=WHITE,anchor='mm')
    LY.note('card','toast',(int(cx-w/2),int(cy-h/2),int(cx+w/2),int(cy+h/2)),g)
    pa_sh(im,L,int(cx-w/2),int(cy-h/2+(1-cl(p))*40+(1-q)*30),cl(p*2.5)*q)
def badge(im,txt,cx,cy,g,t0,sz=34,fill=WHITE,tc=INK):
    """a found word as the app's badge (FBadge with the lemma), popping in"""
    if g<t0: return
    ctag(im,txt,cx,cy,g,t0,fill,tc,sz)
def mode_rows(im,g,t0,pick=None,t_pick=None,cy0=610,al=1.0):
    """the mode page (ARB merangkaiModeFree / ...Subtitle, merangkaiModeChallenge / ...Subtitle): two glass rows;
    pick = 0 / 1 lights the chosen row from t_pick"""
    rows=(('Bebas','Eksplorasi tanpa batas waktu'),('Tantangan','5 kata dalam 90 detik'))
    for k,(ti,su) in enumerate(rows):
        pp=panel(im,472,cy0+k*170-70,680,140,g,t0+k*0.12,al,28)
        if not pp: continue
        L,x,y,a=pp; d=ImageDraw.Draw(L); on=pick==k and t_pick is not None and g>=t_pick
        if on: d.rounded_rectangle((3,3,677,137),radius=28,outline=YEL+(255,),width=6)
        d.text((40,48),ti,font=font(44,'Bold'),fill=YEL if on else WHITE,anchor='lm')
        d.text((40,100),su,font=font(30,'Bold'),fill=(196,206,232),anchor='lm')
        d.text((640,70),'>',font=font(44,'Bold'),fill=(170,180,210),anchor='mm')
        LY.note('card','mode',(x,y,x+680,y+140),g); pa_sh(im,L,x,y,a)
def hex_logo(im,cx,cy,s,g,t0,al=1.0):
    """the Merangkai list icon, redrawn big: seven teal hexes with gold rims and cream letters (home_permainan.jpg)"""
    if g<t0 or al<=0.01: return
    S2=2; n=int(s*7*S2); L=Image.new('RGBA',(n,n),(0,0,0,0)); d=ImageDraw.Draw(L); o=n/2; w=SQ3*s*S2
    cells=[(0,0,'G'),(-w,0,'R'),(w,0,'N'),(-w/2,-1.5*s*S2,'A'),(w/2,-1.5*s*S2,'N'),(-w/2,1.5*s*S2,'K'),(w/2,1.5*s*S2,'A')]
    for k,(dx,dy,ch) in enumerate(cells):
        p=eb((g-t0-k*0.06)/0.4)
        if p<=0: continue
        rr=s*S2*0.95*cl(p,0,1.12); x,y=o+dx,o+dy
        pts=[(x+rr*math.cos(math.radians(60*i-30)),y+rr*math.sin(math.radians(60*i-30))) for i in range(6)]
        d.polygon(pts,fill=(40,112,116,255),outline=(222,170,70,255),width=int(s*0.12*S2))
        d.text((x,y),ch,font=font(max(8,int(s*0.95*S2*cl(p,0,1))),'Bold'),fill=(250,236,200,255),anchor='mm')
    L=L.resize((n//S2,n//S2),Image.LANCZOS); bob=math.sin(g*2.2)*6
    pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2+bob),al)
    LY.note('card','logo',(int(cx-SQ3*s*1.6),int(cy-s*2.6),int(cx+SQ3*s*1.6),int(cy+s*2.6)),g)
def bee(im,x,y,g,sc=1.0):
    """a small cartoon bee (flat, dark outline) with buzzing wings"""
    d=ImageDraw.Draw(im,'RGBA'); w=46*sc; h=32*sc; fl=abs(math.sin(g*40))
    for sg in (-1,1): d.ellipse((x-12*sc+sg*4,y-h*0.9-14*sc*fl,x+16*sc+sg*4,y-h*0.15),fill=(230,240,255,170),outline=(24,19,18,255),width=2)
    d.ellipse((x-w/2,y-h/2,x+w/2,y+h/2),fill=(255,206,60,255),outline=(24,19,18,255),width=3)
    for k in (-0.12,0.14): d.line((x+w*k,y-h/2+3,x+w*k,y+h/2-3),fill=(24,19,18,255),width=int(6*sc))
    d.ellipse((x+w/2-12*sc,y-6*sc,x+w/2-4*sc,y+2*sc),fill=(24,19,18,255))
def hopscotch(im,cx,y0,g,t0,al=1.0,cell=74):
    """an engklek court in chalk (1, 2, 1, 2, 1 squares), drawn line by line from t0"""
    if g<t0 or al<=0.01: return
    d=ImageDraw.Draw(im,'RGBA'); a=int(235*al); rows=[1,2,1,2,1]; k=0
    for r,nc in enumerate(rows):
        yy=y0+(len(rows)-1-r)*cell
        for c in range(nc):
            if g<t0+k*0.06: continue
            xx=cx-nc*cell/2+c*cell; k+=1
            d.rectangle((xx,yy,xx+cell,yy+cell),outline=(240,240,232,a),width=5)
            d.text((xx+cell/2,yy+cell/2),str(k),font=font(30,'Bold'),fill=(240,240,232,a),anchor='mm')
def hop_pos(cx,y0,v,cell=74):
    """canvas point of a token hopping up the court; v in squares (0..5), parabolic jumps between them"""
    centres=[(cx,y0+4*cell+cell/2),(cx-cell/2,y0+3*cell+cell/2),(cx,y0+2*cell+cell/2),(cx+cell/2,y0+cell+cell/2),(cx,y0+cell/2)]
    i=min(int(v),3); f=v-i; (ax,ay),(bx,by)=centres[i],centres[i+1]
    return ax+(bx-ax)*f, ay+(by-ay)*f-math.sin(f*math.pi)*60
def replay(im,cx,cy,r,g,col=YEL,sp=3.0):
    """a spinning 'play again' arrow (open circle + arrow head)"""
    d=ImageDraw.Draw(im,'RGBA'); a0=g*sp*57.3
    d.arc((cx-r,cy-r,cx+r,cy+r),a0,a0+290,fill=col+(255,),width=max(8,int(r*0.2)))
    t=math.radians(a0+290); hx,hy=cx+r*math.cos(t),cy+r*math.sin(t); u=r*0.42
    tx,ty=-math.sin(t),math.cos(t); nx,ny=math.cos(t),math.sin(t)
    d.polygon([(hx+tx*u,hy+ty*u),(hx+nx*u*0.7,hy+ny*u*0.7),(hx-nx*u*0.7,hy-ny*u*0.7)],fill=col+(255,))
def hook_draw(im,g,t0):
    """frame 0 / loop-back: the 90-second ring, its head sweeping and the number rolling up (motion at frame 0)"""
    u=g if t0<=0 else g-t0; a=1.0 if t0<=0 else cl((g-t0)/0.3)
    if t0<=0:
        v=eoe(cl(u/1.3)); fr=0.33+0.67*v; secs=int(round(30+60*v))
    else: fr=1.0; secs=90
    timer_ring(im,472,775,225,secs,fr,g,'0 / 5 kata',al=a,beat=0.5+0.5*math.sin(g*6))

PANEL_FILL=(36,58,128,236); PANEL_LINE=(120,150,235,235)   # drawn cards a little lighter than the app (note 16)
_panel=panel
def panel(im,cx,y0,w,h,g,t0,al=1.0,rad=30): return _panel(im,cx,y0,w,h,g,t0,al,rad,PANEL_FILL,PANEL_LINE)

# ------------------------------------------------------------------ S0  0 - 6.4  Lima kata Sambas dalam sembilan puluh detik. Kamu sanggup? / BAIM: Gampang, Ketua! Nyalain waktunya!
T_NYAL=wt('nyalain'); T_KAMU0=wt('kamu'); T_GO=wt('waktunya',end=True)
def S0(g):
    im=bg4(g,'maroon')
    if g<T_GO: hook_draw(im,g,-1.0)
    else:                                        # Baim starts the clock: it ticks down, the head runs
        secs=90-(g-T_GO); timer_ring(im,472,775,225,secs,secs/90,g,'0 / 5 kata',beat=cl(1-(g-T_GO)*3))
        if g<T_GO+0.6: burst(im,472,775,g,T_GO,14,300)
    kwords(im,[[('LIMA',-0.5),('KATA',wt('kata'))],[('90',wt('sembilan')),('DETIK?',wt('detik'))]],540,330,86,g,keys={'LIMA','90'})
    if g>=T_KAMU0: sticker(im,'sanggup?',790,612,g,T_KAMU0,9,YEL,INK,46)
    say(im,'Gampang, Ketua! Nyalain waktunya!',g,wt('gampang'),T_GO,w=440)
    return im
# ------------------------------------------------------------------ S1  6.4 - 8.97  Muridku sekalian, ini Merangkai.
T_MER=wt('merangkai')
def S1(g):
    ts=BND[1]; im=bg4(g,'plum')
    # L3: no headline; match: the hook ring shrinks into the Merangkai hex icon (comp_audit --sparse 1)
    v=eio3((g-ts)/0.45)
    if v<1: timer_ring(im,472,775-v*35,225*(1-v*0.7),89,1-v,g,None,al=1-v)
    hex_logo(im,472,722,70,g,ts+0.25)
    if g>=T_MER-0.05: kinetic(im,'MERANGKAI',472,995,96,g,T_MER-0.05,YEL,0.05)
    if g>=T_MER+0.5: ctag(im,'Sambung hex, rangkai kata.',472,1098,g,T_MER+0.5,WHITE,INK,34)
    return im
# ------------------------------------------------------------------ S2  8.97 - 12.5  Buka Eksplorasi, ketuk Permainan, pilih Merangkai.  (PIP, eksplorasi.jpg -> home_permainan.jpg)
TILE=ui('eksplorasi','Permainan'); ROW=span(ui('permainan','Merangkai'),ui('permainan','Rangkai huruf hex, temukan kata Sa'),pad=4)
SUBT=ui('permainan','Rangkai huruf hex, temukan kata Sa')
V_EKS=view_on('eksplorasi',TILE,zoom=1.1,frac=0.5,wide=True); V_PERM=view_on('permainan',ROW,zoom=1.1,frac=0.45,wide=True)
T_KETUK=wt('ketuk'); T_PERM=wt('permainan'); T_PILIH=wt('pilih'); T_MER2=wt('merangkai',11)
T_TAP1=T_PERM+0.25; T_TAP2=T_MER2+0.2; T_NAV=T_TAP1+0.3
def S2(g):
    ts=BND[2]; im=bg4(g,'navy')
    # comp_audit WARN 'isi kecil' here is the dark-theme screenshot on the PIP phone (note 16: dark UI reads as empty)
    hswap(im,[(ts+0.1,'Buka Eksplorasi',62),(T_KETUK,'Ketuk Permainan',62),(T_PILIH-0.1,'Pilih Merangkai',62)],540,HY,g)
    A=lambda: sshot('eksplorasi',V_EKS,(),[(T_TAP1,tap_at('eksplorasi','Permainan'))],g)
    B=lambda: sshot('permainan',V_PERM,(),[(T_TAP2,tap_at('permainan','Merangkai'))],g)
    mphone(im,g,ts,vnav(g,T_NAV,A,B,'push'))
    if g<T_NAV: mark(im,g,T_KETUK,T_NAV-0.05,TILE,'box')
    else: mark(im,g,T_PILIH,DUR,ROW,'box')
    loupe(im,'permainan',SUBT,g,T_TAP2+0.15,DUR,500,985,scale=1.6,maxw=660,src='phone')
    return im
# ------------------------------------------------------------------ S3  12.5 - 18.0  Hurufnya tersusun kayak sarang lebah. Tarik jari lewat hex yang berdempet, minimal tiga huruf.  (PIP, L2)
B3=(472,872,54)                                  # board centre x, y and hex radius in S3
T_HUR=wt('hurufnya'); T_SAR=wt('sarang'); T_TAR=wt('tarik'); T_HEX=wt('hex'); T_BER=wt('berdempet'); T_MIN=wt('minimal'); T_TIGA=wt('tiga')
D0,D1=T_HEX-0.1,T_BER+0.5                        # the finger drags A-K-U
def S3(g):
    ts=BND[3]; im=bg4(g,'plum')
    # L2: the board is the hero (no headline); the preview pill on top spells what the finger has touched
    cx,cy,s=B3; u=cl((g-D0)/(D1-D0)); k=int(u*2+1e-6)+1 if g>=D0 else 0
    st={p:'s' for p in P_AKU[:k]}
    gl=cl(1-abs(g-T_SAR-0.5)/0.7) if T_SAR-0.2<=g<T_SAR+1.2 else 0.0
    board(im,cx,cy,s,g,st=st,path=P_AKU if g>=D0 else (),pu=u,build=ts-0.42,glow=gl)   # builds during the stack transition (E8)
    if T_SAR-0.1<=g<T_TAR+0.2:                   # a bee flies over the honeycomb
        v=(g-T_SAR+0.1)/1.4; bee(im,120+v*720,640+math.sin(v*9)*30,g,1.2)
    drag(im,path_pts(P_AKU,cx,cy,s),g,D0,D1)
    if g>=D0: ctag(im,'Tarik hex tetangga' if k==0 else 'AKU'[:k],330,575,g,D0,WHITE,INK,40)
    if g>=T_MIN-0.05: ctag(im,'min. 3 huruf',660,575,g,T_MIN-0.05,YEL,INK,40)
    if g>=T_TIGA:                                # the three touched cells get their count
        for i,(r,c) in enumerate(P_AKU):
            x,y=hex_pt(r,c,cx,cy,s); disc_=eb((g-T_TIGA-i*0.12)/0.3)
            if disc_>0: ctag(im,str(i+1),x+s*0.75,y-s*0.75,g,T_TIGA+i*0.12,YEL,INK,28)
    return im
# ------------------------------------------------------------------ S4  18.0 - 24.0  Lepas jari, kata langsung dicek ke kamus Sambas. Hijau, kata masuk daftarmu.
T_LEP=wt('lepas'); T_DIC=wt('dicek'); T_KAM=wt('kamus'); T_HIJ=wt('hijau'); T_MAS=wt('masuk'); T_DAF=wt('daftarmu')
def S4(g):
    ts=BND[4]; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Lepas jari',64),(T_DIC-0.1,'Dicek ke kamus',62),(T_HIJ-0.05,'Hijau: masuk daftar',58)],540,HY,g)
    v=eio3((g-ts)/0.4)                           # match: the S3 board settles a little smaller under the title
    cx,cy,s=472,B3[1]+(790-B3[1])*v,B3[2]+(44-B3[2])*v
    chk=T_LEP+0.3<=g<T_HIJ; ok=g>=T_HIJ
    pul=0.5+0.5*math.sin(g*9) if chk else 1.0
    st={p:('g' if ok else 's') for p in P_AKU}
    board(im,cx,cy,s,g,st=st,path=P_AKU,pcol=(HG if ok else (HT if chk else AMB)))
    if chk:                                      # 'Ngecek kamus...' while the chain pulses (ARB merangkaiCheckingWord)
        d=ImageDraw.Draw(im,'RGBA')
        for (r,c) in P_AKU:
            x,y=hex_pt(r,c,cx,cy,s); rr=s*(1.05+0.12*pul); d.ellipse((x-rr,y-rr,x+rr,y+rr),outline=WHITE+(int(120*pul),),width=4)
        toast(im,'Ngecek kamus...',472,1075,g,T_DIC-0.05,T_HIJ-0.05,kind='magnifier',col=YEL)
    if g<T_LEP+0.9: drag(im,path_pts(P_AKU,cx,cy,s),g,ts-1.0,T_LEP+0.1)   # the finger lifts on 'Lepas'
    if ok and g<T_HIJ+0.6:
        x,y=hex_pt(2,1,cx,cy,s); burst(im,x,y,g,T_HIJ,14,260)
    if g>=T_MAS-0.1:                             # the word flies into the found list (the app's badges)
        w=eio3((g-T_MAS+0.1)/0.5); x0,y0=hex_pt(2,1,cx,cy,s); x1,y1=560,1078
        if w<1: ctag(im,'aku',x0+(x1-x0)*w,y0+(y1-y0)*w-math.sin(w*math.pi)*90,g,T_MAS-0.1,WHITE,INK,38)
        else:
            label(im,'Daftar kata:',150,1078-20,g,T_MAS+0.3,'l',30,(196,206,232),INK)
            ctag(im,'aku',560,1078,g,T_MAS+0.4,WHITE,INK,38)
    return im
# ------------------------------------------------------------------ S5  24.0 - 32.6  Merah? Bukan kata, atau jalurnya lompat. / NAPI: Lompat dikit boleh dong, Ketua? / Ini sarang lebah, bukan main engklek!
T_MERAH=wt('merah'); T_BUK=wt('bukan',24); T_ATAU=wt('atau',25); T_LOM=wt('lompat',25); T_NAPI=wt('lompat',26.5)
T_INI=wt('ini',28.3); T_SAR2=wt('sarang',29); T_ENG=wt('engklek'); T_LAUGH=31.85
def S5(g):
    ts=BND[5]; im=bg4(g,'maroon')
    # L4 split, no headline: each panel carries its own title
    m=eio3((g-T_NAPI+0.55)/0.45)                 # the red board starts wide and steps left when Napi comes in
    pcx=472+(264-472)*m; pw=int(640+(400-640)*m); ph=int(500+(440-500)*m)
    pp=panel(im,pcx,560,pw,ph,g,ts-0.15)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L); d.text((pw/2,44),'Merah?',font=font(46,'Bold'),fill=(255,150,150),anchor='mm'); pa_sh(im,L,x,y,a)
        s=40+(30-40)*m; cx,cy=pcx,y+82+4.75*s; ty=y+ph-50; tw_=pw-30; tsz=int(32+(27-32)*m)
        if g<T_ATAU-0.05:                        # S-O-A: adjacent, not a word -> red
            u=cl((g-T_MERAH+0.55)/0.45); red=g>=T_MERAH
            board(im,cx,cy,s,g,st={p:('r' if red else 's') for p in P_SOA},path=P_SOA,pu=u,pcol=HR if red else AMB,al=a)
            toast(im,'Kata belum ada di kamus',pcx,ty,g,T_BUK-0.05,T_ATAU-0.1,w=tw_,sz=tsz)
        else:                                    # K over I to T: a jump -> red, bad path
            u=cl((g-T_ATAU)/0.45); red=g>=T_LOM
            gl=cl(1-abs(g-T_SAR2-0.4)/0.6) if g>=T_INI else 0.0
            board(im,cx,cy,s,g,st={p:('r' if red else 's') for p in P_JUMP},path=P_JUMP,pu=u,pcol=HR if red else AMB,jump=True,al=a,glow=gl)
            toast(im,'Jalur hex tidak valid',pcx,ty,g,T_LOM,T_INI-0.1,w=tw_,sz=tsz)
            if g>=T_INI: ctag(im,'sarang lebah',pcx,ty,g,T_INI,YEL,INK,32)
    pp=panel(im,680,560,400,440,g,T_NAPI-0.2)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L); d.text((200,44),'Engklek?',font=font(42,'Bold'),fill=WHITE,anchor='mm'); pa_sh(im,L,x,y,a)
        y0=y+80; hopscotch(im,680,y0,g,T_NAPI,a,66)
        if g>=T_NAPI+0.4 and g<T_ENG+0.2:        # a hex token hops up the court (what Napi wants on the board)
            v=((g-T_NAPI-0.4)*1.6)%4.0; hx,hy=hop_pos(680,y0,v,66); d2=ImageDraw.Draw(im,'RGBA')
            pts=[(hx+24*math.cos(math.radians(60*i-30)),hy+24*math.sin(math.radians(60*i-30))) for i in range(6)]
            d2.polygon(pts,fill=HT+(255,),outline=WHITE+(255,),width=3)
        if g>=T_ENG:                             # 'bukan main engklek!': a red cross over the court
            q=eb((g-T_ENG)/0.3); r_=int(150*cl(q,0,1.15)); d2=ImageDraw.Draw(im,'RGBA')
            for sg in (-1,1): d2.line((680-r_,y0+165-r_*sg,680+r_,y0+165+r_*sg),fill=RED2+(240,),width=18)
    if g>=T_ENG+0.1: sticker(im,'bukan engklek!',560,1060,g,T_ENG+0.1,-6,YEL,INK,44,sfx=False)
    say(im,'Lompat dikit boleh dong, Ketua?',g,T_NAPI,wt('ketua',27.5,end=True),w=440)
    return im
# ------------------------------------------------------------------ S6  32.6 - 39.2  Mau santai? Pilih mode Bebas, tanpa batas waktu. Tiap kata ketemu, huruf baru longsor dari atas.
T_SAN=wt('santai'); T_BEB=wt('bebas'); T_TANPA=wt('tanpa'); T_TIAP=wt('tiap'); T_KET=wt('ketemu'); T_LONG=wt('longsor'); T_ATAS=wt('atas',37.5)
B6=(472,862,48)
T_FOUND=T_KET+0.25; T_EMPTY=T_FOUND+0.45; T_FALL=T_LONG-0.05
HEXG2=['KRSESA','BETENG','MOCRIL']+HEXG[3:]      # after longsor: column 1 and 2 dropped, new letters on top
FALL={(2,1):(0,T_FALL,'O'),(1,1):(-1,T_FALL+0.08,'E'),(0,1):(-2,T_FALL+0.16,'R'),
      (2,2):(1,T_FALL+0.04,'C'),(1,2):(0,T_FALL+0.12,'T'),(0,2):(-1,T_FALL+0.2,'S')}
def S6(g):
    ts=BND[6]; im=bg4(g,'plum')
    hswap(im,[(ts+0.1,'Mode Bebas',66),(T_TANPA-0.1,'Tanpa batas waktu',60),(T_TIAP-0.1,'Kata ketemu...',62),(T_LONG-0.1,'Huruf longsor!',64)],540,HY,g)
    sl=eio3((g-T_TIAP+0.35)/0.4)
    if sl<1:
        mode_rows(im,g,ts-0.1,0,T_BEB+0.15,al=1-sl)
        finger_at(im,700,600,g,T_BEB+0.15)
        if g>=T_TANPA: ctag(im,'tanpa timer',472,960,g,T_TANPA,YEL,INK,40)
    if sl>0:
        cx,cy,s=B6; cy+= (1-sl)*120
        if g<T_EMPTY:
            u=cl((g-T_TIAP)/0.55); ok=g>=T_FOUND
            board(im,cx,cy,s,g,st={p:('g' if ok else 's') for p in P_AKU},path=P_AKU,pu=u,pcol=HG if ok else AMB,al=sl)
        elif g<T_FALL:                           # the used cells empty out
            board(im,cx,cy,s,g,empty=set(P_AKU),al=sl)
        else:
            board(im,cx,cy,s,g,grid=HEXG2,fall=FALL,empty={(r,c) for r in range(3) for c in (1,2)}-set(FALL),al=sl)
            if g<T_FALL+1.0:                     # dust puffs where the letters land
                d=ImageDraw.Draw(im,'RGBA')
                for (r,c),(r0,t0,ch) in FALL.items():
                    v=(g-t0-0.4)/0.6
                    if 0<v<1:
                        x,y=hex_pt(r,c,cx,cy,s)
                        for sg in (-1,1): rr=10+v*16; d.ellipse((x+sg*(s*0.5+v*30)-rr,y+s*0.6-rr,x+sg*(s*0.5+v*30)+rr,y+s*0.6+rr),fill=(230,220,200,int(150*(1-v))))
            if g>=T_ATAS-0.2:                    # arrows: new letters come from above
                for c in (1,2):
                    x,y=hex_pt(0,c,cx,cy,s); yy=y-s*1.6+((g*1.4)%1.0)*20
                    d=ImageDraw.Draw(im,'RGBA'); d.polygon([(x-14,yy-10),(x+14,yy-10),(x,yy+12)],fill=YEL+(230,))
        if g>=T_FOUND: ctag(im,'1 kata',472,575,g,T_FOUND,WHITE,INK,36)
    return im
# ------------------------------------------------------------------ S7  39.2 - 42.03  Main sebentar, kosakata Sambas-mu nambah.
T_MAIN=wt('main',39); T_KOS=wt('kosakata'); T_NAM=wt('nambah')
WORDS=['aku','kote','bace','kitak','makan']
def S7(g):
    ts=BND[7]; im=bg4(g,'teal')
    # L3: the book is the hero (no headline); match: the found word carries over from S6 (comp_audit --sparse 7)
    L=Image.new('RGBA',(620,620),(0,0,0,0)); d=ImageDraw.Draw(L); p=eb((g-ts+0.1)/0.45)
    thick=1+0.05*sum(1 for k in range(len(WORDS)) if g>=ts+0.3+k*0.42)
    icon(d,'book',310,310,int(96*thick),YEL,(0,0,0)); L=L.resize((930,930),Image.LANCZOS)   # icon() scales by its own steps: enlarge the layer
    pa_sh(im,L,int(472-465),int(700-465+(1-cl(p))*50),cl(p*2.5))
    n=0
    for k,w in enumerate(WORDS):                 # found words fly into the book one after another
        t=ts+0.05+k*0.42; v=eio3((g-t)/0.5)
        if v>=1: n+=1; continue
        if v<=0: continue
        sx=[150,800,180,780,472][k]; sy=[580,600,1000,990,560][k]
        ctag(im,w,sx+(472-sx)*v,sy+(700-sy)*v,g,t,WHITE,INK,int(40*(1-0.5*v)))
    if n: counter(im,n,472,925,72,g,ts+0.5,0.01,' kata baru',YEL)
    if g>=T_NAM-0.05: kinetic(im,'NAMBAH!',472,1070,80,g,T_NAM-0.05,WHITE,0.05)
    return im
# ------------------------------------------------------------------ S8  42.03 - 45.4  BETUL APA BETUL? -> BETULLL!
def S8(g):
    ts=BND[8]; im=bg4(g,'navy')
    betul(im,g,wt('betul',41),BETUL_T)
    return im
# ------------------------------------------------------------------ S9  45.4 - 49.93  Mau deg-degan? Pilih Tantangan, lima kata dalam sembilan puluh detik.
T_DEG=wt('deg-degan'); T_TANT=wt('tantangan'); T_LIMA9=wt('lima',46.5); T_SEM9=wt('sembilan',47.5); T_DET9=wt('detik',48)
T_START=T_DET9+0.35
def S9(g):
    ts=BND[9]; im=bg4(g,'maroon')
    hswap(im,[(ts+0.1,'Mau deg-degan?',64),(T_TANT-0.1,'Mode Tantangan',64),(T_LIMA9-0.05,'5 kata, 90 detik',64)],540,HY,g)
    sl=eio3((g-T_LIMA9+0.2)/0.4)
    if sl<1:
        mode_rows(im,g,ts-0.1,1,T_TANT+0.15,al=1-sl)
        finger_at(im,700,770,g,T_TANT+0.15)
    if sl>0:
        secs=90-max(0,g-T_START); fr=secs/90
        timer_ring(im,472,810-(1-sl)*60,215*(0.7+0.3*sl),secs,fr,g,'0 / 5 kata',al=sl,beat=cl(1-abs(g-T_START)*3))
        if T_START<=g<T_START+0.6: burst(im,472,810,g,T_START,14,300)
    return im
# ------------------------------------------------------------------ S10 49.93 - 52.91  BAIM: Ketua, tinggal dua puluh detik, baru satu kata!
S10_SECS=lambda g: 20-max(0,g-wt('dua',50))*0.8
T_BK=wt('ketua',49.9); T_DUA=wt('dua',50); T_SATU=wt('satu',50.5); T_CU0=T_SATU-0.05; T_CU1=min(T_CU0+1.2,BND[11]-0.3)
def S10(g):
    ts=BND[10]; im=bg4(g,'maroon')
    secs=S10_SECS(g); red=(255,96,96)
    hswap(im,[(ts+0.1,'Tinggal 20 detik!',64),(T_SATU,'Baru 1 kata!',66)],540,HY,g)
    m=eio3((g-T_CU0+0.1)/0.4)-eio3((g-T_CU1)/0.3)   # the ring steps aside for Baim's close-up, then comes back (match into S11)
    cx,cy,r=472+(190-472)*m,740+(632-740)*m+(30 if g>T_CU1 else 0)*eio3((g-T_CU1)/0.3),190+(84-190)*m-(20 if g>T_CU1 else 0)*eio3((g-T_CU1)/0.3)
    pul=0.5+0.5*math.sin(g*14)
    timer_ring(im,cx,cy,r,secs,secs/90,g,'1 / 5 kata' if m<0.5 else None,col=red,beat=pul)
    if m<0.5:
        d=ImageDraw.Draw(im,'RGBA'); rr=r+18+pul*10; d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),outline=red+(int(110*(1-m*2)),),width=8)
    if g>=T_CU0: closeup(im,'baim','shock',g,T_CU0,T_CU1,590,790,520)
    say(im,'Ketua, tinggal dua puluh detik, baru satu kata!',g,T_BK,wt('kata',51,end=True),w=440)
    return im
# ------------------------------------------------------------------ S11 52.91 - 58.22  INAMA SYUDUDU! (ooh) Tiga kata beruntun dengan cepat, waktumu nambah lima detik!  (PIP, L2)
T_INAMA=wt('inama'); T_OOH=54.3; T_TIGA2=wt('tiga',55); T_CEP=wt('cepat'); T_NAM2=wt('nambah',55.5); T_LIMA2=wt('lima',55.8)
B11=(472,836,42)
W3=[(P_KOTE,T_TIGA2+0.1),(P_KITAK,T_TIGA2+0.62),(P_MAKAN,T_CEP+0.05)]   # three words, under 12 s apart (combo)
T_COMBO=T_NAM2-0.05
NEWL={(0,0):'L',(0,1):'I',(0,2):'P',(0,3):'U',(4,0):'D',(4,1):'E',(4,2):'R',(4,3):'U',(4,4):'A',(5,0):'B',(5,1):'O',(5,2):'N',(5,3):'T',(5,4):'E'}
def S11(g):
    ts=BND[11]; im=bg4(g,'teal')
    bigchip(im,'INAMA SYUDUDU!',HY+10,g,T_INAMA,76)
    secs=12-max(0,g-T_TIGA2)+(5 if g>=T_COMBO else 0)
    if g<T_TIGA2-0.3:                            # match: the ring comes back from the close-up corner, the crowd gasps
        e=cl((g-ts)/(T_TIGA2-0.3-ts)); s0=S10_SECS(ts); sc=s0+(12-s0)*e   # match: the ring S10 ended on, racing down to 12 s
        pul=0.5+0.5*math.sin(g*14); timer_ring(im,472,770,170,sc,sc/90,g,'1 / 5 kata',col=(255,96,96),beat=pul)
        if g>=T_INAMA: crowd(im,g,[T_OOH],1000)
    else:
        v=eio3((g-T_TIGA2+0.3)/0.35); cx,cy,s=B11; cy+=(1-v)*80
        grid=[list(r) for r in HEXG]; st={}; found=0; path=(); pu=1.0; pc=AMB
        for (pth,t) in W3:
            if g>=t+0.55:                        # 'replace' refill (challenge): used cells get new letters in place
                found+=1
                for (r,c) in pth: grid[r][c]=NEWL[(r,c)]
            elif g>=t:
                u=cl((g-t)/0.3); ok=g>=t+0.32; path=pth; pu=u; pc=HG if ok else AMB
                for p in pth: st[p]='g' if ok else 's'
        board(im,cx,cy,s,g,grid=[''.join(r) for r in grid],st=st,path=path,pu=pu,pcol=pc,al=cl(v*2))
        tr=(255,96,96) if g<T_COMBO else YEL; bump=cl(1-abs(g-T_COMBO)*2.5)
        timer_ring(im,800,560+40,72,secs,secs/90,g,None,col=tr,beat=bump,al=cl(v*2))
        ctag(im,'%d / 5 kata'%(1+found),250,600,g,T_TIGA2-0.2,WHITE,INK,36)
        if g>=T_COMBO:
            toast(im,'+5 detik bonus combo',472,1080,g,T_COMBO,kind='plus',col=YEL,sz=34)
            if g<T_COMBO+0.6: burst(im,800,600,g,T_COMBO,12,200)
    return im
# ------------------------------------------------------------------ S12 58.22 - 60.56  BAIM: Lima kata! Tantangan berhasil!
T_BLIMA=wt('lima',58); T_BER2=wt('berhasil')
def S12(g):
    ts=BND[12]; im=bg4(g,'sun')
    hswap(im,[(ts+0.1,'5 / 5 kata',70),(T_BER2-0.1,'Berhasil!',76)],540,HY,g)
    pp=panel(im,472,570,680,380,g,ts-0.1)        # the result as the play page shows it (ARB merangkaiWinTitle)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((340,70),'Tantangan berhasil!',font=font(50,'Bold'),fill=WHITE,anchor='mm')
        d.text((340,140),'5 / 5 kata',font=font(36,'Bold'),fill=YEL,anchor='mm')
        LY.note('card','menang',(x,y,x+680,y+380),g); pa_sh(im,L,x,y,a)
        for k,w in enumerate(WORDS):             # the found badges pop in one by one: four on a row, the fifth under
            bx,by=(472+(k-1.5)*150,y+230) if k<4 else (472,y+310)
            badge(im,w,bx,by,g,ts+0.15+k*0.15,34)
    if g>=T_BER2: confetti(im,g,T_BER2)
    say(im,'Lima kata! Tantangan berhasil!',g,T_BLIMA,wt('berhasil',end=True),w=440)
    return im
# ------------------------------------------------------------------ S13 60.56 - 64.6  SANTRI: Kalau waktunya habis, Ketua? / Ketuk Main lagi, papan baru menunggu.
T_KAL=wt('kalau'); T_KET2=wt('ketuk',61.5); T_MAINL=wt('main',62); T_PAPAN=wt('papan'); T_MENU=wt('menunggu')
T_TAP3=T_MAINL+0.15
def S13(g):
    ts=BND[13]; im=bg4(g,'maroon')
    # L4 split, no headline: lose card (ARB merangkaiLoseTitle, merangkaiPlayAgainCta, merangkaiBackToModesCta) | new board
    pp=panel(im,264,560,400,440,g,ts-0.15)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((200,56),'Waktu habis',font=font(42,'Bold'),fill=(255,150,150),anchor='mm')
        d.text((200,150),'0s',font=font(84,'Bold'),fill=WHITE,anchor='mm')
        d.text((200,232),'3 / 5 kata',font=font(32,'Bold'),fill=(196,206,232),anchor='mm')
        pr=0.94 if T_TAP3<=g<T_TAP3+0.15 else 1.0; bw=int(300*pr)
        d.rounded_rectangle((200-bw/2,290,200+bw/2,350),radius=30,fill=YEL)
        d.text((200,320),'Main lagi',font=font(32,'Bold'),fill=INK,anchor='mm')
        d.rounded_rectangle((50,368,350,424),radius=28,outline=(150,160,200),width=3)
        d.text((200,396),'Pilih mode',font=font(30,'Bold'),fill=WHITE,anchor='mm')
        LY.note('card','kalah',(x,y,x+400,y+440),g); pa_sh(im,L,x,y,a)
        finger_at(im,264,y+320,g,T_TAP3)
    pp=panel(im,680,560,400,440,g,T_KAL+0.3)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L); d.text((200,44),'Papan baru' if g>=T_PAPAN-0.3 else 'Papan lama',font=font(42,'Bold'),fill=WHITE,anchor='mm'); pa_sh(im,L,x,y,a)
        bl=Image.new('RGBA',(400,360),(0,0,0,0))
        if g<T_PAPAN-0.3:                          # the old board (3 / 5 words), dimmed; it spins away on 'Main lagi'
            out=eio3((g-T_TAP3-0.1)/0.45); board(bl,200,180,30*(1-0.6*out),g,al=0.55*(1-out),note=False)
            if out>0.01: bl=bl.rotate(-out*200,resample=Image.BICUBIC)
        else:                                      # the new board spins in (a fresh session)
            rot=1-eio3((g-T_PAPAN+0.3)/0.6); s=30*(0.4+0.6*(1-rot))
            board(bl,200,180,s,g,grid=['BULAKS','NAPATE','GUROHK','TAPEHA','ROBANI','JAGOKU'],build=T_PAPAN-0.2,note=False)
            if rot>0.01: bl=bl.rotate(rot*200,resample=Image.BICUBIC)
        pa(im,bl,x,y+64,a)
        if g>=T_MENU: burst(im,680,y+244,g,T_MENU,10,200) if g<T_MENU+0.6 else None
    say(im,'Kalau waktunya habis, Ketua?',g,T_KAL,wt('ketua',60.5,end=True),w=440)
    return im
# ------------------------------------------------------------------ S14 64.6 - 68.32  Tujuman sehari sekali, Merangkai bisa diulang sepuasnya.
T_TUJ=wt('tujuman'); T_SEH=wt('sehari'); T_MER3=wt('merangkai',64.5); T_UL=wt('diulang'); T_SEP=wt('sepuasnya')
def S14(g):
    ts=BND[14]; im=bg4(g,'plum')
    # L4 split, no headline: Tujuman (one tile a day) | Merangkai (play again, as often as you like)
    pp=panel(im,264,560,400,440,g,ts-0.15)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L); d.text((200,44),'Tujuman',font=font(42,'Bold'),fill=WHITE,anchor='mm')
        for k,dn in enumerate(('Sen','Sel','Rab','Kam','Jum','Sab','Min')):
            r_,c_=divmod(k,4); bx=60+c_*92; by=120+r_*130
            on=g>=T_SEH+k*0.18
            d.rounded_rectangle((bx-36,by-36,bx+36,by+36),radius=10,fill=(106,170,100) if on else (40,46,66),outline=(126,138,172),width=3)
            if on: d.text((bx,by),'1',font=font(34,'Bold'),fill=WHITE,anchor='mm')
            d.text((bx,by+56),dn,font=font(28,'Bold'),fill=(196,206,232),anchor='mm')
        d.text((200,400),'sehari sekali',font=font(32,'Bold'),fill=YEL,anchor='mm')
        LY.note('card','tujuman',(x,y,x+400,y+440),g); pa_sh(im,L,x,y,a)
    pp=panel(im,680,560,400,440,g,T_MER3-0.2)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L); d.text((200,44),'Merangkai',font=font(42,'Bold'),fill=WHITE,anchor='mm')
        n=1+int(max(0,g-T_UL+0.2)*7)
        d.text((200,330),'main ke-%d'%n,font=font(40,'Bold'),fill=WHITE,anchor='mm')
        LY.note('card','merangkai',(x,y,x+400,y+440),g); pa_sh(im,L,x,y,a)
        replay(im,680,y+190,80,g,YEL,4.0 if g>=T_UL else 1.0)
    if g>=T_SEP-0.05: ychip(im,'sepuasnya!',472,1030,g,T_SEP-0.05,52)
    return im
# ------------------------------------------------------------------ S15 68.32 - end  KEPROK ATUH! -> CTA (Permainan > Merangkai) + tim Tujuman atau tim Merangkai; loops to the hook ring
CTA=dict(screen=lambda: sshot('permainan',(294,420,1.0)),confetti_t=wt('keprok'),title='Rangkai kata Sambas',
         title_t=wt('rangkai',70),chip='Permainan > Merangkai',chip_t=wt('sambas',71),
         comment=(wt('kamu',72),wt('tulis',73),'Tim Tujuman atau','Tim Merangkai?'),loop=dict(draw=hook_draw))
def S15(g): return keprok(g,BND[15],wt('keprok'))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12,S13,S14,S15]

TRANS={1:'match',2:'zoom',3:'stack',4:'match',5:'whip',6:'sweep',7:'match',8:'cut',9:'glitch',10:'zoom',11:'match',
       12:'cut',13:'sweep',14:'whip',15:'cut'}
SFX=[
    [wt('detik')+0.05,'impact',-8],                        # hook keyword lands
    [T_GO+0.02,'tick',-3],[T_GO+1.0,'tick',-6],            # the clock starts
    [T_MER+0.1,'chime',-4],                                # MERANGKAI
    [T_HUR,'pop',-6],                                      # honeycomb builds
    [T_SAR,'flutter',-6],                                  # the bee
    [T_HIJ,'success',-3],                                  # hijau
    [T_MERAH,'scratch',-6],                                # merah
    [T_LOM+0.05,'blip',-6],                                # bad path
    [T_ENG+0.05,'boing',-3],                               # bukan main engklek (joke)
    [T_LAUGH,'crowd_laugh',-6],                            # penonton tertawa
    [T_FOUND,'success',-6],
    [T_FALL+0.35,'thump',-4],                              # longsor
    [T_NAM,'sparkle',-6],
    [BETUL_T,'crowd_betul',0],                             # penonton: BETULLL!
    [T_START,'tick',-3],[T_START+1.0,'tick',-6],           # the challenge clock starts
    [T_DUA,'alarm',-12],                                   # 20 s left
    [T_INAMA,'chime',0],                                   # INAMA SYUDUDU!
    [T_OOH,'crowd_ooh',0],                                 # penonton: Ooooh!
    [W3[0][1]+0.32,'pop',-6],[W3[1][1]+0.32,'pop',-5],[W3[2][1]+0.32,'success',-4],
    [T_COMBO,'kaching',-3],                                # +5 detik bonus combo
    [T_BER2,'success',-2],                                 # Tantangan berhasil
    [T_PAPAN-0.3,'whoosh',-6],                             # papan baru
    [T_SEP,'sparkle',-6],
    [wt('keprok')-0.05,'claps',0],                         # KEPROK ATUH!
    [wt('keprok')+0.2,'crowd_cheer',0],
    [CTA_T+0.35,'swell',0],
]
COVER=dict(title=['Lima kata dalam','90 detik?'],chip='main Merangkai',bg='maroon',
           screen=lambda: sshot('permainan',(294,420,1.0)),pose='gufron_point',t=9.5)

kit(globals(), 'scene_main')
