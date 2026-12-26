"""Episode 24_ruang_diskusi: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/24_ruang_diskusi/:
  python work/scripts/render_video.py frames 3.5 12.0 --guides --marks     stills + safe-zone audit + indicator check
  python work/scripts/render_video.py hook                                 the first 3 s: who, which face, words, motion
  python work/scripts/render_video.py all                                  full render (parallel)
Voice: Tuan's ElevenLabs take, tighten.py saved 2.6 s (90.5 -> 87.9 s). speakers.py 1:baim 3:baim 7:enggar 11:baim 18:arman 24:baim.
Screens: seven stills from Tuan (home, chat, rooms, form, bantuan, thread, balasan); face + name burned by privacy.py.
Recipe paper and sound wave are drawn vectors (no invented Sambas spelling, no resident names magnified)."""
import os, sys
_d = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(_d, 'engine')):
    if _d == os.path.dirname(_d): raise SystemExit('content_video/engine not found above ' + __file__)
    _d = os.path.dirname(_d)
sys.path.insert(1, os.path.join(_d, 'engine'))
from boot import kit
kit(globals(), 'scene_kit')
import props as PR

LIFT=(36,58,128,236)
PAPER=(246,232,198)
BROWN=(126,84,52)

# ------------------------------------------------------------------ hero props (drawn, not photographed)
_PAP={}
def recipe_paper(im,cx,cy,w,g,t0,al=1.0,rot=0.0,brick=False):
    """the grandmother's recipe note: torn parchment, illegible handwriting scribbles (never an invented Sambas word),
    and a cake doodle that turns into a brick at the punchline."""
    if al<=0.01 or w<20: return
    key=(int(w),brick)
    if key not in _PAP:
        S=2; pw=int(w*S); ph=int(w*1.28*S)
        L=Image.new('RGBA',(pw+30*S,ph+30*S),(0,0,0,0)); d=ImageDraw.Draw(L)
        o=15*S; pts=[]
        for k in range(42):
            a=k/42; x=o+a*pw
            jag=(math.sin(k*1.7)*5+math.sin(k*3.3)*3)*S
            pts.append((x,o+jag))
        for k in range(24):
            a=k/24; y=o+a*ph
            jag=(math.sin(k*2.1)*5+math.cos(k*4.7)*3)*S
            pts.append((o+pw+jag,y))
        for k in range(42):
            a=1-k/42; x=o+a*pw
            jag=(math.sin(k*2.3)*5+math.sin(k*5.1)*3)*S
            pts.append((x,o+ph+jag))
        for k in range(24):
            a=1-k/24; y=o+a*ph
            jag=(math.cos(k*1.9)*5+math.sin(k*4.3)*3)*S
            pts.append((o+jag,y))
        d.polygon(pts,fill=PAPER+(255,),outline=(214,190,146,255),width=3*S)
        d.line((o+26*S,o+52*S,o+pw-34*S,o+50*S),fill=(176,138,96,255),width=4*S)
        # illegible cursive squiggles
        rr=random.Random(24)
        for row in range(6):
            yy=o+(95+row*54)*S; xx=o+28*S
            while xx<o+pw-(40+rr.randint(30,150))*S:
                ln=rr.randint(45,130)*S; amp=rr.uniform(4,9)*S
                p_=[]
                for k in range(11):
                    u=k/10; p_.append((xx+u*ln,yy+math.sin(u*math.pi*rr.uniform(2,4))*amp))
                d.line(p_,fill=BROWN+(210,),width=3*S,joint='curve')
                xx+=ln+rr.randint(10,22)*S
        if brick:
            bx,by=o+pw*0.56,o+ph*0.60; bw,bh=170*S,86*S
            d.rounded_rectangle((bx,by,bx+bw,by+bh),radius=6*S,fill=(168,74,58,255),outline=(112,44,36,255),width=4*S)
            for k in range(3): d.line((bx+bw*(k+1)/4,by,bx+bw*(k+1)/4,by+bh),fill=(112,44,36,180),width=2*S)
            d.line((bx,by+bh*0.5,bx+bw,by+bh*0.5),fill=(112,44,36,180),width=2*S)
        else:
            bx,by=o+pw*0.56,o+ph*0.62; br=76*S
            d.ellipse((bx-br,by-br*0.35,bx+br,by+br*0.65),fill=(210,158,98,255),outline=(154,104,62,255),width=4*S)
            d.arc((bx-br,by-br*0.95,bx+br,by+br*0.25),180,360,fill=(154,104,62,255),width=4*S)
            for k in (-1,0,1):
                sx=bx+k*30*S
                d.line((sx,by-br*0.9,sx+8*S,by-br*1.35),fill=(176,150,120,200),width=3*S)
        L=L.resize((L.width//S,L.height//S),Image.LANCZOS)
        _PAP[key]=L
    L=_PAP[key]
    if abs(rot)>0.3: L=L.rotate(rot,resample=Image.BICUBIC,expand=True)
    s=0.90+0.10*cl(eb((g-t0)/0.45),0.02,1.08)
    if abs(s-1)>0.01: L=L.resize((int(L.width*s),int(L.height*s)),Image.LANCZOS)
    LY.note('card','resep',(int(cx-L.width/2),int(cy-L.height/2),int(cx+L.width/2),int(cy+L.height/2)),g)
    pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2),al)

def waveform(im,cx,cy,w,g,t0,al=1.0,col=YEL):
    """live sound wave drawn with bars (the voice nobody can spell)"""
    if g<t0 or al<=0.01: return
    n=17; gap=w/n; d=ImageDraw.Draw(im,'RGBA'); A=int(255*al)
    for i in range(n):
        h=(18+54*abs(math.sin(g*6.5+i*0.78)*math.cos(g*3.1+i*0.31)))*cl((g-t0-i*0.025)/0.25)
        x=cx-w/2+i*gap+gap*0.2
        d.rounded_rectangle((x,cy-h/2,x+gap*0.6,cy+h/2),radius=max(2,int(gap*0.3)),fill=col+(A,))
    if im.size==(W,H): LY.note('icon','wave',(cx-w/2,cy-60,cx+w/2,cy+60),g)

def reply_card(im,cx,y0,w,h,g,t0,kind,txt):
    pp=panel(im,cx,y0,w,h,g,t0,fill=LIFT)
    if not pp: return
    L,x,y,a=pp; d=ImageDraw.Draw(L)
    d.rounded_rectangle((18,28,86,100),radius=18,fill=YEL)
    glyph(d,kind,52,64,18,INK,YEL)
    d.text((100,64),txt,font=font(28,'Bold'),fill=WHITE,anchor='lm')
    if kind=='mic':
        for i in range(11):
            bh=14+int(28*abs(math.sin(g*6+i*0.9)))
            d.rounded_rectangle((118+i*20,116-bh/2,130+i*20,116+bh/2),radius=5,fill=YEL)
    else:
        for i in range(3):
            d.rounded_rectangle((118,106+i*20,min(w-30,118+260-i*52),114+i*20),radius=4,fill=(196,208,240))
    LY.note('card','balasan_'+txt,(x,y,x+w,y+h),g); pa_sh(im,L,x,y,a)

# ------------------------------------------------------------------ OCR-verified targets (locate.py, burned stills)
RUANG=ui('home','Ruang',mode='text',pad=16)
RUANG_TAP=tap_at('home','Ruang')
TAB_C=ui('chat','Chat',mode='text',pad=12)
TAB_D=ui('chat','Ruang Diskusi',mode='text',pad=12)
WARN=ui('chat','Chat ini publik',mode='text',pad=12)
NEW=ui('rooms','Mulai thread baru',mode='text',pad=12)
NEW_TAP=((NEW[0]+NEW[2])/2,(NEW[1]+NEW[3])/2)   # text centre, not the full-width button centre (empty of letters)
DESC=ui('form','Deskripsi',mode='below',pad=10)
REC=ui('form','@ Rekam suara',mode='text',pad=12)
REC_TAP=tap_at('form','@ Rekam suara')
FOTO=ui('form','Foto (opsional, maks 4)',mode='below',pad=8)
ADD_TAP=tap_at('form','Tambah')
BANT=ui('bantuan','Bantuan Saya',mode='text',pad=12)
BAL=ui('balasan','Tulis balasan...',mode='text',pad=12)
V_HOME0=view_on('home',(294,250),zoom=1.0,frac=0.42,wide=True)
V_HOME1=view_on('home',(216,255),zoom=1.25,frac=0.45,wide=True)
V_CHAT=view_on('chat',(220,190),zoom=1.18,frac=0.34,wide=False)
V_ROOMS=view_on('rooms',(294,255),zoom=1.05,frac=0.40,wide=True)
V_FORM=view_on('form',(294,280),zoom=1.00,frac=0.38,wide=True)
V_FORM_FOTO=view_on('form',(294,640),zoom=1.08,frac=0.48,wide=True)
V_FORM_REC=view_on('form',(294,540),zoom=1.10,frac=0.50,wide=True)
V_BANT=view_on('bantuan',(294,180),zoom=1.15,frac=0.40,wide=True)
V_BAL=view_on('balasan',(306,1186),zoom=1.30,frac=0.65,wide=True)

def split_scr(im,g,ts,scr,taps=()):
    """L4 split: phone on the right, icons/cards on the left. Scale keeps the body inside x 880 below y 840."""
    p=eoe((g-ts-0.2)/1.1); ir,irx,iy=idle(g); s=0.95*(1+0.03*tap_bump(g,taps))
    phone_crop(im,scr,640,LY.PHONE_TOP+iy+(1-p)*600,s,(1-p)*0.7+ir*0.3,irx,0,cl(p*3),fade=LY.PHONE_FADE)

# ------------------------------------------------------------------ knobs
BG_GRID='lines'
SMOOTH_MOTION=True
ACTING=True
CROWD='stadium'
CTA_T=77.45
SUN={0,8,10,11}
PIP={1,3,5,6}
HOLD=[]
MUSIC_DIP=[(9.5,10.8),(38.2,40.4),(56.9,61.2),(75.6,78.0)]
CALM=[(61.03,75.071)]
DUO=[(0.0,10.189),(18.367,27.981),(35.65,39.789),(61.03,75.071)]
POPOUT=[]
READ=[(15.35,17.98),(23.92,27.71),(31.43,34.34),(65.48,74.47)]
PUNCH=[(1.86,0.04),(8.74,0.045),(13.67,0.035),(28.56,0.035),(38.21,0.045),(57.0,0.04),(63.99,0.035),(75.67,0.04)]
CAP_KEEP=[lt(0,0.35),lt(23,0.4)]
SFX_MAX_PM=38
CROWD_FRONT=[('napi',0),('santri',1),('rino',0),('ibnul',1)]
CROWD_BACK=[('napi',1),('santri',0),('rino',1)]
GAZE=[(0.0,4.2,-0.2,0.0),(11.0,17.9,0.3,0.05),(62.0,74.5,0.3,0.05)]
LGAZE=[(0.0,4.2,0.0,0.0),(22.0,27.6,0.25,0.0),(62.0,74.5,0.2,0.0)]
CUES=mk_cues([(t,'gufron_'+p,0) for t,p in [
 (0.0,'arms'),(4.82,'point'),(10.92,'arms'),(15.42,'point'),(18.60,'open'),(24.00,'point'),
 (28.32,'point'),(31.50,'open'),(38.28,'arms'),(40.50,'point'),(43.88,'open'),(48.72,'point'),
 (52.40,'arms'),(57.05,'arms'),(64.06,'point'),(68.47,'open'),(72.53,'arms'),(75.74,'arms')]])
LCUES=mk_cues([(0.0,'baim_open',1),(6.97,'baim_open',1),(18.37,'enggar_think',1),(22.36,'enggar_open',1),
 (34.88,'baim_think',1),(61.29,'arman_open',1),(63.99,'arman_think',1)])
REACT=[(0.3,'shock'),(4.8,'sparkle'),(8.8,'laugh'),(13.7,'sparkle'),(19.0,'sparkle'),(24.4,'sparkle'),
       (29.0,'sparkle'),(32.3,'sparkle'),(36.3,'worried'),(38.2,'jump'),(42.2,'sparkle'),
       (46.9,'sparkle'),(50.0,'sparkle'),(54.4,'sparkle'),(57.5,'jump'),(64.1,'worried'),
       (67.5,'proud'),(73.0,'proud'),(75.7,'jump')]
LREACT=[(0.25,'shock'),(3.2,'shock'),(7.2,'worried'),(8.8,'shock'),(22.0,'confused'),
        (35.0,'worried'),(36.4,'confused'),(61.4,'cheeky'),(63.9,'confused')]

# ------------------------------------------------------------------ S0  L1 poster sun: recipe note -> brick joke
def hook_draw(im,g,t0):
    """loop-back version of the hook's hero (drawn over the navy fade in the last frames)"""
    kwords(im,[[('CATATAN',0.0),('RESEP',0.0)],[('NENEK?!',0.0)]],472,360,78,g,keys={'NENEK?!'})
    recipe_paper(im,472,800,380,g,t0,rot=-4+6*math.sin(g*2.5))

def S0(g):
    ts=BND[0]; im=bg4(g,'sun')
    kwords(im,[[('CATATAN',0.0),('RESEP',lw(0,'resep'))],[('NENEK?!',lw(0,'nenek'))]],
           472,360,78,g,keys={'NENEK?!',})
    drop=eio3(cl((g+0.25)/0.7))
    recipe_paper(im,472,800-120*(1-drop)+8*math.sin(g*4.5),380,g,-0.25,
                 rot=-11+15*drop+3*math.sin(g*3.0),brick=g>=lw(2,'jadi'))
    if g>=0.18: say(im,'Ketua, resep nenek!',g,0.18,4.0,w=410)
    if g>=lw(2,'jadi')-0.1:
        ctag(im,'BATU BATA?!',472,900,g,lw(2,'jadi')-0.1,sz=46)
        say(im,'Kuenya jadi batu bata!',g,lw(2,'jadi')-0.1,lt(2,0.95),yb=1100,w=460)
    if g>=9.55: crowd(im,g,[9.6],y=1000,t_in=9.4)
    return im

# ------------------------------------------------------------------ S1  L6 UI zoom navy PIP: beranda -> Ruang Diskusi chip
def S1(g):
    ts=BND[1]; im=bg4(g,'navy')
    htxt(im,'Ketuk Ruang Diskusi',540,HY,60,g,ts+0.08)
    tap_t=lw(4,'ketuk')+0.15
    v=vk(g,[(ts,V_HOME0),(tap_t-0.2,V_HOME1)])
    def scr(): return screen4(V2.src('home'),v,[],[(tap_t,RUANG_TAP)],g)
    wide(im,g,ts,scr(),taps=[tap_t])
    mark(im,g,lw(4,'ruang')-0.2,BND[2]-0.4,RUANG,'box')
    if g>=lw(4,'ruang')-0.2:
        pt=phone_pt((RUANG[0]+RUANG[2])/2,(RUANG[1]+RUANG[3])/2)
        if pt: loupe(im,'home',RUANG,g,lw(4,'ruang')-0.2,BND[2]-0.4,pt[0],pt[1],scale=3.2,src='phone')
    return im

# ------------------------------------------------------------------ S2  L4 split teal: Enggar + two tabs
def S2(g):
    ts=BND[2]; im=bg4(g,'teal')
    hswap(im,[(ts+0.08,'Dua tab, dua guna',56),(lw(7,'ngobrol')-0.08,'Chat = ngobrol',58),
              (lw(7,'Ruang')-0.08,'Ruang Diskusi = bertanya',54)],540,HY,g)
    t_c=lw(7,'ngobrol'); t_d=lw(7,'Ruang')
    hls=[(ts+0.55,t_c-0.02,[TAB_C]),(t_d,BND[3]-0.4,[TAB_D])]
    split_scr(im,g,ts,sshot('chat',V_CHAT,hls,(),g))
    pp=panel(im,220,560,300,190,g,ts+0.35,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        glyph(d,'chat',150,64,32,YEL,LIFT)
        d.text((150,138),'CHAT',font=font(36,'Bold'),fill=WHITE,anchor='mm')
        LY.note('card','tab_chat',(x,y,x+300,y+190),g); pa_sh(im,L,x,y,a)
    pp=panel(im,220,770,300,180,g,ts+0.55,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        glyph(d,'q',150,58,32,YEL,LIFT)
        d.text((150,128),'BERTANYA',font=font(34,'Bold'),fill=WHITE,anchor='mm')
        LY.note('card','tab_tanya',(x,y,x+300,y+180),g); pa_sh(im,L,x,y,a)
    if g>=lt(6,0.05): say(im,'Bedanya apa, Ketua?',g,lt(6,0.05),lt(6,1),w=400)
    mark(im,g,t_c-0.15,t_d-0.35,TAB_C,'box')
    mark(im,g,t_d,BND[3]-0.4,TAB_D,'box')
    return im

# ------------------------------------------------------------------ S3  L6 UI zoom plum: Mulai thread baru + photo
def S3(g):
    ts=BND[3]; im=bg4(g,'plum')
    hswap(im,[(ts+0.08,'Mulai thread baru',60),(lw(9,'Lampirkan')-0.08,'Lampirkan foto',60)],540,HY,g)
    t_new=max(ts+1.25,lw(8,'ketuk')+0.2); t_form=lw(9,'Lampirkan')-0.1; t_shot=lw(9,'foto')+0.35
    def scr_a(): return sshot('rooms',V_ROOMS,[(ts+0.55,t_form-0.05,[NEW])],[(t_new,NEW_TAP)],g)
    t_pan=lw(9,'foto')-0.05
    vform=vk(g,[(t_form,V_FORM),(t_pan,V_FORM),(t_shot+0.15,V_FORM_FOTO)])
    def scr_b(): return sshot('form',vform,[(t_form,t_pan-0.05,[DESC]),(t_shot+0.2,BND[4]-0.4,[FOTO])],
                              [(t_shot+0.4,ADD_TAP)],g)
    taps=[t_new] if g<t_form+0.4 else [t_shot+0.4]
    if g<t_form: scr=scr_a()
    else: scr=vnav(g,t_form,scr_a,scr_b,'push',0.28)
    wide(im,g,ts,scr,taps=taps)
    if g<t_form: mark(im,g,ts+0.55,t_form-0.05,NEW,'box')
    else:
        mark(im,g,t_shot+0.2,BND[4]-0.4,FOTO,'box')
        if g>=t_shot-0.4:
            dst=phone_pt(294,655) or (540,850)
            u=eio3(cl((g-(t_shot-0.4))/0.75))
            recipe_paper(im,800+(dst[0]-800)*u,700+(min(dst[1],980)-700)*u,88,g,t_shot-0.4,
                         al=1-eio3(cl((g-(t_shot+0.35))/0.3)),rot=-16+22*u)
        if t_shot<=g<t_shot+0.22:
            d=ImageDraw.Draw(im,'RGBA'); d.rectangle((0,0,W,H),fill=(255,255,255,int(150*(1-(g-t_shot)/0.22))))
        if g>=t_shot+0.15: ctag(im,'1/4 foto',760,830,g,t_shot+0.15,sz=36)
    return im

# ------------------------------------------------------------------ S4  L5 close-up then L3 maroon: JAH GAJAH!
T_CU0=BND[4]; T_CU1=BND[4]+1.15          # close-up 1.15 s (L5 limit 1.2)
T_JAH=lw(11,'Jah')
def S4(g):
    ts=BND[4]; im=bg4(g,'maroon')
    if g<T_CU1:
        closeup(im,'baim','worried',g,T_CU0,T_CU1,cx=472,cy=780,h=600)
        d=ImageDraw.Draw(im,'RGBA')
        d.ellipse((650,520,910,780),fill=(36,16,32,190),outline=YEL+(210,),width=5)
        glyph(d,'notes',780,620,46,YEL,(36,16,32)); glyph(d,'q',845,710,34,WHITE,(36,16,32))
    if g>=T_CU1 and g<T_JAH-0.05:
        pp=panel(im,472,620,520,220,g,T_CU1+0.05,fill=LIFT)
        if pp:
            L,x,y,a=pp; d=ImageDraw.Draw(L)
            glyph(d,'notes',120,110,52,YEL,LIFT); glyph(d,'q',400,110,48,WHITE,LIFT)
            d.text((260,175),'cuma tahu bunyinya',font=font(32,'Bold'),fill=WHITE,anchor='mm')
            LY.note('card','bunyi',(x,y,x+520,y+220),g); pa_sh(im,L,x,y,a)
        say(im,'Aku cuma tahu bunyinya!',g,T_CU1+0.05,T_JAH-0.05,w=450)
    if g>=T_JAH:
        bigchip(im,'JAH GAJAH!',640,g,T_JAH,96)
    if g>=lt(11,1)+0.05: crowd(im,g,[lt(11,1)+0.1],y=1000,t_in=lt(11,1)-0.1)
    return im

# ------------------------------------------------------------------ S5  L2 teal: record voice + two kinds of reply
T_REP=lw(13,'membalas'); T_AUD=lw(13,'rekaman')
def S5(g):
    ts=BND[5]; im=bg4(g,'teal')
    t_rec=lw(12,'Rekam')+0.15
    if g<T_REP:
        wide(im,g,ts,sshot('form',V_FORM_REC,[(t_rec-0.1,T_REP,[REC])],[(t_rec,REC_TAP)],g),taps=[t_rec])
        mark(im,g,t_rec-0.1,T_REP-0.1,REC,'box')
        if g>=t_rec+0.15:
            pp=panel(im,540,900,560,200,g,t_rec+0.15,fill=LIFT)
            if pp:
                L,x,y,a=pp
                waveform(L,280,100,400,g,t_rec+0.15,a)
                LY.note('card','siap',(x,y,x+560,y+200),g); LY.note('icon','wave',(x+80,y+30,x+480,y+170),g); pa_sh(im,L,x,y,a)
            ctag(im,'Rekaman siap',472,1090,g,t_rec+0.5,sz=34)
    else:
        htxt(im,'Balasan: tulisan atau suara',540,HY,52,g,T_REP)
        evcard(im,'balasan',(0,1148,588),g,T_REP,x=220,y=560,w=640,h=200,
               hls=[(T_REP,BND[6]-0.4,[BAL])])
        reply_card(im,340,800,300,160,g,T_REP,'pen','Tulisan')
        reply_card(im,680,800,300,160,g,T_AUD,'mic','Suara')
    return im

# ------------------------------------------------------------------ S6  L1 PIP navy: Bantuan Saya
def S6(g):
    ts=BND[6]; im=bg4(g,'navy')
    htxt(im,'Bantuan Saya',540,HY,64,g,ts+0.08)
    wide(im,g,ts,sshot('bantuan',V_BANT,[(ts+0.65,BND[7]-0.4,[BANT])],(),g))
    mark(im,g,ts+0.65,BND[7]-0.4,BANT,'box')
    t_save=lw(14,'tersimpan')
    if g>=t_save:
        recipe_paper(im,820,560,96,g,t_save,rot=-5)
        pp=panel(im,540,880,560,190,g,t_save+0.15,fill=LIFT)
        if pp:
            L,x,y,a=pp; d=ImageDraw.Draw(L)
            d.text((280,68),'Pertanyaanmu tersimpan',font=font(34,'Bold'),fill=WHITE,anchor='mm')
            d.text((280,128),'riwayat di Bantuan Saya',font=font(28,'Medium'),fill=SOFT,anchor='mm')
            LY.note('card','tersimpan',(x,y,x+560,y+190),g); pa_sh(im,L,x,y,a)
    return im

# ------------------------------------------------------------------ S7  L1 plum: one question helps many residents
def S7(g):
    ts=BND[7]; im=bg4(g,'plum')
    htxt(im,'Satu tanya, banyak terbantu',540,HY,56,g,ts+0.08)
    pp=panel(im,540,560,500,210,g,ts+0.08,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        glyph(d,'q',68,105,36,YEL,LIFT)
        d.text((132,92),'pertanyaanmu',font=font(32,'Bold'),fill=WHITE,anchor='lm')
        d.text((132,142),'kata yang sama',font=font(28,'Medium'),fill=SOFT,anchor='lm')
        LY.note('card','tanya',(x,y,x+500,y+210),g); pa_sh(im,L,x,y,a)
    who=[('ibnul',200,930,0),('napi',380,1000,1),('santri',560,1000,0),('rino',740,930,1)]
    for i,(c,x,y,fl) in enumerate(who):
        t0=ts+0.25+i*0.55
        dotted(im,(540,770),(x,y-110),g,t0,dur=0.6)
        if g>=t0:
            hd=_head(c,'smile',175,fl,1.0)
            nod=5*math.sin((g-t0)*4.5) if g>=lw(15,'menolong')+i*0.4 else 0
            pa(im,hd,int(x-hd.width/2),int(y-hd.height+nod),cl((g-t0)/0.25))
            LY.note('card','warga_'+c,(x-hd.width//2,y-hd.height,x+hd.width//2,y),g)
            if g>=t0+0.5: glyph(ImageDraw.Draw(im,'RGBA'),'check',x+66,y-150,18,GREEN,(48,24,86))
    return im

# ------------------------------------------------------------------ S8  L3 sun: BETUL APA BETUL?
BETUL_T=lt(16,1)+0.15
def S8(g):
    im=bg4(g,'sun')
    betul(im,g,lw(16,'Betul'),BETUL_T)
    return im

# ------------------------------------------------------------------ S9  L4 split maroon (serious): privacy in Chat
def S9(g):
    ts=BND[9]; im=bg4(g,'maroon')
    hswap(im,[(ts+0.08,'Chat itu publik',62),(lw(19,'Tanya')-0.08,'Tanya katanya saja',58)],540,HY,g)
    t_warn=lw(18,'publik'); t_no=lw(18,'Jangan'); t_lock=lw(18,'pribadi')
    split_scr(im,g,ts,sshot('chat',V_CHAT,[(t_warn-0.1,BND[10]-0.4,[WARN])],(),g))
    mark(im,g,t_warn-0.1,BND[10]-0.4,WARN,'box')
    if g>=t_warn:
        pt=phone_pt((WARN[0]+WARN[2])/2,(WARN[1]+WARN[3])/2)
        if pt: loupe(im,'chat',WARN,g,t_warn,BND[10]-0.4,472,1000,scale=2.2,src='phone')
    if g<t_lock:
        pp=panel(im,200,600,240,190,g,lw(17,'nomor'),fill=LIFT)
        if pp:
            L,x,y,a=pp; d=ImageDraw.Draw(L)
            phn=PR.get('smartphone',52)
            L.alpha_composite(phn,(120-phn.width//2,18))
            d.text((120,132),'08xx-xxxx',font=font(32,'Bold'),fill=WHITE,anchor='mm')
            if g>=t_no:
                d.line((36,46,204,164),fill=RED2,width=12); d.line((204,46,36,164),fill=RED2,width=12)
            LY.note('card','nomor_hp',(x,y,x+240,y+190),g); pa_sh(im,L,x,y,a)
    if g>=t_lock: disc(im,160,820,62,g,t_lock,'lock','PRIBADI',col=YEL,ring=YEL)
    if g>=lt(17,0.05): say(im,'Di Chat boleh kirim nomor HP?',g,lt(17,0.05),lt(17,1),w=430)
    return im

# ------------------------------------------------------------------ S10  L3 sun: KEPROK ATUH!
def S10(g):
    ts=BND[10]; t_kep=lw(21,'Keprok')
    im=bg4(g,'sun'); confetti(im,g,t_kep)
    logo_w(im,540,300,190,g,ts+0.05,(ts+0.45,0.8))
    bigchip(im,'KEPROK ATUH!',600,g,t_kep,88)
    crowd(im,g,[t_kep+0.08,t_kep+0.58],1000,claps=(t_kep,CTA_T))
    return im

# ------------------------------------------------------------------ S11  CTA with loop to the hook's recipe paper
CTA=dict(screen=lambda: sshot('home',V_HOME0),confetti_t=lw(21,'Keprok'),
         title='Tanya di Ruang Diskusi',title_t=lw(22,'Bingung')-0.05,
         chip='SambasKu',chip_t=lw(22,'Sambasku')-0.05,
         comment=(lw(23,'Kamu'),lw(23,'tulis'),'Tulisan atau','rekaman suara?'),
         loop=dict(draw=hook_draw))
def S11(g): return cta_card(g)
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11]

TRANS={1:'match',2:'whip',3:'stack',4:'cut',5:'match',6:'iris',7:'match',8:'sweep',9:'glitch',10:'cut',11:'stack'}
SFX=[
 [0.05,'whoosh',-8],[lw(0,'nenek'),'pop',-6],[lw(2,'jadi'),'thump',-4],[lt(2,1)+0.05,'crowd_laugh',-4],
 [lw(4,'ketuk')+0.15,'tap',-4],[lw(4,'ruang'),'blip',-4],
 [lw(7,'ngobrol'),'pop',-6],[lw(7,'Ruang'),'pop',-6],[lt(6,0.05),'blip',-6],
 [lw(8,'ketuk')+0.2,'tap',-4],[lw(9,'foto')+0.35,'tap',-2],
 [T_JAH-0.35,'riser',-8],[T_JAH,'chime',0],[lt(11,1)+0.1,'crowd_wow',0],
 [lw(12,'Rekam')+0.15,'tap',-4],[lw(12,'suaramu'),'pop',-6],
 [T_REP,'pop',-6],[T_AUD,'pop',-6],
 [lw(14,'tersimpan'),'tick',-4],[BETUL_T,'crowd_betul',0],
 [lt(17,0.1),'blip',-6],[lw(18,'Jangan'),'blip',-6],[lw(18,'pribadi'),'thump',-4],
 [lw(21,'Keprok'),'claps',0],[lw(21,'Keprok')+0.2,'crowd_cheer',0],
 [CTA_T+0.35,'swell',0],[DUR-0.55,'stamp',-4],
]
COVER=dict(title=['Resep nenek,','bacanya gimana?'],chip='Ruang Diskusi',bg='sun',
           screen=lambda: sshot('home',V_HOME0),pose='gufron_point',t=13.7)

kit(globals(), 'scene_main')
