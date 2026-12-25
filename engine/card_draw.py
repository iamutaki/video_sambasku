"""Small drawings that go with the card look (card_look.py): heads in a circle, paper cards, the pointing hand, a round check or
cross, a jumping '?', a phone that slides in, and Gufron's captions for a preview without voice. Load it last:

  kit(globals(), 'scene_kit'); kit(globals(), 'card_look'); kit(globals(), 'card_draw')

Everything is drawn flat (no shadow, no rim light) on canvas pixels. An episode may define any of these again."""
from functools import lru_cache
PAPER=(255,246,221); RUST=(179,59,43); LEAF=(38,122,92); GREY=(122,116,124)
PROOF=os.environ.get('SAMBASKU_PREVIEW')=='1'            # voiceless preview: lighter render, and captions for the presenter
if PROOF: GRADE=dict(grain=0,sat=1.0,warm=0); MBLUR=1
@lru_cache(None)
def face(c,kind,r,bg=(94,160,176)):
    """a character's head in a circle of radius r, like an avatar"""
    k=3; n=2*r; a=Image.new('RGBA',(n,n),bg+(255,)); h=_head(c,kind,round(n*1.12),False,1.0); a.paste(h,((n-h.width)//2,round(n*.04)),h)
    m=Image.new('L',(n*k,n*k)); ImageDraw.Draw(m).ellipse((0,0,n*k-1,n*k-1),fill=255); a.putalpha(m.resize((n,n),Image.LANCZOS)); return a
@lru_cache(None)
def nobody(r,bg=(94,160,176),fg=PAPER):
    """an avatar without a face: anyone, nobody in particular"""
    k=3; n=2*r*k; a=Image.new('RGBA',(n,n),bg+(255,)); d=ImageDraw.Draw(a); c=n/2
    d.ellipse((c-n*.17,n*.2,c+n*.17,n*.54),fill=fg); d.ellipse((c-n*.33,n*.62,c+n*.33,n*1.3),fill=fg)
    m=Image.new('L',(n,n)); ImageDraw.Draw(m).ellipse((0,0,n-1,n-1),fill=255); a.putalpha(m); return a.resize((2*r,2*r),Image.LANCZOS)
def put(im,L,cx,cy,al=1.0,s=1.0,rot=0.0):
    """layer L centred on (cx,cy), scaled and turned"""
    if s<.03 or al<=.01: return
    if abs(s-1)>.004: L=L.resize((max(1,round(L.width*s)),max(1,round(L.height*s))),Image.BICUBIC)
    if rot: L=L.rotate(rot,Image.BICUBIC,expand=True)
    pa(im,L,round(cx-L.width/2),round(cy-L.height/2),al)
def flat(w,h,col,rad=36): return glass(w,h,rad,col+(255,),col+(255,)).copy()
def tapped(g,t): return max(0.0,1-abs(g-t)/.13)          # 1 at the moment of a tap
def hand(im,x,y,press=0.0,h=168,al=1.0):
    """the shared glove with its fingertip on (x,y); press 0..1 = pushed down"""
    f=_finger_sprite(h); s=1-.09*press; f=f.resize((round(f.width*s),round(h*s)),Image.LANCZOS) if press>.01 else f
    pa(im,f,round(x-f.width*FG_TIP),round(y+4+10*(1-press)),al)
def badge(im,kind,x,y,g,t,col,r=44,fg=WHITE):
    """a round 'check' or 'x' that pops at t"""
    if g<t: return
    s=eb((g-t)/.4); _blot(im,x,y,r*s,col,1.0); d=ImageDraw.Draw(im); u=r*.55*s
    if u<4: return
    if kind=='check': glyph(d,'check',x,y,u*1.15,fg)
    else:
        for a in (1,-1): d.line((x-u*.75,y-a*u*.75,x+u*.75,y+a*u*.75),fill=fg,width=max(3,round(u*.42)))
def cross(im,x,y,g,t,r=112,col=(255,92,82)):
    """a big cross over a picture at t"""
    if g<t: return
    r*=eb((g-t)/.35); d=ImageDraw.Draw(im)
    for a in (1,-1): d.line((x-r,y-a*r,x+r,y+a*r),fill=col,width=max(4,round(r*.27)))
def bang(im,txt,x,y,g,t,col=CARD_SUN,sz=120):
    """a '?' or '!' that pops at t and keeps wobbling"""
    if g<t: return
    put(im,tl(txt,sz,col,'Bold'),x,y+4*math.sin(g*7),1,eb((g-t)/.35),6*math.sin(g*9))
def phone(im,g,scr,ts,x=540,top=712,rz=0.0,fade=(1310,1490),out=None):
    """the wide phone rising at ts (ts=-9: it is already there); out = it leaves to the left. Beside two characters:
    x=472, fade=(1010,1132)"""
    y=top+6*math.sin(g*2.15)+560*(1-eoe((g-ts)/.7)); al=cl((g-ts)*5)
    if out and g>out: x-=900*eio3((g-out)/.34)
    phone_crop(im,scr,x+7*math.sin(g*1.45),y,LY.PHONE_S_WIDE,.03*math.sin(g*1.9),0,rz+.006*math.cos(g*1.3),al,fade=fade)
def captions(im,g):
    """preview only: the presenter's words in the caption band (capt.py makes the real ones from the recording)"""
    if not PROOF: return
    line(0)
    for s in _LC:
        a,b=s['t0'],s['t1']
        if s['role']=='lawan' or not a-.05<=g<b+.06: continue
        words=s['text'].split(); pos=min(len(words)-1,int(cl((g-a)/(b-a))*len(words)))
        for phrase in _wrap(s['text'],font(44),704):
            ws=phrase.split()
            if pos<len(ws): break
            pos-=len(ws)
        f=font(44); w=f.getlength(phrase); L=flat(round(w)+46,82,(6,11,33),30); d=ImageDraw.Draw(L); x=23
        for i,word in enumerate(ws): d.text((x,41),word,font=f,fill=YEL if i==pos else WHITE,anchor='lm'); x+=f.getlength(word+' ')
        pa(im,L,round(472-L.width/2),1151); break
_card_presenter=presenter
def presenter(im,g,cues): _card_presenter(im,g,cues); captions(im,g)
