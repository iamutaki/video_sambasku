"""Shared render loop + CLI for every episode render_video.py: transitions, camera drift, grade, frame4, parallel
chunk render, SFX cue list, cover, and the commands (frames / all / sfx / cover). Run inside the episode namespace
by boot.kit(globals(), 'scene_main') as the LAST line of render_video.py, after the scenes (SC4) and knobs."""
char4.REACT=REACT
char4.REACTION_MARKS=globals().get('REACTION_MARKS',True)
import glyphs
# ------------------------------------------------------------------ transitions (SKILL.md "Transisi bervariasi"): one kind per cut,
# never the same kind twice in a row; each kind has its own sound (TSND), cut/match are silent
TWK={'sweep':0.36,'whip':0.30,'zoom':0.40,'dip':0.50,'glitch':0.26,'stack':0.42,'iris':0.60,'cut':0.0,'match':0.0,'morph':0.56}
TSND={'sweep':('whoosh',0),'whip':('whip',0),'zoom':('zoomin',0),'dip':('riser',0),'glitch':('glitch',0),'stack':('paper',0),'iris':('swell',-4),'morph':('sparkle',-3)}
_TR={}
MPAD=48                                       # room round a morph patch for its outline to grow into
def _cutout(im,box):
    """(rect, object patch, its mask, the frame without it): the object = the biggest thing in `box` that differs from
    the background around it; the rect is tightened to it, so `box` only has to surround it. For our flat backgrounds"""
    f=8; q=24; a=np.asarray(im); x0,y0=[max(0,int(v)-q) for v in box[:2]]; x1,y1=min(W,int(box[2])+q),min(H,int(box[3])+q)
    small=cv2.resize(a,(W//f,H//f),interpolation=cv2.INTER_AREA); mk=np.zeros(small.shape[:2],np.uint8)
    b=(max(0,x0//f-1),max(0,y0//f-1),x1//f+2,y1//f+2); mk[b[1]:b[3],b[0]:b[2]]=255
    # a title or sticker next to the box must not be smeared into the background: fit the ring round it, drop what sticks out
    n=14; rx0,ry0,rx1,ry1=max(0,b[0]-n),max(0,b[1]-n),min(W//f,b[2]+n),min(H//f,b[3]+n); yy,xx=np.mgrid[ry0:ry1,rx0:rx1]
    u,v=(xx-xx.mean())/n,(yy-yy.mean())/n; Q=np.stack([np.ones_like(u),u,v,u*u,u*v,v*v],-1).reshape(-1,6)
    P=small[ry0:ry1,rx0:rx1].reshape(-1,3).astype(np.float64); free=mk[ry0:ry1,rx0:rx1].ravel()==0; use=free.copy()
    for lim in (60,30,30):
        d=np.abs(P-Q@np.linalg.lstsq(Q[use],P[use],rcond=None)[0]).sum(1); use=free&(d<lim)
        if use.sum()<60: use=free; break
    odd=(free&~use).reshape(xx.shape).astype(np.uint8)*255; mk[ry0:ry1,rx0:rx1]|=cv2.dilate(odd,np.ones((3,3),np.uint8))
    bg=cv2.resize(cv2.inpaint(small,mk,4,cv2.INPAINT_TELEA),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    m=(np.abs(a[y0:y1,x0:x1]-bg[y0:y1,x0:x1]).sum(2)>42).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n<2: raise SystemExit('morph: nothing found in %s (check MORPH against a still)'%(tuple(box),))
    k=1+int(np.argmax(st[1:,4])); m=(lab==k).astype(np.uint8)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(m,cs,-1,1,-1)      # no holes
    hole=np.zeros((H,W),np.uint8); hole[y0:y1,x0:x1]=m
    hole=cv2.GaussianBlur(cv2.dilate(hole,np.ones((17,17),np.uint8)).astype(np.float32),(0,0),4)[...,None]
    bx,by,bw,bh=st[k,:4]; sl=(slice(by,by+bh),slice(bx,bx+bw))
    return np.float32([x0+bx,y0+by,x0+bx+bw,y0+by+bh]),a[y0:y1,x0:x1][sl].astype(np.float32),m[sl],a*(1-hole)+bg*hole
def _sdf(m): return cv2.distanceTransform(m,cv2.DIST_L2,5)-cv2.distanceTransform(1-m,cv2.DIST_L2,5)
def morph(A,B,p,boxes):
    """object A turns into object B: outline, size and place flow from one to the other while the scene behind them
    changes (visual-morph match cut). boxes = MORPH[cut] = (rect in A, rect in B) on the canvas"""
    if p<=0 or p>=1: return A if p<=0 else B
    ra,Pa,ma,ga=_cutout(A,boxes[0]); rb,Pb,mb,gb=_cutout(B,boxes[1])
    s=eio3(cl((p-0.30)/0.40)); o=ga*(1-s)+gb*s                       # the scene swaps quickly in the middle
    u=eio3(p); q=u+0.10*math.sin(math.pi*u)*(1 if p>0.5 else 0)      # travels, a touch of overshoot on arrival
    r=ra+(rb-ra)*q; r[[1,3]]-=46*math.sin(math.pi*u)                 # small arc: it jumps from one to the other
    X0,Y0=max(0,int(r[0])-MPAD),max(0,int(r[1])-MPAD); X1,Y1=min(W,int(r[2])+MPAD+1),min(H,int(r[3])+MPAD+1)
    def place(v,edge):                                               # a patch laid over r, below the pixel: no jitter
        h,w=v.shape[:2]; sx,sy=(r[2]-r[0])/w,(r[3]-r[1])/h; v=cv2.copyMakeBorder(v,MPAD,MPAD,MPAD,MPAD,edge)
        if v.dtype==np.uint8: v=_sdf(v)*math.sqrt(sx*sy)
        t=np.float32([[sx,0,r[0]-X0+(0.5-MPAD)*sx-0.5],[0,sy,r[1]-Y0+(0.5-MPAD)*sy-0.5]])
        return cv2.warpAffine(v,t,(X1-X0,Y1-Y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    m=np.clip(place(ma,cv2.BORDER_CONSTANT)*(1-u)+place(mb,cv2.BORDER_CONSTANT)*u+0.5,0,1)[...,None]
    k=eio3(cl((p-0.34)/0.32)); C=place(Pa,cv2.BORDER_REPLICATE)*(1-k)+place(Pb,cv2.BORDER_REPLICATE)*k
    C=C+(255-C)*0.8*math.sin(math.pi*k)                              # one bright beat while it is neither: hides the double image
    o[Y0:Y1,X0:X1]=o[Y0:Y1,X0:X1]*(1-m)+C*m
    return Image.fromarray(o.clip(0,255).astype(np.uint8))
def trans(kind,A,B,p,fi,j=None):
    if kind=='sweep': return streak(A,B,p)
    if kind=='morph':
        if j not in MORPH: raise SystemExit("TRANS[%s]='morph' needs MORPH[%s]=(rect in scene A, rect in scene B)"%(j,j))
        return morph(A,B,p,MORPH[j])
    a=np.asarray(A).astype(np.float32); b=np.asarray(B).astype(np.float32)
    if kind=='whip':                              # both frames whip left with horizontal motion blur
        off=int(eio3(p)*W); o=np.empty_like(a); o[:,:W-off]=a[:,off:]; o[:,W-off:]=b[:,:off]
        k=1+int(140*math.sin(math.pi*p)); o=cv2.blur(o,(k,1)) if k>2 else o
        return Image.fromarray(o.clip(0,255).astype(np.uint8))
    if kind=='zoom':                              # push into A, flash, B settles from slightly zoomed
        if p<0.5: src_,s=a,1+0.45*eio3(p/0.5)
        else: src_,s=b,1.18-0.18*eoe((p-0.5)/0.5)
        z=cv2.resize(src_,(int(W*s),int(H*s)),interpolation=cv2.INTER_LINEAR); x0=(z.shape[1]-W)//2; y0=(z.shape[0]-H)//2
        o=z[y0:y0+H,x0:x0+W]; fl=max(0.0,1-abs(p-0.5)/0.18)*0.7
        return Image.fromarray((o*(1-fl)+255*fl).clip(0,255).astype(np.uint8))
    if kind=='dip':                               # dip to dark navy and back
        dk=np.array((6,10,30),np.float32); u=eio3(p/0.5) if p<0.5 else 1-eio3((p-0.5)/0.5)
        return Image.fromarray(((a if p<0.5 else b)*(1-u)+dk*u).clip(0,255).astype(np.uint8))
    if kind=='glitch':                            # RGB split + torn horizontal slices, switch at the middle
        o=(a if p<0.5 else b).copy(); s=math.sin(math.pi*p); r=random.Random(fi); sh=int(26*s)
        o[...,0]=np.roll(o[...,0],sh,1); o[...,2]=np.roll(o[...,2],-sh,1)
        for _ in range(int(14*s)):
            y=r.randint(0,H-60); h_=r.randint(8,70); o[y:y+h_]=np.roll(o[y:y+h_],r.randint(-120,120),1)
        return Image.fromarray(o.clip(0,255).astype(np.uint8))
    if kind=='stack':                             # B slides up over a shrinking, darkening A
        u=eio(p) if SMOOTH_MOTION else eoe(p)
        s=1-0.06*u; z=cv2.resize(a,(int(W*s),int(H*s))); o=np.zeros_like(a); o[:]=(6,10,30)
        x0=(W-z.shape[1])//2; y0=(H-z.shape[0])//2; o[y0:y0+z.shape[0],x0:x0+z.shape[1]]=z*(1-0.45*u)
        top=int((1-u)*H)
        if top<H: o[top:]=b[:H-top]
        if 0<top<H: o[max(0,top-24):top]=o[max(0,top-24):top]*np.linspace(1,0.5,top-max(0,top-24))[:,None,None]
        return Image.fromarray(o.clip(0,255).astype(np.uint8))
    if kind=='iris':                              # circle opens from the focal point, gold ring on its edge
        r=eio3(p)*1300; m=np.clip(r-DD+0.5,0,1); ring=np.clip(1-np.abs(DD-(r+16))/16,0,1)*(DD>r)
        o=a*(1-m[...,None])+b*m[...,None]; o=o*(1-ring[...,None]*0.9)+np.array(GOLD,np.float32)*ring[...,None]*0.9
        return Image.fromarray(o.clip(0,255).astype(np.uint8))
    return B
# ------------------------------------------------------------------ anti-diam (SKILL.md, since 09): the whole scene layer drifts
# 1.5 percent per scene (Ken Burns, push in / pull out alternating, so the scale is continuous across cuts) and punches in
# 3 to 5 percent on key words (PUNCH). Applied BEFORE the characters are drawn: pixel art is never resampled.
def drift_scale(g):
    i=scene_at(g); u=cl((g-BND[i])/max(0.1,BND[i+1]-BND[i])); e=u*u*(3-2*u)
    return 1+DRIFT*(e if i%2==0 else 1-e)
def word_punch(g):
    s=0.0
    for t,amp in PUNCH:
        u=g-t
        if 0<=u<0.95: s=max(s,amp*(1-(1-u/0.1)**3 if u<0.1 else (1.0 if u<0.3 else 1-float(char4._sm((u-0.3)/0.6)))))
    return s
def camera_scale(g):
    accent=word_punch(g)
    if SMOOTH_MOTION:
        accent=max(accent,char4.punch_amount(g,(*READ,*CALM)))
    return drift_scale(g)*(1+accent)
def camera_move(im,g,center=LY.FOCUS):
    s=camera_scale(g)
    if SMOOTH_MOTION:
        if s==1: return im
        # One fractional crop for drift and both types of punch. The focus stays fixed.
        x,y=center; r=1-1/s
        return im.resize(im.size,Image.BICUBIC,box=(x*r,y*r,W-(W-x)*r,H-(H-y)*r))
    if s<1.0005: return im
    a=np.asarray(im); z=cv2.resize(a,(round(W*s),round(H*s)),interpolation=cv2.INTER_LINEAR)
    x0=round(center[0]*(s-1)); y0=round(center[1]*(s-1)); return Image.fromarray(z[y0:y0+H,x0:x0+W])
_GN=[]
def grade(im,fi):
    gr,sat,wm=GRADE.get('grain',0),GRADE.get('sat',1.0),GRADE.get('warm',0.0)
    if not gr and abs(sat-1)<0.005 and not wm: return im
    a=np.asarray(im).astype(np.float32)
    if abs(sat-1)>=0.005:
        y_=a@np.float32([0.299,0.587,0.114]); a=y_[...,None]+(a-y_[...,None])*sat
    if wm: a+=np.float32([wm,wm*0.3,-wm])
    if gr:
        if not _GN:
            rs=np.random.RandomState(7)
            for _ in range(6): _GN.append((rs.standard_normal((H//2,W//2))*gr).astype(np.float32))
        n=_GN[fi%len(_GN)]; n=cv2.resize(n,(W,H),interpolation=cv2.INTER_LINEAR)   # 2 px grain, softer than per-pixel
        a+=n[...,None]
    return Image.fromarray(a.clip(0,255).astype(np.uint8))
def _trans_at(j,k,tw,g,fi):
    return trans(k,SC4[j-1](g),SC4[j](g),cl((g-(BND[j]-tw/2))/tw),fi,j)
def frame4(fi):
    g=fi/FPS; i=scene_at(g); im=None; MARK_LOG.clear()
    for j in (i,i+1):
        if 1<=j<NS:
            k=TRANS.get(j,'sweep'); tw=TWK[k]
            if tw>0 and abs(g-BND[j])<tw/2:
                if MBLUR>1 and k not in ('whip','morph'):      # a few blur samples double the lettering on a morph
                    acc=None
                    for s_ in range(MBLUR):
                        gs=g+(s_/(MBLUR-1)-0.5)*SHUTTER/FPS
                        a_=np.asarray(_trans_at(j,k,tw,gs,fi)).astype(np.float32); acc=a_ if acc is None else acc+a_
                    im=Image.fromarray((acc/MBLUR).clip(0,255).astype(np.uint8))
                else: im=_trans_at(j,k,tw,g,fi)
                break
    if im is None: im=SC4[i](g)
    im=camera_move(im,g)              # drift + word punches: the scene only
    if not SMOOTH_MOTION: im=char4.punch(im,g)
    presenter(im,g,CUES)
    fg_bokeh(im,g)                    # in front of everything but the progress bar
    im=grade(im,fi)
    ImageDraw.Draw(im).rectangle((0,0,int(W*g/DUR),6),fill=YEL)
    return im

def chunks_of(i):
    f0=round(BND[i]*FPS); f1=round(BND[i+1]*FPS); n=max(1,round((f1-f0)/(CHUNK*FPS)))
    cuts=[f0+round((f1-f0)*k/n) for k in range(n+1)]
    return [(i,k,cuts[k],cuts[k+1]) for k in range(n)]
def render_chunk(task):
    i,k,f0,f1=task; base=SP+BD4+f's{i:02d}_c{k:02d}'
    if os.path.exists(base+'.mp4'): return task,0
    CUE_LOG.clear()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),'-g',str(FPS),base+'.tmp.mp4'],stdin=subprocess.PIPE)
    for fi in range(f0,f1): p.stdin.write(frame4(fi).tobytes())
    p.stdin.close(); rc=p.wait()
    if rc==0:
        json.dump([[t,kd,g_] for (t,kd),g_ in CUE_LOG.items()],open(base+'.sfx.json','w')); os.replace(base+'.tmp.mp4',base+'.mp4')
    return task,rc
def join_scene(i):
    """concat a scene's chunks into build/sNN.mp4 and merge their cue logs into build/sNN.sfx.json"""
    cs=chunks_of(i); parts=[SP+BD4+f's{i:02d}_c{k:02d}' for (_,k,_,_) in cs]
    if not all(os.path.exists(b+'.mp4') for b in parts): return False
    lst=SP+BD4+f's{i:02d}.txt'; open(lst,'w').write(''.join(f"file '{b}.mp4'\n" for b in parts))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',SP+BD4+f's{i:02d}.mp4'],check=True)
    cues={}
    for b in parts:
        for t,kd,g_ in json.load(open(b+'.sfx.json')): cues[(t,kd)]=max(g_,cues.get((t,kd),-99))
    json.dump([[t,kd,g_] for (t,kd),g_ in sorted(cues.items())],open(SP+BD4+f's{i:02d}.sfx.json','w'))
    for b in parts:
        for ext in ('.mp4','.sfx.json'): os.remove(b+ext)
    os.remove(lst); return True
# ------------------------------------------------------------------ sound effects (sfx.py synthesises them)
# Most cues register themselves: ychip/card/disc -> pop, label/qbubble/say -> blip, burst -> sparkle, screen taps -> tap,
# comment cards -> paper, demn -> impact; every cut gets its transition's own sound (TSND). SFX lists what a helper cannot
# know: key points (chime), jokes, the crowd (recorded samples in asset_library/sfx/samples), applause, the CTA swell.
def sfx_cues():
    """transition sounds + cues the helpers logged while rendering (build/sNN.sfx.json) + the manual SFX list"""
    import glob
    auto={}
    for f in glob.glob(SP+BD4+'s[0-9][0-9].sfx.json'):
        for t,k,g_ in json.load(open(f)): auto[(t,k)]=max(g_,auto.get((t,k),-99))
    if not auto: print('note: no build/sNN.sfx.json yet, only transitions + SFX (render once with: all)')
    tr=[[BND[j],*TSND[TRANS[j]]] for j in range(1,NS) if TRANS[j] in TSND]
    return thin_cues(sorted(tr+[[t,k,g_] for (t,k),g_ in auto.items()]+SFX))
SFX_RANK={'impact':6,'thump':4,'crickets':7,'scratch':7,'kaching':7,'boing':7,'flutter':7,'chime':6,'claps':5,'swell':5,'tap':4,'pop':3,'blip':2}     # one main sound per moment; transition + crowd sounds ride along
SFX_GAP={'pop':3.0,'blip':3.0,'sparkle':2.5,'paper':2.0}   # s between two of these that sound (since 12: about 30-40 cues/min)
def thin_cues(cues,run_gap=0.4,moment=0.12):
    """no machine-gun runs: same-kind cues closer than run_gap s chain into one run that sounds once, at its start
    (a row of nodes popping every 0.25 s = one blip; taps 0.6 s apart stay separate), and within one moment only the
    highest-ranked main sound stays (a key chip's chime replaces its pop, a tap replaces the chip pop)"""
    out=[]; prev={}; kept={}
    for t,k,g_ in cues:
        chained=k in prev and t-prev[k]<run_gap and k!='tick'; prev[k]=t       # counter ticks are meant as a run
        if chained: continue
        if k in SFX_GAP and k in kept and t-kept[k]<SFX_GAP[k]: continue
        if k in SFX_RANK:
            rival=[c for c in out if c[1] in SFX_RANK and abs(c[0]-t)<moment]
            if any(SFX_RANK[c[1]]>=SFX_RANK[k] for c in rival): continue
            for c in rival: out.remove(c)
        out.append([t,k,g_]); kept[k]=t
    return cap_cues(out)
def moments(cues,run_gap=0.4):
    """sounding moments the ear counts: a counter's tick run (ticks under run_gap s apart) is one moment, not one per
    tick (20: a 24-tick title roller ate the whole SFX_MAX_PM budget)"""
    n=0; last=-9.0
    for c in cues:
        if not (c[1]=='tick' and c[0]-last<run_gap): n+=1
        if c[1]=='tick': last=c[0]
    return n
SFX_DECOR=('pop','blip','sparkle','paper')   # ornamental sounds the cap may drop; transitions, taps, crowd, chimes stay
def cap_cues(out):
    """episode knob SFX_MAX_PM (cues per minute, e.g. 38; unset = no cap): while the sounding cues (t >= 0) run over
    the budget, drop the ornamental one that sits closest to another cue (it is the least heard)"""
    mx=globals().get('SFX_MAX_PM')
    if not mx: return out
    live=[c for c in out if c[0]>=0]
    if not live: return out
    budget=int(mx*(live[-1][0]+1.0)/60)
    while moments(live)>budget:
        cand=[(min(abs(c[0]-o[0]) for o in live if o is not c),i) for i,c in enumerate(live) if c[1] in SFX_DECOR]
        if not cand: break
        live.pop(min(cand)[1])
    return [c for c in out if c[0]<0]+live
# ------------------------------------------------------------------ cover (assemble.py makes it after every video)
# Feed and profile grids show the cover, cropped to 3:4 around the centre (y 240..1680): keep the title and the key
# visual there, text inside the social safe zone. Per video: the title, the chip and the screen to show.
def cover(out):
    g=999.0; im=bg4(58.0,COVER['bg'])
    logo_w(im,540,300,140,g,0)
    y=470
    for line in COVER['title']: htxt(im,line,540,y,88,g,0); y+=104
    ychip(im,COVER['chip'],540,y+10,g,0,70)
    phone_crop(im,COVER['screen'](),540,y+150,1.15,0,0,0,1.0,fade=(1380,1520))
    t=COVER.get('t') or next(t for t,p_,f in CUES if p_==COVER['pose'])+0.6   # a frame where the presenter makes that gesture
    layer,x,y_=char4.render_presenter(t,CUES,lambda _g:0.0,540,1580,rise_t=-9)
    glow=blob(1180,(255,214,120),0.6); pa(im,glow,540-glow.width//2,1680-glow.height//2,1.0)
    pa(im,layer,x,y_,1.0)
    im.save(SP+out,quality=92); print(SP+out)
_OCR={}
def mark_visible(kind,at,img):
    """None when the indicator lands on the phone screen drawn this frame, else why not (QA, frames --marks and the
    marks sweep). mark() draws on the canvas, so its box counts as off when any corner leaves the screen by more than
    12 px (20: the 'Dimiliki' box floated above the phone while the list scrolled); hl, tap and loupe are drawn on or
    from the screen itself and are checked at their centre."""
    if kind=='loupe-covers': return ('the loupe half covers its own target: centre it on the target (in-place magnifier) '
                                     'or move it clear (callout with leader line)')
    if not (_PH and _PH['m'][3] is img): return None
    x0,y0,k,_=_PH['m']
    pts=[(at[0],at[1]),(at[2],at[3])] if kind.startswith('mark-') and len(at)==4 else \
        [((at[0]+at[2])/2,(at[1]+at[3])/2)] if len(at)==4 else [tuple(at)]
    for px,py in pts:
        sx,sy=(px-x0)*k,(py-y0)*k; p=phone_pt(px,py)
        if not (-12<=sx<=SW+12 and -12<=sy<=SH+12) or (p and p[1]>_PH['fade'][0]):
            return (f'is not visible on the phone (screen {sx:.0f},{sy:.0f} of {SW}x{SH}, fade from {_PH["fade"][0]}): '
                    f'end it before the view moves (t1), or move the view, e.g. view_on(spec, at)')
    return None
def marks_report(im,t):
    """frames --marks: every indicator drawn at t (hl, tap, loupe, mark) -> the text OCR reads under it on the SOURCE
    image (wrong text = wrong coordinates), plus a red crosshair on the still where it lands on the canvas"""
    s=camera_scale(t); fx,fy=LY.FOCUS; d=ImageDraw.Draw(im); seen=set()
    for kind,at,img in MARK_LOG:
        if (kind,at) in seen: continue
        seen.add((kind,at))
        bad=mark_visible(kind,at,img)
        if kind=='loupe-covers': print(f'  MARK!   t={t:6.2f} loupe       {at} {bad}'); continue
        if id(img) not in _OCR: _OCR[id(img)]=LOC.ocr(img)
        L=_OCR[id(img)]
        if len(at)==4: txt=LOC.text_under(L,at)
        else: txt=next((l['text'] for l in L if l['rect'][0]-6<=at[0]<=l['rect'][2]+6 and l['rect'][1]-10<=at[1]<=l['rect'][3]+10),'')
        if txt: print(f'  MARK    t={t:6.2f} {kind:11s} {at} -> {txt!r}')
        else: print(f'  MARK?   t={t:6.2f} {kind:11s} {at} -> no text under it on the frame shown (the screen moved on? '
                    f'an icon or empty field: confirm with locate.py check)')
        if bad: print(f'  MARK!   t={t:6.2f} {kind:11s} {at} {bad}')
        c=((at[0]+at[2])/2,(at[1]+at[3])/2) if len(at)==4 else at
        p=phone_pt(*c) if _PH and _PH['m'][3] is img else None
        if p:
            x=p[0]*s-fx*(s-1); y=p[1]*s-fy*(s-1)
            d.line((x-26,y,x+26,y),fill=(255,30,30),width=3); d.line((x,y-26,x,y+26),fill=(255,30,30),width=3)
def sweep_at(t):
    """marks sweep worker: draw only the scene at t (no presenter, no grade) and return the indicators that miss the
    phone: [(t, kind, at, why)]"""
    MARK_LOG.clear(); SC4[scene_at(t)](t)
    out=[]; seen=set()
    for kind,at,img in MARK_LOG:
        if (kind,at) in seen: continue
        seen.add((kind,at)); bad=mark_visible(kind,at,img)
        if bad: out.append((round(t,2),kind,tuple(at),bad.split(' (')[0].split(':')[0]))
    return out
# ------------------------------------------------------------------ the first three seconds (skill/copywriting.md 2, pelajaran.md A1)
def _zone(im): return np.asarray(im.convert('L').resize((108,192),Image.BILINEAR)).astype(np.float32)[27:125]      # like qa.py
def _move(t):
    """hook worker: (mean change per 0.1 s in the content zone over the second after t, the text on screen at t)"""
    LY.LOG.clear(); f0=int(round(t*FPS)); prev=_zone(frame4(f0)); d=[]
    tx=[(x,b) for k,x,b,_ in LY.LOG if k=='text' and b[3]>b[1]]
    for k in range(1,11):
        cur=_zone(frame4(min(f0+3*k,int(DUR*FPS)-1))); d.append(float(np.abs(cur-prev).mean())); prev=cur
    return float(np.mean(d)),tx
def hook_report(pool):
    """[(status, what)] on the opening: who is on frame 0, their face, the words on screen, and whether the first 3 s
    move at least as much as the rest of the video (in 8 of 10 videos up to 26 they moved less)"""
    out=[]; ok=lambda c,msg,bad='WARN': out.append(('PASS' if c else bad,msg))
    spk=json.load(open(SP+'speakers.json')) if os.path.exists(SP+'speakers.json') else []
    if any(s_.get('role')=='lawan' and s_['t0']<3 for s_ in spk):
        ok(duo_mix(0.0)>0.9,'both characters stand there on frame 0 (DUO from 0, ACTING=True)','FAIL')
    opener=min(spk,key=lambda s_:s_['t0'],default={}).get('role')
    cs,rs=(LCUES,LREACT) if opener=='lawan' and LCUES else (CUES,REACT)
    ok(not cs or not cs[0][1].endswith('think') or any(r[0]<=1.0 for r in rs),'the first speaker shows a feeling within 1 s (not a bare think pose)')
    head=[0.0,1.0,2.0]; rest=[3+k*(DUR-4)/14 for k in range(15)]     # 15 seconds spread over the rest, the same measure as qa.py
    r=pool.map(_move,head+rest,chunksize=1); tx=r[0][1]
    ok(bool(tx),'words on frame 0'+(': '+' / '.join(x for x,_ in tx[:3]) if tx else ' (a muted viewer sees none)'),'FAIL')
    if tx: ok(max(b[3]-b[1] for _,b in tx)>=52,'the hook words are big (tallest %d px, at least 52)'%max(b[3]-b[1] for _,b in tx))
    h=float(np.mean([v for v,_ in r[:len(head)]])); m=float(np.median([v for v,_ in r[len(head):]]))
    ok(h>=m,'second 0 to 3 moves %.2f, the median of the video is %.2f'%(h,m)); return out
if __name__=='__main__':
    _bad=glyphs.scan([os.path.abspath(sys.argv[0]),SP+'script.txt'],FD+'Bold.ttf') if sys.argv[1] in ('frames','all','cover') else []
    if _bad:                          # a box with a cross on screen (ep 11 hook): fail before rendering anything
        for f_,ln,c_,tx in _bad: print(f'  GLYPH   {os.path.basename(f_)}:{ln} {c_!r} U+{ord(c_):04X} not in Poppins: {tx[:70]!r}')
        raise SystemExit('glyphs: draw these as vector icons (glyph()/icon() in engine/scene_kit.py) or remove them')
    if sys.argv[1]=='cover':
        globals().get('card_cover',cover)(sys.argv[2] if len(sys.argv)>2 else 'cover.jpg'); sys.exit()
    # nocap: the lawan bicara's lines already show in a speech bubble (say), so capt.py drops the karaoke caption
    # there (no doubled text on screen); from speakers.json
    _spk=json.load(open(SP+'speakers.json')) if os.path.exists(SP+'speakers.json') else []
    # CAP_KEEP=[t,...] (since 16): a lawan line that contains one of these times keeps its caption (a shortened bubble
    # or no bubble, e.g. the hook drawn as kinetic text)
    _keep=globals().get('CAP_KEEP',[])
    NOCAP=[(s_['t0']-0.1,s_['t1']+0.25) for s_ in _spk if s_.get('role')=='lawan' and not any(s_['t0']<=k_<=s_['t1'] for k_ in _keep)]
    json.dump(dict(hold=HOLD,music_dip=MUSIC_DIP,nocap=NOCAP),open(SP+'timing.json','w'))    # read by qa.py, assemble.py, capt.py
    if sys.argv[1]=='sfx':
        json.dump(sfx_cues(),open(SP+'sfx.json','w')); print(SP+'sfx.json',len(sfx_cues()),'cues'); sys.exit()
    os.makedirs(SP+BD4,exist_ok=True); os.makedirs(SP+'frames',exist_ok=True)
    if sys.argv[1]=='hook' or (sys.argv[1]=='all' and ACTING):        # new episodes: checked before every full render
        from multiprocessing import Pool
        with Pool(int(os.environ.get('SAMBASKU_JOBS',max(2,(os.cpu_count() or 4)-2)))) as p: _hk=hook_report(p)
        print('hook (0 to 3 s)'); [print('  %-4s %s'%r_) for r_ in _hk]
        if sys.argv[1]=='hook': sys.exit(any(r_[0]=='FAIL' for r_ in _hk))
    if sys.argv[1]=='frames':
        import time; t_=time.time()
        gd='--guides' in sys.argv; mk='--marks' in sys.argv; ts_=[float(x) for x in sys.argv[2:] if not x.startswith('--')]
        for t in ts_:
            LY.LOG.clear(); im=frame4(int(t*FPS))
            if gd: LY.guides(im)
            if mk: marks_report(im,int(t*FPS)/FPS if SMOOTH_MOTION else t)
            im.resize((540,960),Image.LANCZOS).save(SP+f'frames/f_{t:07.2f}.png')
            bad,band=LY.audit()
            for k,tx,b,_ in bad: print(f'  UNSAFE  t={t:6.2f} {k:6s} {tx!r} box={b}')
            for k,tx,b,_ in band: print(f'  CAPTION t={t:6.2f} {k:6s} {tx!r} box={b} (in caption band {LY.CAPTION_BAND})')
        print('s/frame',(time.time()-t_)/max(1,len(ts_)))
    elif sys.argv[1]=='marks':
        # marks sweep (since 20): every indicator checked every STEP s (default 0.1) instead of at a few stills, so a
        # box that floats off the phone for half a second while the view scrolls is found before the full render.
        # usage: render_video.py marks [STEP] [T0 T1]
        from multiprocessing import Pool
        a_=[float(x) for x in sys.argv[2:] if not x.startswith('--')]; st=a_[0] if a_ else 0.1
        t0_,t1_=(a_[1],a_[2]) if len(a_)>=3 else (0.0,DUR-0.01)
        ts_=[round(t0_+k*st,3) for k in range(int((t1_-t0_)/st)+1)]
        jobs=int(os.environ.get('SAMBASKU_JOBS',max(2,(os.cpu_count() or 4)-2)))
        with Pool(jobs) as p: res=[r for rs in p.map(sweep_at,ts_,chunksize=4) for r in rs]
        runs={}
        for t,kind,at,why in sorted(res):
            k_=(kind,at,why); r=runs.get(k_)
            if r and t-r[-1][1]<=st*1.5: r[-1][1]=t
            else: runs.setdefault(k_,[]).append([t,t])
        for (kind,at,why),rr in sorted(runs.items(),key=lambda kv:kv[1][0][0]):
            for a,b in rr: print(f'  MARK!   t={a:6.2f}-{b:6.2f} {kind:11s} {at} {why}')
        n=sum(len(v) for v in runs.values())
        print(f'marks sweep: {len(ts_)} frames every {st} s, '+(f'{n} problem ranges (details: frames T --marks; fix, then sweep again)' if n else 'clean'))
    elif sys.argv[1]=='all':
        from multiprocessing import Pool
        jobs=int(os.environ.get('SAMBASKU_JOBS',max(2,(os.cpu_count() or 4)-2)))
        todo=[c for i in range(NS) if not os.path.exists(SP+BD4+f's{i:02d}.mp4') for c in chunks_of(i)]
        todo.sort(key=lambda c:(c[0],c[1]))
        print(f'{len(todo)} chunks on {jobs} processes',flush=True)
        with Pool(jobs) as p:
            for (i,k,_,_),rc in p.imap_unordered(render_chunk,todo):
                if rc: print('chunk failed',i,k,rc,flush=True)
                elif join_scene(i): print('scene',i,'done',flush=True)
        json.dump(sfx_cues(),open(SP+'sfx.json','w')); print(SP+'sfx.json written')

