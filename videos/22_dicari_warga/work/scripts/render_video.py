"""Episode 22_dicari_warga: knobs + scenes only. Helpers, render loop and CLI come from content_video/engine
(scene_kit.py / scene_main.py: read their docstrings, do not copy them here). Run from videos/22_dicari_warga/:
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
import props as PR

# ------------------------------------------------------------------ narration and screens
# Narration = Tuan's ElevenLabs take (one composed file, 89.00 s: Mamaguf + Ibnul + Arman + Enggar); tighten saved 0.0 s.
# asr.json: Whisper turbo; "Makoliina!" split into MAQOLI + INA!, "Idnul"/"Disarin"/"kamu" fixed to the script words
# (asr_whisper.json = Whisper as it was). speakers.py 1,3,16,27 ibnul, 6,21 arman, 12 enggar.
# Screens: no recording from Tuan yet (requirement.md), so the four app screens are REDRAWN (engine/mockui.py) with the
# exact ARB text and the widget layout (word_list_page.dart empty state, search_miss_list_page.dart with the real hero
# mobile/assets/images/search_miss/hero.webp, the FTileGroup action sheet, contribute_page.dart with the lemma filled
# and its spell-correction header). The list rows are the live public list (api.sambasku.com/api/v1/search-misses,
# 2026-12-24, top 12, direction + hit_count as served). Beranda = the cropped real screenshot from 21 (menu only).
HERO_ART = os.path.join(_d, '..', 'mobile', 'assets', 'images', 'search_miss', 'hero.webp')
MISS = [('geram','lemma',5),('sekok','lemma',5),('mengesat','translation',4),('kasum','lemma',4),('sikup','lemma',4),
        ('kump','lemma',4),('tulat','lemma',4),('gagah','lemma',4),('loke','lemma',4),('sarapan','translation',4),
        ('padduk','lemma',4),('palir','lemma',4)]
WORD = 'sekok'                                       # the word Ibnul searched (row 2 of the live list, Sambas -> Indonesia)
def _sub(d,n): return ('Indonesia -> Sambas' if d=='translation' else 'Sambas -> Indonesia')+' · %d× dicari'%n
def make_mocks():
    """write the redrawn screens into input/ once (delete a file to redraw it); text from ../mobile/lib/l10n/app_id.arb"""
    import mockui as MU
    T=MU.TYPE
    def want(n): return not os.path.exists(C.IN+n)
    if want('mock_cari_kosong.png'):                 # dictWordListHeaderTitle, dictLangSambas, dictNoMatchFor, dictNotInDictionary
        m=MU.Mock(); m.status(); y=m.header('Cari kata',actions=('filter',))
        m.field(y+4,value=WORD,prefix='Sambas',clear=True,focus=True)
        cy=330; m.icon('list',180,cy,40,m.t['muted_fg'])
        m.runs(180,cy+40,'Tidak ada kata untuk "%s"'%WORD,T['md'],m.t['fg'],'Regular','c')
        yy=m.wrap(180,cy+54,'Belum ada di kamus. Usulkan supaya bisa dicari orang lain.',290,T['sm'],m.t['muted_fg'],anchor='c')
        yy=m.button(yy+12,'Usul kata ini'); yy=m.button(yy+8,'Koreksi ejaan','outline'); m.button(yy+8,'Coba lagi','outline',icon='retry')
        m.save(C.IN+'mock_cari_kosong.png')
    def listing():                                   # searchMissTitle, searchMissHeroSubtitle, searchMissHint, rows
        m=MU.Mock(); m.status(); y=m.header('Dicari warga')
        y=m.cover(y+8,Image.open(HERO_ART),'Dicari warga','Kata-kata yang dicari warga tapi belum ada di kamus.')
        y=m.wrap(12,y+12,'Pilih kata yang warga cari tapi belum ada, nanti form usulannya terbuka.',336,T['sm'],m.t['muted_fg'])+12
        for i,(w_,d_,n_) in enumerate(MISS):
            if i: m.divider(y)
            y=m.row(y,w_,_sub(d_,n_))
            if y>790: break
        return m
    if want('mock_dicari_warga.png'): listing().save(C.IN+'mock_dicari_warga.png')
    if want('mock_sheet_aksi.png'):                  # _openMissActions: term + subtitle, dictProposeThisWord, dictCorrectSpellingCta
        m=listing(); m.dim(); m.sheet([(WORD,_sub('lemma',5)),('Usul kata ini',None),('Koreksi ejaan',None)])
        m.save(C.IN+'mock_sheet_aksi.png')
    def form(spell):                                 # contributeTitle / contributeSpellCorrectTitle, fields in build order
        m=MU.Mock(); m.status(); y=m.header('Koreksi ejaan' if spell else 'Usulkan',actions=('reset',))
        m.d.rounded_rectangle((16*3,(y+8)*3,344*3,(y+68)*3),radius=24,outline=(52,52,52),width=3)
        if spell:
            m.runs(30,y+28,'Yang kamu ketik: %s'%WORD,T['sm'],m.t['fg'],'Medium')
            m.runs(30,y+48,'Ejaan yang benar',T['xs'],m.t['muted_fg'])
        else:
            m.runs(30,y+28,'Usulkan banyak sekaligus',T['sm'],m.t['fg'],'Medium')
            m.wrap(30,y+40,'Isi beberapa kata dan terjemahan dalam satu layar',290,T['xs2'],m.t['muted_fg'],lh=1.3)
            m.icon('chev',330,y+38,16,m.t['muted_fg'])
        y+=84; m.runs(16,y+8,'Cara mengisi',T['sm'],m.t['muted_fg'],'Medium'); y+=26
        y=m.field(y,value=None if spell else WORD,hint='Isi kata, peribahasa, atau ungkapan',label='Kata / ungkapan Sambas *',focus=spell)
        if not spell:
            y=m.wrap(16,y+4,'Kata belum terdaftar di kamus. Silakan lanjut kirim usulan.',328,T['xs'],(74,222,128),lh=1.35)
        y=m.field(y+10,label='Pelafalan (opsional)')
        y=m.field(y+14,hint='Satu kata/frasa setara di Indonesia',label='Terjemahan Indonesia *',w=290)
        m.icon('book',330,y-22,20,m.t['fg'])
        m.runs(16,y+14,'Tekan icon buku untuk mencari definisi di KBBI',T['xs'],m.t['muted_fg'])
        m.button(782-34-44,'Kirim Usulan',w=328,x=16,h=44)
        return m
    if want('mock_form_usul.png'): form(False).save(C.IN+'mock_form_usul.png')
    if want('mock_form_koreksi.png'): form(True).save(C.IN+'mock_form_koreksi.png')
make_mocks()

# ------------------------------------------------------------------ knobs (defaults in scene_kit.py, bottom)
BG_GRID='lines'
# mood per scene: 0 maroon, 1 navy, 2 plum, 3 sun, 4 teal, 5 navy, 6 plum, 7 teal, 8 maroon, 9 navy, 10 teal, 11 maroon,
# 12 sun. layout: 0 L1 poster, 1 L6 (PIP), 2 L4 split, 3 L3 kinetic, 4 L2 (no headline, PIP), 5 L6 (PIP + loupe),
# 6 L4 split (Enggar left, phone right), 7 L6 (PIP), 8 L5 close-up (joke), 9 L1 flow (presenter in the PIP circle), 10 L3 (BETUL), 11 L4 split,
# 12 KEPROK + CTA. Beat 8 of the plan became two scenes (7 form, 8 joke) so the form reads on the wide phone.
CTA_T=77.02                       # iris into the closing card: the pause before "Cek Dicari warga"
SUN={3,12}
PIP={1,4,5,7,9}
BETUL_T=63.03                     # the crowd answers in the 2.81 s after "BETUL APA BETUL?"
T_WOW=24.80                       # crowd wow after MAQOLI INA (short gap: it rides under "Kata yang")
T_LAUGH=9.95                      # crowd laugh after "Ditelan bumi?"
HOLD=[]
MUSIC_DIP=[(9.3,10.5),(23.2,25.0),(62.8,65.0),(75.5,76.9)]   # laugh, MAQOLI + wow, BETULLL, KEPROK
SFX_MAX_PM=38
CAP_KEEP=[1.0,85.0]               # Ibnul's hook line (no bubble in the first 2 s, audit A2) and his closing question (CTA card)
DUO=[(0.0,10.1),(17.4,23.3),(34.9,37.7),(47.2,49.25),(65.45,68.4)]   # Ibnul, Arman, Enggar, Ibnul (hobi), Arman (aneh-aneh)
READ=[]
CROWD_FRONT=[('baim',0),('napi',1),('santri',0),('rino',1)]           # BETUL / KEPROK crowd: not the four in this video
CROWD_BACK=[('napi',0),('baim',1),('santri',1)]
CUES=mk_cues([(0.0,'gufron_arms',0),(3.96,'gufron_open',0),(7.4,'gufron_think',1),(10.33,'gufron_point',0),
    (12.81,'gufron_open',0),(14.06,'gufron_point',0),(17.5,'gufron_arms',1),(20.49,'gufron_open',0),(23.65,'gufron_point',0),
    (25.16,'gufron_open',0),(28.48,'gufron_point',0),(31.65,'gufron_open',0),(35.0,'gufron_arms',1),(37.66,'gufron_point',0),
    (41.61,'gufron_open',0),(43.81,'gufron_think',0),(45.55,'gufron_point',0),(47.2,'gufron_arms',1),(51.11,'gufron_open',0),
    (54.8,'gufron_point',0),(58.56,'gufron_open',0),(61.8,'gufron_point',0),(65.6,'gufron_arms',1),(68.43,'gufron_open',0),
    (71.81,'gufron_point',0),(73.55,'gufron_open',0),(75.86,'gufron_point',0),(77.28,'gufron_open',0),(81.21,'gufron_point',0),
    (84.3,'gufron_arms',0)])
LCUES=mk_cues([(0.0,'ibnul_open',1),(7.4,'ibnul_think',1),(17.4,'arman_think',1),(34.9,'enggar_open',1),
    (47.2,'ibnul_point',1),(65.45,'arman_point',1)])
REACT=[(9.7,'laugh'),(16.3,'sparkle'),(23.86,'jump'),(27.2,'sparkle'),(37.66,'sparkle'),(42.8,'sparkle'),(49.6,'laugh'),
       (55.2,'sparkle'),(60.5,'jump'),(70.3,'sparkle'),(74.7,'sparkle'),(80.2,'sparkle')]
LREACT=[(2.92,'shock'),(9.3,'confused'),(18.6,'confused'),(35.3,'sparkle'),(49.3,'laugh'),(66.3,'confused')]
PUNCH=[(2.92,0.04),(9.4,0.035),(23.86,0.045),(30.4,0.03),(37.66,0.035),(49.42,0.035),(55.14,0.03),(61.9,0.03),(71.98,0.035)]

# ------------------------------------------------------------------ 22: pieces
LIFT=(36,58,128,236)              # drawn panels a touch lighter than the app so comp_audit reads them as content (note 16)
def obj(im,kind,cx,cy,w,al=1.0,rot=0.0,**kw):
    """a props.py object at a canvas point, optional tilt (paper plane, magnifier)"""
    if al<=0.01 or w<8: return
    L=PR.get(kind,int(w),**kw)
    if abs(rot)>0.3: L=L.rotate(rot,resample=Image.BICUBIC,expand=True)
    pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2),al)
def wcard(im,txt,cx,cy,w,al=1.0,rot=0.0,fill=LIFT,tc=WHITE,sz=None):
    """a word card (glass pill with the searched word): the object that travels through the story"""
    if al<=0.01 or w<20: return
    h=int(w*0.36); L=glass(int(w),h,int(h*0.32),fill).copy(); d=ImageDraw.Draw(L)
    d.text((L.width//2,h//2),txt,font=_fit(txt,sz or int(h*0.5),w-30),fill=tc,anchor='mm')
    if abs(rot)>0.3: L=L.rotate(rot,resample=Image.BICUBIC,expand=True)
    pa_sh(im,L,int(cx-L.width/2),int(cy-L.height/2),al)
    LY.note('card','word',(int(cx-L.width/2),int(cy-L.height/2),int(cx+L.width/2),int(cy+L.height/2)),g_now[0])
g_now=[0.0]
def mag_path(g):
    """frame-0 sweep of the big magnifier over the search screen (hook and the CTA loop-back)"""
    return 472+230*math.sin(g*1.9+0.9), 760+40*math.sin(g*3.1)

# screens (OCR targets, never typed numbers)
# menu chips: labels are two-line icon captions OCR misses; rects proven with locate.py check (reads back 'Cari Kata' /
# 'Dicari warga'), taps on the icon centres
CARI=(16,160,90,276); CARI_TAP=(53,196)
DCW=(262,160,336,276); DCW_TAP=(299,196)
V_HOME=(view_on('kamus',span(CARI,DCW),zoom=1.6,wide=True)[0],92,1.6)   # top just above the wordmark (camera, not a marker)
NOTIN=ui('kosong','Belum ada di kamus.')
USUL0=ui('kosong','Usul kata ini'); USUL0_TAP=LOC.centre(USUL0)
V_KOS=view_on('kosong',span(NOTIN,USUL0),zoom=1.2,frac=0.4,wide=True)
HEROSUB=ui('list','Kata-kata yang dicari warga')
SUBL=ui('list','Sambas » Indonesia - 5x dicari',nth=1)            # the sekok row subtitle: direction + count (OCR reads the arrow as »)
WRD=ui('list',WORD); ROW_TAP=LOC.centre(WRD); ROWT=span(WRD,SUBL)
V_LIST=view_on('list',HEROSUB,frac=0.35,wide=True)
V_ROWS=view_on('list',ROWT,zoom=1.4,frac=0.4,wide=True)
V_ROWS6=view_on('list',ROWT,zoom=1.6,frac=0.4)
SH_USUL=ui('sheet','Usul kata ini',mode='text',pad=14); SH_USUL_TAP=LOC.centre(SH_USUL)
SH_KOR=ui('sheet','Koreksi ejaan',mode='text',pad=14); SH_KOR_TAP=LOC.centre(SH_KOR)
V_SHEET=view_on('sheet',span(ui('sheet',WORD,nth=1,mode='text'),SH_KOR),zoom=1.6,frac=0.4)
V_SHEETW=view_on('sheet',span(ui('sheet',WORD,nth=1,mode='text'),SH_KOR),zoom=1.4,frac=0.4,wide=True)
LEMMA=ui('form',WORD,mode='text',pad=16); LABEL=ui('form','Kata / ungkapan Sambas',mode='text',pad=8)   # the filled lemma field
V_FORM=view_on('form',span(LABEL,LEMMA),zoom=1.4,frac=0.35,wide=True)
TYPED=ui('koreksi','Yang kamu ketik: sekok',mode='text',pad=12); V_KOR=view_on('koreksi',TYPED,zoom=1.4,frac=0.3,wide=True)

# ------------------------------------------------------------------ S0  0 - 10.15  IBNUL: Ketua, aku cari kata di kamus, hasilnya kosong! / Kosong itu justru awal cerita, Ibnul. / IBNUL: Terus pencarianku ke mana? Ditelan bumi?  (L1 poster)
# beats: 0 magnifier already sweeping over the search field + CARI KATA, 2.46 HASILNYA, 2.92 KOSONG? + camera drops to the
# empty state + '?' bubble, 3.96 magnifier settles, 5.52 AWAL CERITA tag, 7.5 Ibnul bubble, 8.32 the word card lifts off
# the screen, 9.32 the floor cracks open on the right and the card falls in (ditelan bumi), 9.95 crowd laughs
T_HAS=wt('hasilnya'); T_KOS=wt('kosong.'); T_AWAL=wt('awal'); T_TELAN=wt('telan'); T_TERUS=wt('terus')
B0=(84,560,866,1040); HOLE=(690,1010)                            # 866: room for the 9 px shake
KS0=[(0.0,(540,420,0.9)),(T_KOS-0.25,(540,420,0.9)),(T_KOS+0.25,(540,1200,0.9))]
def hook_draw(im,g,t0):
    """frame 0 / loop-back: the magnifier sweeping"""
    p=eb((g-t0)/0.4)
    if p<0.02: return
    x,y=mag_path(g); obj(im,'magnifier',x,y,int(330*cl(p,0.05,1.08)),cl(p*2),8*math.sin(g*2.2))
def S0(g):
    g_now[0]=g; im=bg4(g,'maroon')
    kwords(im,[[('CARI',-0.1),('KATA',0.25)],[('HASILNYA',T_HAS),('KOSONG?',T_KOS)]],540,330,86,g,keys={'KOSONG?'})
    sh=int(9*math.sin(g*47)*math.exp(-((g-T_TELAN-0.15)/0.25)**2)) if g>T_TELAN-0.6 else 0
    picwin(im,V2.src('kosong'),g,KS0,(B0[0]+sh,B0[1],B0[2]+sh,B0[3]),-0.3)
    LY.note('card','search',B0,g)
    if T_KOS+0.3<=g: qbubble(im,790,640,g,T_KOS+0.3,58)
    if g<T_AWAL:                                                   # the magnifier searches, then settles
        x,y=mag_path(g); stop=cl((g-(T_KOS+0.6))/0.6); x=x+(330-x)*eio3(stop); y=y+(760-y)*eio3(stop)
        obj(im,'magnifier',x,y,330,1.0,8*math.sin(g*2.2)*(1-stop))
    elif g<T_AWAL+0.3: obj(im,'magnifier',330,760,int(330*(1-eio3((g-T_AWAL)/0.3))),1-cl((g-T_AWAL)/0.3))
    if g<T_TERUS: ctag(im,'AWAL CERITA',472,1000,g,T_AWAL-0.05,YEL,INK,48)
    if g>=T_TERUS+0.8:                                             # ditelan bumi: the card drops into a crack in the floor
        hx,hy=HOLE; u=cl((g-(T_TELAN-0.15))/0.25)
        if u>0:
            d=ImageDraw.Draw(im,'RGBA'); rx=int(160*eb(u)); ry=int(38*eb(u))
            if rx>8:
                d.ellipse((hx-rx,hy-ry,hx+rx,hy+ry),fill=(8,4,8,255),outline=(150,50,70,255),width=6)
                for a in (-0.9,-0.3,0.4,1.0):
                    d.line((hx+rx*0.9*math.cos(a),hy+ry*math.sin(a),hx+rx*1.3*math.cos(a),hy+ry*1.9*math.sin(a)),fill=(150,50,70,255),width=6)
            LY.note('card','hole',(hx-170,hy-75,hx+170,hy+75),g)
        f=cl((g-T_TELAN)/0.55); lift=eoe(cl((g-T_TERUS-0.8)/0.4))
        cy=800-80*lift+(hy-720)*f*f; w=320*(1-0.55*f*f)
        if f<1: wcard(im,WORD,hx,cy,w,1.0-0.6*f,10*math.sin(g*9)*f,sz=64)
    say(im,'Terus pencarianku ke mana? Ditelan bumi?',g,T_TERUS-0.1,wt('bumi.',9,end=True),w=430)
    return im
# ------------------------------------------------------------------ S1  10.15 - 17.38  Muridku sekalian, buka Kamus, ketuk Cari Kata. / Kalau nggak ada, muncul tombol Usul kata ini.  (L6, PIP; match: the magnifier lands on the Cari Kata chip)
# beats: 10.15 magnifier flies to the chip, 10.33 title, 11.7 box on Cari Kata, 12.81 title swaps, 13.55 tap, 13.85 push to
# the search screen, 14.06 title swaps, 14.44 box + loupe on "Belum ada di kamus", 15.74 title + box on the button,
# 16.7 tap Usul kata ini, 16.8 burst
T_BUKA=wt('buka'); T_KETUK1=wt('ketuk',12.5); T_TAP1=wt('kata.',13.3)+0.05; T_NAV1=T_TAP1+0.3
T_KAL1=wt('kalau',14); T_ADA1=wt('ada,',14.3); T_TOMB=wt('tombol'); T_TAP1B=wt('kata',16.4)+0.1
def S1(g):
    ts=BND[1]; g_now[0]=g; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Buka Kamus',66),(T_KETUK1-0.1,'Ketuk Cari Kata',62),(T_KAL1-0.1,'Kalau nggak ada?',62),
              (T_TOMB-0.1,'Usul kata ini',66)],540,HY,g)
    fa=lambda: sshot('kamus',V_HOME,(),[(T_TAP1,CARI_TAP)],g)
    fb=lambda: sshot('kosong',V_KOS,(),[(T_TAP1B,USUL0_TAP)],g)
    mphone(im,g,ts,vnav(g,T_NAV1,fa,fb,'push',0.3),taps=[T_TAP1,T_TAP1B])
    if g<T_NAV1: mark(im,g,T_BUKA,T_NAV1-0.05,CARI,'box')
    else:
        mark(im,g,T_KAL1,T_TOMB-0.05,NOTIN,'box')
        mark(im,g,T_TOMB,BND[2]-0.05,USUL0,'box')
    # comp_audit: 17 % at 14.5 s, the redrawn search screen is the app's dark theme (note 16); loupe + PIP already max
    loupe(im,'kosong',NOTIN,g,T_KAL1+0.1,T_TOMB-0.1,520,1010,scale=2.4,maxw=640,src='phone')   # over the lower buttons, not the line above
    pt=phone_pt(*CARI_TAP)                                         # None while the phone is not drawn yet (scene start)
    if g<ts+0.6 and pt:                                            # match: the hook's magnifier lands on the chip
        u=eio3((g-ts)/0.6); tx,ty=pt; x0,y0=330,760
        obj(im,'magnifier',x0+(tx-x0)*u,y0+(ty-y0)*u,int(330-(330-110)*u),1-cl((u-0.75)/0.25))
    burst(im,540,640,g,T_TAP1B+0.1,12,240)
    return im
# ------------------------------------------------------------------ S2  17.38 - 23.43  ARMAN: Kalau aku nggak tahu artinya, Ketua? / Tenang, pencarianmu nggak sia-sia.  (L4 split)
# beats: 17.4 left: Arman's question panel, right: the empty search card, 17.55 Arman bubble, 18.76 '?' bubble, 20.49
# title swaps + the card folds, 21.2 it is a paper plane, 22.26 NGGAK SIA-SIA tag, the plane revs up
T_TAHU2=wt('tahu',18.5); T_TEN=wt('tenang'); T_SIA=wt('nggak',22)
def S2(g):
    ts=BND[2]; g_now[0]=g; im=bg4(g,'plum')
    hswap(im,[(ts+0.1,'Nggak tahu artinya?',60),(T_TEN-0.1,'Tenang, nggak sia-sia',58)],540,HY,g)
    pp=panel(im,262,580,340,360,g,ts+0.05,fill=LIFT)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((170,270),'artinya?',font=font(50,'Bold'),fill=YEL,anchor='mm')
        d.text((170,322),'nggak tahu',font=font(34,'Bold'),fill=SOFT,anchor='mm')
        LY.note('card','tanya',(x,y,x+340,y+360),g); pa_sh(im,L,x,y,a)
    if g>=T_TAHU2: qbubble(im,262,690,g,T_TAHU2,70)
    fold=eio3((g-T_TEN)/0.7) if g>=T_TEN else 0.0                 # the empty card folds into a paper plane
    if fold<1:
        pp=panel(im,690,580,360,360,g,ts+0.15,fill=LIFT,al=1-fold)
        if pp:
            L,x,y,a=pp; d=ImageDraw.Draw(L)
            d.text((180,90),WORD,font=font(64,'Bold'),fill=WHITE,anchor='mm')
            d.text((180,190),'Belum ada',font=font(38,'Bold'),fill=SOFT,anchor='mm')
            d.text((180,240),'di kamus',font=font(38,'Bold'),fill=SOFT,anchor='mm')
            if fold>0: L=L.resize((max(8,int(360*(1-0.8*fold))),max(8,int(360*(1-0.85*fold)))))
            LY.note('card','kosong',(x,y,x+360,y+360),g); pa_sh(im,L,int(690-L.width/2),int(760-L.height/2),a)
    if fold>0.3:
        rev=math.sin(g*30)*4*cl((g-T_SIA)/0.3) if g>T_SIA else 0
        obj(im,'paperplane',690+rev,760,int(360*eb(cl((fold-0.3)/0.7))),cl((fold-0.3)*3),-8+rev)
    ctag(im,'NGGAK SIA-SIA',690,960,g,T_SIA-0.05,YEL,INK,42)
    say(im,'Kalau aku nggak tahu artinya, Ketua?',g,17.55,wt('ketua.',19.5,end=True),w=430)
    return im
# ------------------------------------------------------------------ S3  23.43 - 24.96  MAQOLI INA!  (L3, sun)
# beats: 23.45 the plane loops in, 23.86 chip + burst, 24.3 the plane streaks across, 24.8 crowd wow
T_MAQ=wt('maqoli')
def S3(g):
    ts=BND[3]; g_now[0]=g; im=bg4(g,'sun')
    u=(g-ts)/(BND[4]-ts)
    obj(im,'paperplane',140+800*eio3(u),900-420*u+40*math.sin(u*9),240,1.0,-14+10*math.sin(u*7))
    bigchip(im,'MAQOLI INA!',620,g,T_MAQ,96)
    burst(im,472,620,g,T_MAQ,16,340)
    return im
# ------------------------------------------------------------------ S4  24.96 - 31.50  Kata yang nggak ketemu masuk daftar Dicari warga. / Di beranda Kamus, ketuk Dicari warga.  (L2, PIP; match: the plane lands on the chip)
# beats: 24.96 phone on the menu, the plane flies in, 26.44 it lands on Dicari warga + box, 27.12 chip tag, 28.58 menu
# stays boxed, 30.5 tap, 30.8 push to the Dicari warga page, 31.15 box on the hero subtitle + tag swaps
T_MASUK=wt('masuk'); T_DAF=wt('dicari',27); T_BER=wt('beranda'); T_TAP4=wt('dicari',30.2)+0.1; T_NAV4=T_TAP4+0.3
def S4(g):
    ts=BND[4]; g_now[0]=g; im=bg4(g,'teal')
    fa=lambda: sshot('kamus',V_HOME,(),[(T_TAP4,DCW_TAP)],g)
    fb=lambda: sshot('list',V_LIST)
    mphone(im,g,ts,vnav(g,T_NAV4,fa,fb,'push',0.3),taps=[T_TAP4])
    pt=phone_pt(*DCW_TAP)
    if g<T_NAV4 and pt:
        tx,ty=pt
        if g<T_MASUK+0.35:                                         # the plane from MAQOLI lands on the chip
            u=eio3((g-ts)/(T_MASUK+0.35-ts)); x0,y0=860,600
            obj(im,'paperplane',x0+(tx-x0)*u,y0+(ty-60-y0)*u-80*math.sin(u*math.pi),int(240-130*u),1.0,-20+30*u)
        elif g<T_MASUK+0.7: obj(im,'paperplane',tx,ty-60,110,1-cl((g-T_MASUK-0.35)/0.35))
    if g<T_NAV4: mark(im,g,T_MASUK+0.3,T_NAV4-0.05,DCW,'box')
    if g>=T_NAV4: mark(im,g,T_NAV4+0.35,BND[5]-0.4,HEROSUB,'box')   # gone before the next phone takes over (marks map to the last phone)
    if g<T_NAV4+0.2: ctag(im,'Dicari warga',540,480,g,T_DAF-0.05,YEL,INK,52)
    else: ctag(im,'kata yang belum ada',540,480,g,T_NAV4+0.2,YEL,INK,44)
    return im
# ------------------------------------------------------------------ S5  31.50 - 34.90  Lengkap dengan arah dan berapa kali dicari.  (L6, PIP + loupe)
# beats: 31.5 camera on the rows, 32.34 box on the sekok row subtitle + loupe, 33.2 title swaps (count), 34.24 the loupe pulses
T_ARAH=wt('arah'); T_BRP=wt('berapa'); T_DIC5=wt('dicari.',34)
def S5(g):
    ts=BND[5]; g_now[0]=g; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Ada arahnya',66),(T_BRP-0.1,'Berapa kali dicari',62)],540,HY,g)
    mphone(im,g,ts,sshot('list',V_ROWS),slide=False)
    mark(im,g,T_ARAH-0.05,BND[6]-0.4,SUBL,'box')
    ctag(im,'arah',330,520,g,T_ARAH-0.05,YEL,INK,40); ctag(im,'berapa kali',720,520,g,T_BRP-0.05,YEL,INK,40)
    # comp_audit: the list is the app's dark theme (note 16); the loupe + chips are the content here
    loupe(im,'list',SUBL,g,T_ARAH+0.15,BND[6]-0.4,540,640,scale=1.6,maxw=780,src='phone')
    return im
# ------------------------------------------------------------------ S6  34.90 - 41.39  ENGGAR: Yang tahu artinya bisa bantu, Ketua? / Tepat! Ketuk katanya, pilih Usul kata ini.  (L4 split: Enggar left, phone)
# beats: 34.9 phone on the list, 35.0 Enggar bubble, 37.66 TEPAT! sticker + title, 38.66 box on the row, 39.14 tap,
# 39.44 the sheet opens, 40.22 title + box on Usul kata ini, 40.91 tap
T_TEP=wt('tepat,'); T_KET6=wt('ketuk',38); T_TAP6=wt('katanya.')+0.1; T_NAV6=T_TAP6+0.3; T_PIL6=wt('pilih',39.5)
T_TAP6B=wt('ini.',40.5)+0.05
def S6(g):
    ts=BND[6]; g_now[0]=g; im=bg4(g,'plum')
    hswap(im,[(ts+0.1,'Yang tahu bisa bantu?',58),(T_TEP-0.1,'Ketuk katanya',64),(T_PIL6-0.1,'Pilih Usul kata ini',58)],540,HY,g)
    fa=lambda: sshot('list',V_ROWS6,(),[(T_TAP6,ROW_TAP)],g)
    fb=lambda: sshot('sheet',V_SHEET,(),[(T_TAP6B,SH_USUL_TAP)],g)
    mphone(im,g,ts,vnav(g,T_NAV6,fa,fb,'sheet',0.35),taps=[T_TAP6,T_TAP6B])
    if g<T_NAV6: mark(im,g,T_KET6-0.05,T_NAV6-0.05,WRD,'box')
    else: mark(im,g,T_PIL6,BND[7]-0.4,SH_USUL,'box')
    sticker(im,'TEPAT!',780,640,g,T_TEP-0.05,8,GREEN,WHITE,54,t_out=T_KET6+0.4)
    say(im,'Yang tahu artinya bisa bantu, Ketua?',g,35.0,wt('ketua?',36.6,end=True),w=430)
    return im
# ------------------------------------------------------------------ S7  41.39 - 47.22  Formnya langsung terisi. / Kalau ejaannya keliru, pilih Koreksi ejaan.  (L6, PIP)
# beats: 41.4 the form slides in, 42.12 box on the filled field, 42.78 TERISI tag + burst, 43.81 title swaps, back to the
# sheet (fade), 45.55 title + box on Koreksi ejaan, 46.51 tap, 46.86 push to the spell form + box on "Yang kamu ketik"
T_LANG=wt('langsung'); T_TER=wt('terisi.'); T_EJA=wt('kalau',43.6); T_PIL7=wt('pilih',45.3); T_TAP7=wt('ejaan.',46.3)+0.05
T_NAV7A=T_EJA+0.2; T_NAV7B=T_TAP7+0.35
def S7(g):
    ts=BND[7]; g_now[0]=g; im=bg4(g,'teal')
    hswap(im,[(ts+0.1,'Formnya langsung terisi',58),(T_EJA-0.1,'Ejaannya keliru?',62),(T_PIL7-0.1,'Pilih Koreksi ejaan',58)],540,HY,g)
    fa=lambda: sshot('form',V_FORM)
    fb=lambda: sshot('sheet',V_SHEETW,(),[(T_TAP7,SH_KOR_TAP)],g)
    fc=lambda: sshot('koreksi',V_KOR)
    mphone(im,g,ts,vnav(g,T_NAV7B,lambda: vnav(g,T_NAV7A,fa,fb,'fade',0.3),fc,'push',0.3),taps=[T_TAP7])
    if g<T_NAV7A:
        mark(im,g,T_LANG-0.05,T_NAV7A-0.05,LEMMA,'box')
        ctag(im,'TERISI',540,480,g,T_TER-0.05,GREEN,WHITE,48)
    elif g<T_NAV7B: mark(im,g,T_PIL7-0.05,T_NAV7B-0.05,SH_KOR,'box')
    else: mark(im,g,T_NAV7B+0.3,BND[8]-0.05,TYPED,'box')
    burst(im,540,700,g,T_TER,12,260)
    return im
# ------------------------------------------------------------------ S8  47.22 - 50.89  IBNUL: Salah ketik itu hobiku, Ketua!  (L5 close-up at the punchline)
# beats: 47.25 key row pops (s e k k o k), 47.4 Ibnul bubble, 48.42 wrong keys jump, 49.3 close-up Ibnul laughing (1.2 s)
# + HOBI SALAH KETIK sticker, 50.5 close-up out
T_SAL=wt('salah'); T_KTK=wt('ketik,'); T_HOBI=wt('hobiku'); T_CU=T_HOBI-0.12
def S8(g):
    ts=BND[8]; g_now[0]=g; im=bg4(g,'maroon')
    hswap(im,[(ts+0.1,'Salah ketik?',66)],540,HY,g)
    pp=panel(im,472,580,640,220,g,ts+0.03,fill=LIFT,al=1-cl((g-T_CU)/0.25))
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        for i,ch in enumerate('sekkok'):                           # typo letters jump off a key row (the joke)
            t=T_KTK+0.08*i; dy=-int(44*math.sin(cl((g-t)/0.45)*math.pi)) if g>t else 0
            ok=i<len(WORD) and ch==WORD[i] and i<3
            kx=36+i*96; d.rounded_rectangle((kx,60+dy,kx+84,60+dy+100),radius=16,fill=(255,255,255,50) if ok else (232,58,58,235))
            d.text((kx+42,110+dy),ch,font=font(58,'Bold'),fill=WHITE,anchor='mm')
        LY.note('card','typo',(x,y,x+640,y+220),g); pa_sh(im,L,x,y,a)
    closeup(im,'ibnul','laugh',g,T_CU,T_CU+1.2,472,800,600)
    sticker(im,'HOBI SALAH KETIK',540,1040,g,T_HOBI-0.05,-6,YEL,INK,50)
    say(im,'Salah ketik itu hobiku, Ketua!',g,T_SAL-0.15,T_CU-0.05,w=430)
    return im
# ------------------------------------------------------------------ S9  50.89 - 61.57  Begitu diusulkan, kata itu turun dari daftar. / Setelah disetujui, semua orang bisa menemukannya. / Satu orang mencari, semua dapat jawabannya.  (L1 flow; match: the word card flies into its row)
# beats: 50.9 mini list panel + the word card flies into its row, 51.44 DIUSULKAN tag, 53.04 the row drops out of the
# list, 54.6 title swaps + card centre, 55.14 DISETUJUI stamp, 56.18 people stream in, 57.5 burst, 58.56 title swaps
# + one searcher walks in, 59.8 everyone, 60.64 bulb lights up
T_DIU=wt('diusulkan,'); T_TUR=wt('turun'); T_SET=wt('setelah'); T_DIS=wt('disetujui,'); T_SEM=wt('semua',56)
T_MEN=wt('menemukannya.'); T_SATU=wt('satu',58.4); T_SEM2=wt('semua',59.6); T_JAW=wt('jawabannya.')
def S9(g):
    ts=BND[9]; g_now[0]=g; im=bg4(g,'navy')
    hswap(im,[(ts+0.1,'Turun dari daftar',64),(T_SET-0.1,'Setelah disetujui',64),(T_SATU-0.1,'Satu mencari,',66),
              (T_SEM2-0.1,'semua dapat',66)],540,HY,g)
    out=cl((g-(T_SET-0.2))/0.35)                                   # step 1: the list
    pp=panel(im,472,580,640,450,g,ts+0.05,fill=LIFT,al=1-out)
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        d.text((36,50),'Dicari warga',font=font(40,'Bold'),fill=YEL,anchor='lm')
        drop=eio3(cl((g-T_TUR)/0.6))
        for i,(w_,d_,n_) in enumerate(MISS[:5]):
            yy=104+i*68
            if w_==WORD:
                yy+=int(drop*360); al=int(255*(1-drop))
                d.rounded_rectangle((20,yy,620,yy+60),radius=14,fill=(255,206,40,int(80*(1-drop))))
            else:
                al=255; yy-=int(68*eio3(cl((g-T_TUR-0.35)/0.4))) if i>1 else 0
            d.text((40,yy+30),w_,font=font(38,'Bold'),fill=(255,255,255,al),anchor='lm')
            d.text((600,yy+30),'%d× dicari'%n_,font=font(30,'Bold'),fill=(196,208,240,al),anchor='rm')
        LY.note('card','list',(x,y,x+640,y+450),g); pa_sh(im,L,x,y,a)
    if T_DIU-0.05<=g<T_SET-0.2: ctag(im,'DIUSULKAN',472,1075,g,T_DIU-0.05,GREEN,WHITE,46)
    if g<T_DIU:                                                    # match: the word card from the form flies into its row
        u=eio3((g-ts)/(T_DIU-ts)); wcard(im,WORD,540+(472-540)*u,560+(752-560)*u,320-80*u,1-cl((u-0.85)/0.15),sz=64)
    if g>=T_SET-0.2:                                               # step 2: approved card in the dictionary, people find it
        pk=panel(im,472,590,680,500,g,T_SET-0.2,fill=LIFT)
        if pk:
            L,x,y,a=pk; ImageDraw.Draw(L).text((36,48),'Kamus',font=font(40,'Bold'),fill=YEL,anchor='lm')
            LY.note('card','kamus',(x,y,x+680,y+500),g); pa_sh(im,L,x,y,a)
        q=eb(cl((g-T_SET+0.2)/0.45)); cyc=720 if g<T_SATU else 720-int(60*eio3(cl((g-T_SATU)/0.4)))
        if T_SEM-0.05<=g<T_SATU: person_dots(im,g,T_SEM-0.05,12,472,800,230,seed=5,size=30)
        wcard(im,WORD,472,cyc,int(400*cl(q,0.05,1.1)),cl(q*2),sz=74)
        if T_DIS<=g<T_SATU:
            s=eb(cl((g-T_DIS)/0.3)); L=Image.new('RGBA',(360,124),(0,0,0,0)); d=ImageDraw.Draw(L)
            d.rounded_rectangle((6,6,354,118),radius=18,outline=GREEN+(255,),width=9)
            d.text((180,62),'DISETUJUI',font=font(56,'Bold'),fill=GREEN+(255,),anchor='mm')
            L=L.rotate(-10,resample=Image.BICUBIC,expand=True); k=max(0.2,1.6-0.6*s)
            L=L.resize((max(8,int(L.width*k)),max(8,int(L.height*k))))
            pa(im,L,int(620-L.width/2),int(860-L.height/2),cl(s*1.5)); LY.note('card','stamp',(440,780,800,940),g)
        if g>=T_SATU-0.05:
            obj(im,'magnifier',330,930,int(200*eb(cl((g-T_SATU+0.05)/0.35))),1.0,-10+6*math.sin(g*3))
            ctag(im,'1 orang mencari',330,1040,g,T_SATU,YEL,INK,34)
        if g>=T_SEM2-0.05:
            person_dots(im,g,T_SEM2-0.05,14,680,920,150,seed=7,size=30)
            ctag(im,'semua dapat',680,1040,g,T_SEM2,GREEN,WHITE,34)
        if g>=T_JAW-0.05: obj(im,'bulb',472,560+int(6*math.sin(g*4)),int(150*eb(cl((g-T_JAW+0.05)/0.4))),1.0)
    burst(im,472,720,g,T_MEN,14,300)
    return im
# ------------------------------------------------------------------ S10  61.57 - 65.45  BETUL APA BETUL? + BETULLL!  (L3; match: the word card shrinks into the chip)
def S10(g):
    ts=BND[10]; g_now[0]=g; im=bg4(g,'teal')
    if g<ts+0.45:
        u=eio3((g-ts)/0.45); wcard(im,WORD,472,660+(CY-660)*u,400-(400-200)*u,1-u,sz=74)
    betul(im,g,wt('betul',61.6),BETUL_T)
    return im
# ------------------------------------------------------------------ S11  65.45 - 75.66  ARMAN: Kata aneh-aneh ikut tampil, Ketua? / Disaring dulu: angka dan simbol nggak dicatat, kata kasar ditahan. / Jadi daftarnya tetap bersih.  (L4 split: rules left, funnel right)
# beats: 65.45 funnel pops, 65.6 Arman bubble, 65.98 junk card hovers over the funnel, 68.43 title swaps, 69.66 '123'
# bounces off + rule row 1, 70.22 '@#!' bounces off, 71.98 '***' stuck under a padlock + rule row 2, 73.55 title swaps,
# a clean word slides through, 74.74 BERSIH tag
T_ANEH=wt('aneh'); T_SARI=wt('disaring'); T_ANG=wt('angka'); T_SIMB=wt('simbol'); T_KAS=wt('kasar,'); T_JADI=wt('jadi',73.4)
T_BERS=wt('bersih.'); FX,FY=690,800
def junk(im,g,txt,t,side,fill):
    """a junk card hovers over the funnel, drops in at t and bounces off to `side` (-1 left, 1 right)"""
    if g<t-0.6: return
    if g<t: wcard(im,txt,FX,620+int(10*math.sin(g*5+side)),200,1.0,0,fill,sz=54); return
    u=cl((g-t)/0.8); x=FX+side*200*u; y=620+120*u-240*u*(1-u)
    if u<1: wcard(im,txt,x,y,200,1-u,side*120*u,fill,sz=54)
def S11(g):
    ts=BND[11]; g_now[0]=g; im=bg4(g,'maroon')
    hswap(im,[(ts-0.2,'Kata aneh-aneh?',64),(T_SARI-0.1,'Disaring dulu',64),(T_JADI-0.1,'Daftarnya tetap bersih',58)],540,HY,g)
    prop(im,'funnel',FX,FY,340,g,ts-0.3,sfx=None); cue(ts,'pop')    # already grown at the cut (comp_audit: no empty start)
    junk(im,g,'123',T_ANG,-1,(80,40,60,236)); junk(im,g,'@#!',T_SIMB,1,(80,40,60,236))
    if g<T_ANG-0.6: wcard(im,'123',FX,620,200,1.0,0,(80,40,60,236),sz=54)
    if g>=T_KAS-0.3:                                               # the rude word stops under the funnel, locked
        u=eo(cl((g-T_KAS+0.3)/0.4)); wcard(im,'***',FX,620+330*u,200,1.0,0,(150,30,40,240),sz=64)
        if g>=T_KAS: prop(im,'padlock',FX+90,1000,100,g,T_KAS)
    pp=panel(im,262,600,340,400,g,T_ANG-0.1,fill=LIFT,al=1-cl((g-(T_JADI-0.1))/0.3))
    if pp:
        L,x,y,a=pp; d=ImageDraw.Draw(L)
        for k,(t,l1,l2) in enumerate(((T_ANG,'angka, simbol','nggak dicatat'),(T_KAS,'kata kasar','ditahan'))):
            if g<t-0.1: break
            yy=36+k*180; d.rounded_rectangle((20,yy,320,yy+150),radius=18,fill=(232,58,58,70))
            d.text((170,yy+50),l1,font=font(36,'Bold'),fill=WHITE,anchor='mm')
            d.text((170,yy+104),l2,font=font(34,'Bold'),fill=YEL,anchor='mm')
        LY.note('card','aturan',(x,y,x+340,y+400),g); pa_sh(im,L,x,y,a)
    if g>=T_JADI:                                                  # a clean word passes through
        u=eio3(cl((g-T_JADI)/0.8)); wcard(im,'kata',FX,620+(1060-620)*u if u<1 else 1060,200,1.0,0,LIFT,sz=54)
        ctag(im,'BERSIH',300,820,g,T_BERS-0.05,GREEN,WHITE,56)
    say(im,'Kata aneh-aneh ikut tampil, Ketua?',g,65.6,wt('ketua?',67.5,end=True),w=430)
    return im
# ------------------------------------------------------------------ S12  75.66 - end  KEPROK ATUH! -> CTA + Kamu tim pencari atau tim penjawab?; loops to the hook magnifier
CTA=dict(screen=lambda: sshot('list',V_LIST),confetti_t=wt('keprok,'),title='Cek Dicari warga',
         title_t=wt('cek')-0.1,chip='jawabannya di kepalamu?',chip_t=wt('siapa')-0.05,
         comment=(wt('kamu',84.3),wt('tulis'),'Tim pencari atau','tim penjawab?'),loop=dict(draw=hook_draw))
def S12(g): return keprok(g,BND[12],wt('keprok,'))
SC4=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12]

TRANS={1:'match',2:'whip',3:'cut',4:'match',5:'stack',6:'glitch',7:'whip',8:'cut',9:'match',10:'sweep',11:'stack',12:'cut'}
SFX=[
    [0.0,'whoosh',-8],                                 # the magnifier sweeps (frame 0)
    [T_KOS,'impact',-6],                               # KOSONG?
    [T_AWAL,'sparkle',-6],                             # awal cerita
    [T_TELAN,'whoosh',-4],                             # the card drops into the floor
    [T_TELAN+0.45,'boing',-4],                         # ditelan bumi (lelucon)
    [T_LAUGH,'crowd_laugh',-6],                        # penonton tertawa
    [BND[1]+0.05,'whoosh',-8],                         # magnifier -> chip (match)
    [T_TOMB,'pop',-6],
    [T_TAHU2,'blip',-6],
    [T_TEN+0.1,'paper',-4],                            # the card folds into a plane
    [T_SIA,'whoosh',-8],
    [T_MAQ-0.4,'riser',-8],
    [T_MAQ,'chime',0],                                 # MAQOLI INA!
    [T_WOW,'crowd_wow',0],
    [T_MASUK+0.3,'pop',-4],                            # the plane lands on the chip
    [T_ARAH,'blip',-6],[T_BRP,'tick',-6],
    [T_TEP,'success',-4],                              # tepat
    [T_NAV6,'paper',-8],                               # sheet opens
    [T_TER,'sparkle',-4],                              # form terisi
    [T_KTK,'scratch',-6],                              # typo letters
    [T_HOBI,'boing',-2],                               # hobiku (lelucon)
    [T_DIU,'pop',-6],
    [T_TUR,'whoosh',-8],                               # turun dari daftar
    [T_DIS+0.1,'stamp',-2],                            # DISETUJUI
    [T_MEN,'chime',-6],
    [T_JAW,'success',-4],                              # jawabannya
    [BND[10]+0.05,'whoosh',-8],                        # card -> chip (match)
    [BETUL_T,'crowd_betul',0],                         # penonton: BETULLL!
    [T_ANG+0.05,'thump',-6],[T_SIMB+0.05,'thump',-8],  # junk bounces off
    [T_KAS,'scratch',-4],                              # kata kasar ditahan
    [T_BERS,'chime',-4],                               # bersih
    [wt('keprok,')-0.05,'claps',0],                    # KEPROK ATUH!
    [wt('keprok,')+0.2,'crowd_cheer',0],
    [CTA_T+0.35,'swell',0],
]
COVER=dict(title=['Kata yang kamu cari','nggak ketemu?'],chip='Dicari warga',bg='maroon',
           screen=lambda: sshot('list',V_LIST),pose='gufron_point',t=0.55)

kit(globals(), 'scene_main')
