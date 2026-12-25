"""Card look (Tuan, after the 35 style samples): an OPTION on top of scene_kit for new episodes. Flat mood background, one
brand row, a big left-aligned title that carries the dialogue, and the characters in front of a colour disc. In a PIP
scene that same disc shrinks into the face circle. Turn it on in render_video.py, right after the scene_kit line:

  kit(globals(), 'scene_kit')
  kit(globals(), 'card_look')
  TONES=['maroon','teal','sun']      # one mood per scene: background and disc colour
  BG_GRID='none'                     # 'lines' puts the canvas grid back on the flat background

Scenes start with im=card_scene(g,i,'Di warung'), then card_text(im,g,[(t,title,sub),...]) and one hero between y 690
and 1130. It redefines bg4, presenter and fg_bokeh in the episode namespace; episodes that do not load it do not change."""
CARD_CREAM=(255,246,222); CARD_CORAL=(255,146,117); CARD_MINT=(115,235,207); CARD_SUN=(255,206,82)
CARD_BASE={'navy':((17,29,64),(38,72,134)),'teal':((8,46,60),(18,98,110)),      # flat colour, light in the low right corner
           'plum':((40,20,74),(92,52,150)),'maroon':((72,16,38),(142,42,62))}
CARD_ACCENT={'navy':CARD_MINT,'teal':CARD_SUN,'plum':CARD_MINT,'maroon':CARD_CORAL,'sun':(255,236,176)}
CARD_X=LY.SAFE_LEFT; CARD_BASELINE=471          # left edge of all text, baseline of the first title line
CARD_TITLE=108; CARD_SUB=47                     # px
CARD_ART=(690,1130)                             # canvas rows for the hero under a two-line title
CARD_DISC=(540,1712,400)                        # centre and radius behind the parked presenter
CARD_EYE=LY.PRES_EYE[1]+26                      # eye line: low enough for every pose to run off the bottom edge
TONES=[]
BG_GRID='none'
LY.FOCUS=(300,560)                              # the camera zooms around the title: it stays off the brand row and the left edge
# ------------------------------------------------------------------ background
_CB={}
_bg4_plain=bg4
def bg4(g,mode):
    if mode not in CARD_BASE: return _bg4_plain(g,mode)          # the sunset keeps its particles
    grid=globals().get('BG_GRID')=='lines'
    if (mode,grid) not in _CB:
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); u=np.sqrt(((xx/W-0.95)/0.95)**2+((yy/H-0.93)/0.93)**2)/math.sqrt(2)
        w=np.clip(1-u/0.63,0,1)[...,None]; lo,hi=[np.array(c,np.float32) for c in CARD_BASE[mode]]; a=lo*(1-w)+hi*w
        if grid: a=a+_grid_layer()[0][...,None]*GRID_AMP*(lo/lo.max()*1.1+0.4)
        a+=np.random.RandomState(5).uniform(-0.7,0.7,(H,W,1)).astype(np.float32)      # breaks 8-bit banding
        _CB[mode,grid]=Image.fromarray(a.clip(0,255).astype(np.uint8))
    return _CB[mode,grid].copy()
def fg_bokeh(im,g): return                      # the flat look has no light dots
def accent(i): return CARD_ACCENT[TONES[i]]     # the disc of scene i
def hi(i): return CARD_SUN if TONES[i]=='sun' else accent(i)     # its highlight colour for text and marks
# ------------------------------------------------------------------ brand row and text
def _brand():
    if 'brand' not in _CB:
        mk=MARK_W.resize((round(MARK_W.width*64/MARK_W.height),64),Image.LANCZOS)
        tx=recolor_white(TXTL); tx=tx.crop(tx.getbbox()); tx=tx.resize((round(tx.width*43/tx.height),43),Image.LANCZOS)
        l=Image.new('RGBA',(mk.width+16+tx.width,64),(0,0,0,0)); l.paste(mk,(0,0),mk); l.paste(tx,(mk.width+16,14),tx); _CB['brand']=l
    return _CB['brand']
def brand_row(im,label,g,t0=-9):
    """logo on the left, the chapter name on the right, a hairline under both"""
    p=eoe((g-t0)/0.6)
    if p<=0: return
    k=('row',label)
    if k not in _CB:
        w=LY.SAFE_RIGHT-CARD_X; L=Image.new('RGBA',(w,84),(0,0,0,0)); L.alpha_composite(_brand(),(0,0)); d=ImageDraw.Draw(L)
        d.text((w,32),label,font=font(35,'Medium'),fill=CARD_CREAM+(255,),anchor='rm'); d.rectangle((0,80,w,82),fill=(255,255,255,54)); _CB[k]=L
    LY.note('header',label,(CARD_X,LY.SAFE_TOP+2,LY.SAFE_RIGHT,LY.SAFE_TOP+84),g); pa(im,_CB[k],CARD_X,LY.SAFE_TOP+2,p)
_CW={}
def _word(txt,sz,col,wt,track):
    """one word with tighter letter spacing than Pillow offers (track in px); drawn at 2x"""
    k=(txt,sz,col,wt,track)
    if k not in _CW:
        f=font(sz*2,wt); x=0.0; at=[]
        for j,c in enumerate(txt):
            if j: x+=f.getlength(txt[j-1]+c)-f.getlength(c)+track*2
            at.append(x)
        w=int(at[-1]+f.getlength(txt[-1]))+16; L=Image.new('RGBA',(w,int(sz*3.2)),(0,0,0,0)); d=ImageDraw.Draw(L)
        for c,x in zip(txt,at): d.text((8+x,int(sz*2.3)),c,font=f,fill=col+(255,),anchor='ls')
        _CW[k]=(L.resize((w//2,int(sz*1.6)),Image.LANCZOS),(w-16)/2)
    return _CW[k]
def _row(txt,sz,wt,track): return sum(_word(w,sz,CARD_CREAM,wt,track)[1] for w in txt.split())+(len(txt.split())-1)*(sz*0.26+track)
def card_line(im,txt,x,base,sz,g,t0,t1=None,col=CARD_CREAM,wt='Bold',track=None,step=0.05):
    """one line on baseline `base`: the words rise in one after another from t0, the line is gone at t1"""
    if g<t0 or (t1 is not None and g>=t1+0.02): return
    track=(-0.037*sz if wt=='Bold' else 0.0) if track is None else track; q=1.0 if t1 is None else 1-eio3((g-t1+0.14)/0.16)
    LY.note('text',txt,(x,base-sz*0.75,x+_row(txt,sz,wt,track),base+sz*0.22),g)
    for j,w in enumerate(txt.split()):
        L,adv=_word(w,sz,col,wt,track); p=eoe((g-t0-j*step)/0.55)
        if p>0.002: pa(im,L,round(x-4),round(base-sz*1.15+(1-p)*sz*0.55-(1-q)*sz*0.12),cl(p*1.6)*q)
        x+=adv+sz*0.26+track
def card_text(im,g,items,x=CARD_X):
    """title + sub-line that swap on the dialogue: items=[(t,title,sub[,size]),...]. title = lines, each 'text' or
    ('text',colour); sub = one string (wrapped) or ''. Each item leaves as the next one arrives. A line wider than the
    safe zone shrinks. Put the speaker's words here: a line shown in the title needs no speech bubble."""
    for k,it in enumerate(items):
        t0,title,sub=it[:3]; t1=items[k+1][0] if k+1<len(items) else None
        if g<t0 or (t1 is not None and g>=t1+0.02): continue
        if k: cue(t0,'blip',-4)
        rows=[(r,CARD_CREAM) if isinstance(r,str) else r for r in title]; sz=it[3] if len(it)>3 else CARD_TITLE
        while max(_row(r,sz,'Bold',-0.037*sz) for r,_ in rows)>LY.SAFE_RIGHT-x: sz-=2
        base=CARD_BASELINE+(sz-CARD_TITLE)*0.78; n=0
        for r,col in rows: card_line(im,r,x,base,sz,g,t0+0.05*n,t1,col); base+=sz*1.06; n+=len(r.split())
        base+=CARD_SUB*1.1-sz*0.72
        for r in (_wrap(sub,font(CARD_SUB,'Medium'),LY.SAFE_RIGHT-x-20) if sub else ()):
            card_line(im,r,x,base,CARD_SUB,g,t0+0.05*n,t1,CARD_CREAM,'Medium',step=0.03); base+=CARD_SUB*1.34; n+=2
def card_scene(g,i,label):
    """background of scene i (TONES[i]). The brand row with `label` is drawn by presenter(), after the camera and the
    transitions, so it stands still from the first frame to the last"""
    _CB['label',i]=label; return bg4(g,TONES[i])
# ------------------------------------------------------------------ characters on the disc
def _disc_col(g):
    i=scene_at(g); c=np.array(accent(i),np.float32)
    for j in (i,i+1):
        if 1<=j<NS and abs(g-BND[j])<0.2: u=eio3((g-BND[j]+0.2)/0.4); c=np.array(accent(j-1),np.float32)*(1-u)+np.array(accent(j),np.float32)*u
    return c
def _disc_beat(g):
    """the disc breathes with the voice, and bounces when its colour changes or someone reacts"""
    v=[max(ENV_M(g+k*0.04),ENV_L(g+k*0.04)) for k in range(-3,4)]; s=1+0.022*sum(v)/7; j=scene_at(g); u=g-BND[j]
    if j and u<0.5 and accent(j)!=accent(j-1): s+=0.07*math.sin(math.pi*u/0.5)*(1-u)
    return s+0.03*max([math.sin(math.pi*(g-t)/0.6) for t,*_ in (*REACT,*LREACT) if 0<=g-t<0.6]+[0.0])
def _circle(cx,cy,r):
    """(anti-aliased mask, x, y) of a circle at a fractional place"""
    x0,y0=int(cx-r)-2,int(cy-r)-2; n=int(2*r)+6; m=np.zeros((n,n),np.uint8)
    cv2.circle(m,(round((cx-x0)*16),round((cy-y0)*16)),round(r*16),255,-1,cv2.LINE_AA,4); return m,x0,y0
def _blot(im,cx,cy,r,col,al):
    m,x,y=_circle(cx,cy,r); im.paste(tuple(int(v) for v in col),(x,y),Image.fromarray((m*al).astype(np.uint8)))
def _ground(layer,y,more=0):
    """scene_kit fades the cut edge of the bust into the background; in front of a solid disc that reads as a ghost.
    Here the clothes run on instead, column by column (the edge tilts when the body leans), to the bottom of the canvas
    and `more` px beyond it"""
    a=np.asarray(layer); on=a[...,3]>200; n=H-y+more
    if not on.any(): return layer
    last=a.shape[0]-1-on[::-1].argmax(0); low=on.any(0)&(last>last[on.any(0)].max()-70)
    o=np.zeros((max(n,a.shape[0]),a.shape[1],4),np.uint8); o[:a.shape[0]]=a
    cut=np.maximum(last-14,0); rows=np.arange(o.shape[0])[:,None]>cut      # 14 px: past the outline of the cut
    src=o[cut,np.arange(a.shape[1])]; m=rows&low; o[m]=np.broadcast_to(src,o.shape)[m]
    return Image.fromarray(o)
def _look(knob): return {'gaze':globals()[knob]} if globals().get(knob) else {}
def presenter(im,g,cues):
    """the characters in front of the disc; toward a PIP scene (m to 1) disc and face travel together into the circle"""
    if g>=CTA_T: return
    fade=1.0 if g<CTA_T-0.35 else max(0.0,(CTA_T-g)/0.35)
    brand_row(im,_CB.get(('label',scene_at(g)),''),g)
    m=pip_mix(g); d=duo_mix(g); ex,ey=LY.PRES_EYE[0],CARD_EYE; ex=int(ex+DUO_DX*d); bx,by,br=CARD_DISC
    layer,x,y=char4.render_presenter(g,cues,ENV_M,ex,ey,rise_t=-9,partner=(ENV_L,-1,d*(1-m)) if ACTING and d*(1-m)>0.001 else None,**_look('GAZE'))
    face=char4.LAST_FACE; px,py=LY.PIP_C; beat=_disc_beat(g)
    cx=(bx-35*d)*(1-m)+px*m; cy=by*(1-m)+py*m; r=math.exp(math.log(br+46*d)*(1-m)+math.log(LY.PIP_R)*m)*beat
    ring=(27*(1-m)+6*m)*(1 if m>0.5 else r/br)
    _blot(im,cx,cy,r+ring,CARD_CREAM,(0.14*(1-m)+m)*fade); _blot(im,cx,cy,r,_disc_col(g),fade)
    if d>0.001 and m<0.999:                      # the other speaker, flipped to face the presenter
        lx=int(-320+(LAW_X+320)*d)
        ll,x_,y_=char4.render_presenter(g,LCUES,ENV_L,lx,ey+16,rise_t=-9,react=LREACT,seed=8,partner=(ENV_M,1,d) if ACTING else None,**_look('LGAZE'))
        pa(im,_ground(ll,y_),x_,y_,fade*cl(d*1.6)*(1-m))
    if m<=0.001: pa(im,_ground(layer,y),x,y,fade); return
    layer=_ground(layer,y,700)
    D=face[2]/0.70; fx,fy=face[0],face[1]-0.12*D                                 # same framing as char4.pip_box
    k=math.exp(math.log(2*LY.PIP_R*beat/D)*m); tx=(x+fx)*(1-m)+px*m; ty=(y+fy)*(1-m)+py*m
    half=min(D*0.5,r/k)+2 if m>0.999 else max(layer.size); box=[max(0,int(fx-half)),max(0,int(fy-half)),min(layer.width,int(fx+half)),min(layer.height,int(fy+half))]
    bit=layer.crop(box); bit=bit.resize((max(1,round(bit.width*k)),max(1,round(bit.height*k))),Image.LANCZOS)
    ox,oy=round(tx-(fx-box[0])*k),round(ty-(fy-box[1])*k)
    keep=np.zeros((bit.height,bit.width),np.float32); mk,mx,my=_circle(cx,cy,r)   # inside the disc, plus the head above it early on
    a0,b0=max(ox,mx),max(oy,my); a1,b1=min(ox+bit.width,mx+mk.shape[1]),min(oy+bit.height,my+mk.shape[0])
    if a1>a0 and b1>b0: keep[b0-oy:b1-oy,a0-ox:a1-ox]=mk[b0-my:b1-my,a0-mx:a1-mx]/255.0
    top=max(0,min(bit.height,int(cy)-oy)); keep[:top]=np.maximum(keep[:top],1-m)
    a=np.asarray(bit).copy(); a[...,3]=(a[...,3]*keep).astype(np.uint8); pa(im,Image.fromarray(a),ox,oy,fade)
    if m>0.999: LY.note('pip','presenter',(px-LY.PIP_R,py-LY.PIP_R,px+LY.PIP_R,py+LY.PIP_R),0.0)
# ------------------------------------------------------------------ cover (scene_main calls this one when it exists)
def card_cover(out):
    """COVER in the card look: title = lines as in card_text, chip = the sub-line, bg = a mood, pose + t = the presenter;
    art = callable(im) that draws the hero, else the phone with screen()"""
    g=999.0; im=bg4(58.0,COVER['bg']); brand_row(im,COVER.get('label',''),g); card_text(im,g,[(0,COVER['title'],COVER.get('chip',''))])
    if COVER.get('art'): COVER['art'](im)
    else: phone_crop(im,COVER['screen'](),472,CARD_ART[0],1.2,fade=(1150,1290))
    t=COVER.get('t') or next(t for t,p_,f in COVER.get('cues',CUES) if p_==COVER['pose'])+0.6; bx,by,br=CARD_DISC
    _blot(im,bx,by,br+27,CARD_CREAM,0.14); _blot(im,bx,by,br,CARD_ACCENT[COVER['bg']],1.0)
    layer,x,y=char4.render_presenter(t,COVER.get('cues',CUES),lambda _g:0.0,LY.PRES_EYE[0],CARD_EYE,rise_t=-9,react=COVER.get('react'))
    pa(im,_ground(layer,y),x,y); im.save(SP+out,quality=92); print(SP+out)
