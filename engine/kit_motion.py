from kit_base import *
import kit_base as V
FOV=1900
def eoe(x): x=cl(x); return 1.0 if x>=1 else 1-2**(-10*x)
def eio3(x): x=cl(x); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
# ---------- background ----------
def blob(sz,col,a):
    y,x=np.mgrid[0:sz,0:sz].astype(np.float32); d=np.sqrt((x-sz/2)**2+(y-sz/2)**2)/(sz/2)
    al=np.clip(1-d,0,1)**2*a; arr=np.zeros((sz,sz,4),np.uint8); arr[...,:3]=col; arr[...,3]=(al*255).astype(np.uint8)
    return Image.fromarray(arr,'RGBA')
def mkbase():
    t=np.linspace(0,1,H,dtype=np.float32)[:,None,None]
    top=np.array((241,245,253),np.float32); bot=np.array((253,249,238),np.float32)
    a=(top*(1-t)+bot*t)*np.ones((1,W,1),np.float32)
    im=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(im)
    return im
BASE=mkbase()
BL=[blob(1100,(110,150,235),0.50),blob(1000,(246,205,100),0.55),blob(900,(150,185,245),0.45)]
_bm=Image.new('L',(620,2400),0); ImageDraw.Draw(_bm).polygon([(330,0),(520,0),(290,2400),(100,2400)],fill=60)
_bm=_bm.filter(ImageFilter.GaussianBlur(40))
BAND=Image.new('RGBA',(620,2400),(190,206,242,0)); BAND.putalpha(_bm)
PARTS=[(random.Random(i).random(),random.Random(i+50).uniform(18,46),random.Random(i+9).randint(30,90),random.Random(i+21).random(),random.Random(i+33).choice([(214,168,46),(110,150,235),(255,255,255)])) for i in range(16)]
_PS={}
def psprite(sz,col):
    k=(sz,col)
    if k not in _PS: _PS[k]=blob(sz,col,0.55)
    return _PS[k]
def bg3(g):
    im=BASE.copy()
    for spr_,(cx,cy) in zip(BL,((150+70*math.sin(g*0.21),330+50*math.cos(g*0.17)),(900+60*math.cos(g*0.19),1480+70*math.sin(g*0.23)),(700+90*math.sin(g*0.15),860+80*math.cos(g*0.2)))):
        pa(im,spr_,int(cx-spr_.width/2),int(cy-spr_.height/2))
    pa(im,BAND,int(430+45*math.sin(g*0.17)),-200); pa(im,BAND,int(-120+35*math.cos(g*0.13)),-100)
    for (x0,sp,sz,ph,col) in PARTS:
        y=H+60-((g*sp+ph*(H+120))%(H+120)); x=x0*W+30*math.sin(g*0.4+ph*6)
        pa(im,psprite(sz,col),int(x-sz/2),int(y-sz/2))
    return im
# ---------- text ----------
def rise(im,txt,x,y,sz,fill=INK,wt='Bold',g=0,t0=0,dur=0.75,anc='l'):
    p=eoe((g-t0)/dur)
    if p<=0.002: return
    lay=tl(txt,sz,fill,wt); xl=x-12 if anc=='l' else (x-lay.width//2 if anc=='c' else x-lay.width+12)
    tmp=Image.new('RGBA',lay.size,(0,0,0,0)); tmp.paste(lay,(0,int((1-p)*sz*1.25)))
    pa(im,tmp,xl,y-8,cl(p*2.5))
def khead(im,lines,x,y,g,t0,sz=74,anc='l'):
    for i,l in enumerate(lines):
        col=INK
        if isinstance(l,tuple): l,col=l
        rise(im,l,x,y+int(i*sz*1.17),sz,col,'Bold',g,t0+0.09*i,0.8,anc)
def ksub(im,lines,x,y,g,t0,sz=32,anc='l',col=MUTED):
    for i,l in enumerate(lines): rise(im,l,x,y+int(i*sz*1.4),sz,col,'Medium',g,t0+0.07*i,0.7,anc)
def rule(im,x,y,g,t0,w=96,anc='l'):
    p=eoe((g-t0)/0.7); ww=int(w*p)
    if ww>0: ImageDraw.Draw(im).rounded_rectangle((x if anc=='l' else x-ww//2,y,(x if anc=='l' else x-ww//2)+ww,y+8),radius=4,fill=GOLD)
def chip_slide(im,txt,x,y,g,t0,col=TEAL,sz=30,anc='c'):
    p=eoe((g-t0)/0.6)
    if p<=0: return
    l=chip_layer(txt,col,sz); xx=x-l.width//2 if anc=='c' else x
    pa(im,l,xx+int((1-p)*-70),y,cl(p*2))
# ---------- lower third ----------
_CD={}
def card_layer(i,n,txt,col):
    k=(i,n,txt)
    if k not in _CD:
        f=font(36,'Bold'); w=max(440,int(f.getlength(txt))+120); h=124; S=2; pad=36
        L=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0))
        sh=Image.new('RGBA',L.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((pad,pad+10,pad+w,pad+h+10),radius=30,fill=(20,34,90,70)); sh=sh.filter(ImageFilter.GaussianBlur(14)); L.alpha_composite(sh)
        c=Image.new('RGBA',(w*S,h*S),(0,0,0,0)); d=ImageDraw.Draw(c)
        d.rounded_rectangle((0,0,w*S-1,h*S-1),radius=30*S,fill=(255,255,255,255),outline=(222,228,242,255),width=2*S)
        d.rounded_rectangle((0,24*S,10*S,(h-24)*S),radius=5*S,fill=col+(255,))
        c=c.resize((w,h),Image.LANCZOS); dd=ImageDraw.Draw(c)
        dd.text((44,20),f'{i+1:02d}',font=font(26,'Medium'),fill=GOLD); dd.text((44+46,20),f'/ {n:02d}',font=font(26,'Medium'),fill=(170,178,200))
        dd.text((44,54),txt,font=f,fill=INK)
        dd.rounded_rectangle((44,h-20,w-44,h-14),radius=3,fill=(226,232,246))
        L.alpha_composite(c,(pad,pad)); _CD[k]=(L,w,h,pad)
    return _CD[k]
def lower_third(im,items,g,side,tend,y=1598):
    cur=-1
    for i,(t0,_) in enumerate(items):
        if g>=t0: cur=i
    if cur<0: return
    n=len(items); cols=(TEAL,GOLD,BROWN,RED,TEAL)
    def put(i,dy,al,dx,prog):
        L,w,h,pad=card_layer(i,n,items[i][1],cols[i%5]); l=L
        if prog is not None:
            l=L.copy(); ImageDraw.Draw(l).rounded_rectangle((pad+44,pad+h-20,pad+44+int((w-88)*cl(prog)),pad+h-14),radius=3,fill=GOLD)
        x=(60 if side=='R' else W-60-w)-pad+dx
        pa(im,l,x,y-pad+dy,al)
    t0=items[cur][0]; tn=items[cur+1][0] if cur+1<n else tend
    pr=(g-t0)/max(0.1,tn-t0)
    if cur>0 and g-t0<0.45:
        q=eio3((g-t0)/0.45); put(cur-1,-int(q*40),1-q,0,1.0)
    p=eoe((g-t0)/0.6)
    if cur==0: put(cur,0,cl(p*2),int((1-p)*(-520 if side=='R' else 520)),pr)
    else: put(cur,int((1-p)*60),cl(p*2),0,pr)
# ---------- character ----------
_S3={}
def spr3(key,h):
    k=(key,h)
    if k not in _S3:
        s=spr(key,h).copy(); a=np.asarray(s.getchannel('A')).astype(np.float32)
        fade=int(h*0.16); a[-fade:]*=np.linspace(1,0,fade)[:,None]
        s.putalpha(Image.fromarray(a.astype(np.uint8))); _S3[k]=s
    return _S3[k]
def character3(im,key,cx,bottom,h,g,t0,bar=True):
    p=eoe((g-t0)/0.9)
    if p<=0: return
    s=spr3(key,h); d=ImageDraw.Draw(im)
    r=int(h*0.47); cyc=bottom-int(h*0.5)+int((1-p)*160)
    pulse=env(g)*14
    disc=Image.new('RGBA',(2*r+80,2*r+80),(0,0,0,0)); dd=ImageDraw.Draw(disc)
    dd.ellipse((40,40,40+2*r,40+2*r),fill=(255,255,255,200)); dd.ellipse((40-pulse,40-pulse,40+2*r+pulse,40+2*r+pulse),outline=GOLD+(190,),width=5)
    pa(im,disc,int(cx-r-40),int(cyc-r-40),cl(p*2))
    bob=-env(g)*10-abs(math.sin(g*2.4))*3
    x=cx-s.width//2; y=bottom-s.height+int(bob)+int((1-p)*160)
    pa(im,s,x,y,cl(p*2)); 
    if bar and p>0.9: bars(im,x+s.width//2-30,y-72,g)
# ---------- screens with taps ----------
def screen3(key,view,hls,taps,g):
    cx,cy,z=view; im=src(key); w=589/z; h=1280/z
    x0=cl(cx-w/2,0,589-w); y0=cl(cy-h/2,0,1280-h)
    sc=im.resize((SW,SH),Image.BICUBIC,box=(x0,y0,x0+w,y0+h)); k=SW/w
    for (ta,tb,rects) in hls:
        s=min(eoe((g-ta)/0.35),eoe((tb-g)/0.3))
        if s<=0.01: continue
        ov=Image.new('RGBA',(SW,SH),(6,18,40,int(120*s))); d=ImageDraw.Draw(ov); pul=3*math.sin(g*6)
        for r in rects: d.rounded_rectangle(((r[0]-x0)*k-pul,(r[1]-y0)*k-pul,(r[2]-x0)*k+pul,(r[3]-y0)*k+pul),radius=16,fill=(0,0,0,0))
        for r in rects: d.rounded_rectangle(((r[0]-x0)*k-pul,(r[1]-y0)*k-pul,(r[2]-x0)*k+pul,(r[3]-y0)*k+pul),radius=16,outline=GOLD+(int(255*s),),width=4)
        sc.paste(ov,(0,0),ov)
    for (t0,(sx,sy)) in taps:
        dt=g-t0
        if 0<=dt<0.9:
            px=(sx-x0)*k; py=(sy-y0)*k; ov=Image.new('RGBA',(SW,SH),(0,0,0,0)); d=ImageDraw.Draw(ov)
            r=18+95*eoe(dt/0.8); a=int(255*(1-cl(dt/0.8)))
            d.ellipse((px-r,py-r,px+r,py+r),outline=GOLD+(a,),width=6)
            a2=int(240*(1-cl(dt/0.55))); d.ellipse((px-16,py-16,px+16,py+16),fill=(255,255,255,a2),outline=GOLD+(a2,),width=4)
            sc.paste(ov,(0,0),ov)
    return sc
def seg_screen3(g,segs):
    i=0
    for j,s in enumerate(segs):
        if g>=s['t0']: i=j
    def draw(s,gg):
        p=eio3((gg-s['t0'])/(s['t1']-s['t0']))
        return screen3(s['key'],lerpv(s['v0'],s['v1'],p),s.get('hl',()),s.get('taps',()),gg)
    s=segs[i]; cur=draw(s,g)
    if i>0 and g<s['t0']+0.5:
        p=eio3((g-s['t0'])/0.5); prev=draw(segs[i-1],min(g,segs[i-1]['t1']))
        out=Image.new('RGB',(SW,SH)); off=int(p*SW); out.paste(prev,(-off,0)); out.paste(cur,(SW-off,0)); return out
    return cur
# ---------- phone 3D ----------
def phone_layer(scr):
    L=PSHADOW.copy(); p=PBASE.copy(); p.paste(scr,(BZ,BZ),PMASK); p.alpha_composite(PTOP); L.alpha_composite(p,(80,80)); return L
def coeffs(dst,srcp):
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,srcp):
        A.append([x,y,1,0,0,0,-u*x,-u*y]); B.append(u); A.append([0,0,0,x,y,1,-v*x,-v*y]); B.append(v)
    return np.linalg.solve(np.array(A,float),np.array(B,float))
def phone3d(im,scr,cx,cy,s=1.0,ry=0.0,rx=0.0,rz=0.0,al=1.0):
    L=phone_layer(scr); w,h=L.size
    dst=[]
    for x,y in ((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)):
        x1=x*math.cos(ry); z1=-x*math.sin(ry)
        y2=y*math.cos(rx)-z1*math.sin(rx); z2=y*math.sin(rx)+z1*math.cos(rx)
        sc=FOV/(FOV+z2); X=x1*sc; Y=y2*sc
        dst.append((w/2+(X*math.cos(rz)-Y*math.sin(rz))*s, h/2+(X*math.sin(rz)+Y*math.cos(rz))*s))
    co=coeffs(dst,[(0,0),(w,0),(w,h),(0,h)])
    out=L.transform((w,h),Image.PERSPECTIVE,co,Image.BICUBIC)
    pa(im,out,int(cx-w/2),int(cy-h/2),al)
def idle(g,ph=0): return 0.09*math.sin(g*0.8+ph),0.04*math.sin(g*0.6+1+ph),8*math.sin(g*1.0+ph)
def logo3(im,cx,top,hgt,g,t0,shine_t=None):
    p=eoe((g-t0)/1.0)
    if p<=0: return
    if hgt not in V._LS: V._LS[hgt]=LOGO.resize((int(LOGO.width*hgt/LOGO.height),hgt),Image.LANCZOS)
    l=V._LS[hgt]; s=0.86+0.14*p; w=int(l.width*s); h=int(l.height*s)
    r=l.resize((w,h),Image.BILINEAR) if s<0.999 else l
    w,h=r.size
    x=int(cx-w/2); y=int(top+(hgt-h)/2); pa(im,r,x,y,cl(p*2))
    if shine_t and shine_t[0]<=g<=shine_t[0]+shine_t[1]:
        q=(g-shine_t[0])/shine_t[1]; a=np.asarray(r)[...,3].astype(np.float32)/255
        yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u=(xx+yy*0.5)/(w+h*0.5); c=q*1.5-0.25
        band=np.clip(1-np.abs(u-c)/0.09,0,1)**1.5
        sh=Image.new('RGBA',(w,h),(255,255,255,0)); sh.putalpha(Image.fromarray((band*a*0.9*255).astype(np.uint8))); im.paste(sh,(x,y),sh)
def sparkle(d,x,y,r,col):
    d.polygon([(x,y-r),(x+r//3,y-r//3),(x+r,y),(x+r//3,y+r//3),(x,y+r),(x-r//3,y+r//3),(x-r,y),(x-r//3,y-r//3)],fill=col)
# ---------- generic phone scene ----------
def pscene3(g,side,lines,subl,items,segs,char,hsz=74,csz=300,hy=170):
    ts=BND_cur[0]; te=BND[BND_cur[1]+1]; im=bg3(g)
    p=eoe((g-ts-0.2)/1.1); ir,irx,iy=idle(g)
    ry=(1-p)*(-0.9 if side=='R' else 0.9)+ir
    phone3d(im,seg_screen3(g,segs),PCX,1032+iy+(1-p)*950,0.9+0.1*p,ry,irx,0,cl(p*3))
    lockup(im,al=eoe((g-ts-0.2)/0.6))
    rule(im,60,hy-34,g,ts+0.3)
    khead(im,lines,60,hy,g,ts+0.35,hsz)
    ksub(im,subl,60,hy+int(len(lines)*hsz*1.17)+14,g,ts+0.9)
    lower_third(im,items,g,side,te)
    character3(im,char,920 if side=='R' else 160,1735,csz,g,ts+0.6)
    return im
# ---------- scenes ----------
def S0(g):
    im=bg3(g)
    logo3(im,540,110,660,g,0.1,(1.2,1.0))
    khead(im,['Mengenal Sambas',('dalam Satu Genggaman',TEAL)],540,800,g,1.15,66,'c')
    rule(im,540,978,g,2.0,520,'c')
    chip_slide(im,'Inovasi digital untuk Kabupaten Sambas',540,1030,g,2.5,TEAL,30)
    e=eoe((g-0.8)/1.0)
    pan=Image.open(AS+'panel_full.png').convert('RGB'); ph=540; pw=int(pan.width*ph/pan.height); pan=pan.resize((pw,ph),Image.LANCZOS)
    m=Image.new('L',pan.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,pw-1,ph-1),radius=30,fill=255)
    py=1190+int((1-e)*600)+int(5*math.sin(g*1.6))
    sh=Image.new('RGBA',(pw+100,ph+100),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((50,70,50+pw,70+ph),radius=30,fill=(30,40,80,100)); sh=sh.filter(ImageFilter.GaussianBlur(20))
    pa(im,sh,540-pw//2-50,py-50,cl(e*2)); im.paste(pan,(540-pw//2,py),m)
    ImageDraw.Draw(im).rounded_rectangle((540-pw//2,py,540+pw//2,py+ph),radius=30,outline=(255,255,255),width=6)
    if e>0.95: bars(im,540+pw//2-40,py-40,g)
    return im
def S1(g):
    ts=BND[1]; im=bg3(g); lockup(im,al=eoe((g-ts-0.2)/0.6))
    rule(im,60,136,g,ts+0.3); khead(im,['Informasi kini',('jadi kebutuhan',TEAL),'penting'],60,170,g,ts+0.35,80)
    e=eoe((g-ts-0.15)/0.9); cx,cy=540,930; d=ImageDraw.Draw(im)
    for k in range(3):
        u=((g*0.3)+k/3)%1; r=330+u*230; a=int(120*(1-u)); 
        ov=Image.new('RGBA',(2*int(r)+10,2*int(r)+10),(0,0,0,0)); ImageDraw.Draw(ov).ellipse((5,5,2*int(r)+5,2*int(r)+5),outline=TEAL+(a,),width=4); pa(im,ov,int(cx-r-5),int(cy-r-5),e)
    disc=Image.new('RGBA',(700,700),(0,0,0,0)); ImageDraw.Draw(disc).ellipse((8,8,692,692),fill=(255,255,255,235),outline=TEAL+(255,),width=6)
    pa(im,disc,cx-350,cy-350,e)
    ch=spr('chibi_laptop',620,True)
    pa(im,ch,int(cx-ch.width/2),int(cy-300+(1-e)*120+math.sin(g*2)*6),cl(e*2))
    if e>0.95: bars(im,cx-59,cy-420,g)
    order=[]
    for i,(k,t0) in enumerate((('search',ts+0.9),('chat',ts+1.5),('pin',ts+2.1),('wifi',ts+2.7))):
        a=i*1.5708+g*0.6+0.4; order.append((math.sin(a),k,t0,a))
    for (dep,k,t0,a) in sorted(order):
        p=eoe((g-t0)/0.6)
        if p<=0: continue
        sc=(0.82+0.2*dep)*p; ic=ICONS[k]; w=max(1,int(130*sc)); r=ic.resize((w,w),Image.BILINEAR)
        x=cx+400*math.cos(a); y=cy+330*math.sin(a)*0.85
        pa(im,r,int(x-w/2),int(y-w/2),cl(p*2))
    ksub(im,['Di tengah perkembangan teknologi yang','semakin pesat, akses informasi menjadi','kebutuhan penting bagi masyarakat.'],540,1360,g,ts+1.2,36,'c')
    return im
def S2(g):
    ts=BND[2]
    segs=[dict(t0=ts,t1=BND[3],key='map',v0=(295,640,1.0),v1=(300,780,1.35),hl=[(ts+7.4,ts+10.2,[(205,735,345,860)])],taps=[(ts+7.5,(275,800))])]
    return pscene3(g,'R',['Kabupaten',('Sambas',TEAL)],['Daerah yang kaya dan patut','dikenal serta dikembangkan'],
        [(14.6,'Sejarah'),(15.45,'Budaya'),(16.4,'Keindahan alam'),(17.5,'Potensi ekonomi')],segs,'bust_open')
def S3(g):
    ts=BND[3]
    segs=[dict(t0=ts,t1=BND[4],key='hub',v0=(295,650,1.0),v1=(295,640,1.12),
      hl=[(22.9,24.9,[row1(223)]),(24.9,26.5,[row2(223)]),(26.5,27.6,[row1(364)]),(27.6,30.6,[row1(505)]),(31.0,34.9,[row1(223),row1(364),row1(505),row2(223)])],
      taps=[(22.95,(223,520)),(24.95,(223,660)),(26.55,(364,520)),(27.65,(505,520))])]
    return pscene3(g,'L',['Potensi berharga,',('dikenalkan ke dunia',TEAL)],['Wisata, budaya, kuliner dan','produk unggulan UMKM lokal'],
        [(23.0,'Wisata Temajuk'),(24.9,'Budaya Melayu'),(26.6,'Kuliner khas'),(27.9,'Produk UMKM lokal')],segs,'bust_arms',hsz=70)
def S4(g):
    ts=BND[4]; im=bg3(g)
    khead(im,['Kini hadir sebuah gagasan','inovasi digital bernama'],540,160,g,ts+0.25,52,'c')
    k=eio3((g-38.1)/0.7); pe=eoe((g-ts-0.4)/1.0); ir,irx,iy=idle(g)
    phone3d(im,screen3('home',(295,300,1.0),(),(),g),540,1010+(1358-1010)*k+iy+(1-pe)*1400,1.0-0.4*k,(1-pe)*-0.8+ir,irx,0,cl(pe*3))
    if g>38.7:
        logo3(im,540,330,560,g,38.7,(39.7,1.0))
        d=ImageDraw.Draw(im); dt=g-38.7
        if dt<1.4:
            for i in range(18):
                a=i*2*math.pi/18+0.3; dist=(230+50*(i%3))*eoe(dt/1.1); r=int((10+8*(i%3))*(1-dt/1.4))
                if r>1: sparkle(d,int(540+dist*math.cos(a)),int(610+dist*math.sin(a)),r,GOLD if i%2==0 else (255,255,255))
        ksub(im,['Satu aplikasi untuk mengenal Sambas'],540,920,g,39.4,34,'c')
    character3(im,'bust_open',920,1735,300,g,ts+0.6)
    return im
def S5(g):
    ts=BND[5]; im=bg3(g); d=ImageDraw.Draw(im); lockup(im,al=eoe((g-ts-0.2)/0.6))
    khead(im,['Menghubungkan masyarakat'],540,160,g,ts+0.3,60,'c'); ksub(im,['dengan informasi dan potensi','Kabupaten Sambas'],540,250,g,ts+0.9,36,'c')
    L=(540,610); C=(540,1090); pills=[(1400,'Informasi',45.8),(1500,'Potensi daerah',46.6),(1600,'Kabupaten Sambas',47.6)]
    def seg(a,b,t0,dur,cnt=3):
        p=eoe((g-t0)/dur)
        if p<=0: return
        bx=a[0]+(b[0]-a[0])*p; by=a[1]+(b[1]-a[1])*p; d.line((a[0],a[1],bx,by),fill=TEAL,width=7)
        if p>0.99:
            for k in range(cnt):
                u=((g*0.5)+k/cnt)%1; x=a[0]+(b[0]-a[0])*u; y=a[1]+(b[1]-a[1])*u; d.ellipse((x-10,y-10,x+10,y+10),fill=GOLD)
    seg((540,845),(540,900),44.4,0.6,1); seg((540,1280),(540,1600),45.5,2.2,4)
    ce=eoe((g-ts-0.4)/0.9)
    if ce>0:
        for k in range(3):
            u=((g*0.45)+k/3)%1; r=int(190+u*200); a=int(130*(1-u)); ov=Image.new('RGBA',(2*r+10,2*r+10),(0,0,0,0)); ImageDraw.Draw(ov).ellipse((5,5,2*r+5,2*r+5),outline=GOLD+(a,),width=4); pa(im,ov,C[0]-r-5,C[1]-r-5,ce)
        r=int(190*ce); d.ellipse((C[0]-r,C[1]-r,C[0]+r,C[1]+r),fill=(255,255,255),outline=GOLD,width=8)
        if ce>0.7:
            mk=MARK.resize((int(MARK.width*250/MARK.height),250),Image.LANCZOS); pa(im,mk,C[0]-mk.width//2,C[1]-125,cl((ce-0.7)*3.3))
    le=eoe((g-44.2)/0.8)
    if le>0:
        r=int(150*le); hd=spr('head_smile',max(2,2*r-16)); m=Image.new('L',(2*r,2*r),0); ImageDraw.Draw(m).ellipse((0,0,2*r-1,2*r-1),fill=255)
        circ=Image.new('RGB',(2*r,2*r),LTEAL); circ.paste(hd,((2*r-hd.width)//2,2*r-hd.height-4),hd); im.paste(circ,(L[0]-r,L[1]-r),m); d.ellipse((L[0]-r,L[1]-r,L[0]+r,L[1]+r),outline=TEAL,width=8)
        rise(im,'Masyarakat',L[0],L[1]+160,40,INK,'Bold',g,44.7,0.6,'c')
    for i,(y,txt,t0) in enumerate(pills): chip_slide(im,txt,540,y-43,g,t0,(TEAL,GOLD,BROWN)[i],36)
    return im
def S6(g):
    ts=BND[6]
    segs=[dict(t0=ts,t1=54.1,key='home',v0=(295,330,1.0),v1=(295,260,1.55),hl=[(50.9,54.0,[(10,158,508,272)])],taps=[(51.0,(295,215))]),
          dict(t0=54.1,t1=BND[7],key='hub',v0=(295,640,1.0),v1=(295,640,1.12),
               hl=[(54.9,55.9,[row2(505)]),(56.2,57.8,[row2(82)]),(58.1,59.9,[row1(223)]),(59.9,61.6,[row1(505)])],
               taps=[(54.95,(505,660)),(56.25,(82,660)),(58.15,(223,520)),(59.95,(505,520))])]
    return pscene3(g,'R',['Satu',('aplikasi',TEAL)],['Mengenal daerah, menemukan informasi,','mengikuti kegiatan, menjelajahi potensi'],
        [(49.9,'Satu aplikasi'),(51.6,'Mengenal daerahnya'),(54.3,'Informasi lokal'),(56.1,'Berbagai kegiatan'),(58.2,'Wisata dan usaha')],segs,'bust_point',hsz=92,csz=290)
def S7(g):
    ts=BND[7]
    segs=[dict(t0=ts,t1=BND[8],key='hub',v0=(295,640,1.0),v1=(470,560,2.0),hl=[(64.6,75.0,[(439,470,571,585)])],taps=[(64.8,(505,520))])]
    return pscene3(g,'L',['Lebih dari',('sekadar informasi',TEAL)],['Sambasku jadi jembatan bagi','pelaku usaha dan masyarakat'],
        [(64.6,'Ruang promosi pelaku UMKM'),(68.9,'Kenalkan produk lokal'),(71.1,'Peluang ekonomi lebih luas')],segs,'bust_think',hsz=70)
def S8(g):
    ts=BND[8]
    segs=[dict(t0=ts,t1=BND[9],key='enc',v0=(295,420,1.0),v1=(295,700,1.0),hl=[(78.5,81.0,[(505,92,579,158)]),(82.0,85.2,[(15,455,575,720)])],taps=[(78.7,(545,125))])]
    return pscene3(g,'R',['Generasi muda',('ikut berkontribusi',TEAL)],['Memperkenalkan identitas dan potensi','daerah lewat teknologi'],
        [(80.4,'Berkontribusi'),(82.4,'Identitas dan potensi daerah'),(84.2,'Lewat teknologi')],segs,'bust_arms',hsz=68)
def S9(g):
    ts=BND[9]
    segs=[dict(t0=ts,t1=BND[10],key='map',v0=(250,900,1.0),v1=(300,600,1.4))]
    return pscene3(g,'L',['Kemajuan bukan',('hanya infrastruktur',TEAL)],['Tetapi tentang masyarakat yang mampu','tumbuh bersama teknologi'],
        [(91.9,'Berkembang'),(92.95,'Berinovasi'),(94.3,'Memanfaatkan teknologi')],segs,'bust_think',hsz=70)
def S10(g):
    ts=BND[10]; im=bg3(g); lockup(im,al=eoe((g-ts-0.2)/0.6)); rule(im,60,136,g,ts+0.3)
    if g<100.1: khead(im,['Bukan sekadar',('aplikasi',TEAL)],60,170,g,ts+0.35,104)
    else: khead(im,['Sebuah langkah','menuju Sambas yang'],60,160,g,100.3,66)
    for i,(t0,txt,col) in enumerate(((102.8,'lebih terhubung',TEAL),(104.35,'lebih dikenal',BROWN),(105.45,'lebih maju',INK))):
        rise(im,txt,60,372+i*125,84,col,'Bold',g,t0,0.7)
    for (key,cx,cy,sc,rz,ry,v,dl,ph) in (('enc',212,1330,0.62,-0.1,0.38,(295,420,1.0),0.35,0.0),('home',868,1330,0.62,0.1,-0.38,(295,330,1.0),0.5,1.5),('hub',540,1250,0.84,0,0,(295,640,1.0),0.15,3.0)):
        e=eoe((g-ts-dl)/1.0); ir,irx,iy=idle(g,ph)
        phone3d(im,screen3(key,v,(),(),g),cx,cy+iy+(1-e)*900,sc,ry*e*0.0+ry+(1-e)*(-0.6 if cx<540 else 0.6 if cx>540 else 0)+ir*0.6,irx,rz,cl(e*3))
    return im
_MB=[None]
def S11(g):
    ts=BND[11]
    if _MB[0] is None:
        m=src('map').crop((0,120,589,1167)).resize((1400,2489),Image.LANCZOS).filter(ImageFilter.GaussianBlur(14))
        _MB[0]=Image.blend(m,Image.new('RGB',m.size,DTEAL),0.74)
    q=(g-ts)/(BND[12]-ts); z=1.12+0.12*q; bw=1400/z; bh=bw*H/W
    cx=700+60*math.sin(g*0.5); cy=1244
    im=_MB[0].resize((W,H),Image.BILINEAR,box=(cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2))
    rise(im,'Dari Sambas,',540,690,118,(255,255,255),'Bold',g,ts+0.3,0.9,'c')
    rise(im,'untuk masyarakat',540,850,92,GOLD,'Bold',g,ts+0.8,0.9,'c')
    rise(im,'Sambas.',540,970,92,GOLD,'Bold',g,ts+0.95,0.9,'c')
    rule(im,540,1110,g,ts+1.3,260,'c')
    return im
def S12(g):
    ts=BND[12]; im=bg3(g); d=ImageDraw.Draw(im)
    for (rx,ry,sz,col,sp) in CONF:
        if g<110.3: break
        y=((g-110.3)*sp*H*0.9+ry*H*1.3)%(H*1.3)-60; d.rectangle((rx*W,y,rx*W+sz,y+sz),fill=col)
    logo3(im,540,110,640,g,ts+0.1,(ts+0.9,1.0))
    for t0,txt,col,y in ((110.75,'Satu Aplikasi,',INK,800),(112.0,'Banyak Manfaat.',(190,140,25),920)): rise(im,txt,540,y,96,col,'Bold',g,t0,0.7,'c')
    e=eoe((g-ts)/1.0); ch=spr('chibi_cheer',560,True)
    pa(im,ch,int(540-ch.width/2),int(1700-ch.height+(1-e)*300-abs(math.sin(g*3.2))*12),cl(e*2))
    if g>=CTA_T-0.05:
        k=cl((g-CTA_T)/0.9); c0=cta_img(); z=1.0+0.05*cl((g-CTA_T)/(DUR-CTA_T))
        nw,nh=int(W*z),int(H*z); c=c0.resize((nw,nh),Image.BILINEAR).crop(((nw-W)//2,(nh-H)//2,(nw-W)//2+W,(nh-H)//2+H))
        r=eio3(k)*1300; a=np.clip(r-DD+0.5,0,1); ring=np.clip(1-np.abs(DD-(r+16))/16,0,1)*(DD>r)
        A_=np.asarray(im).astype(np.float32); B_=np.asarray(c).astype(np.float32)
        o=A_*(1-a[...,None])+B_*a[...,None]; o=o*(1-ring[...,None]*0.9)+np.array(GOLD,np.float32)*ring[...,None]*0.9
        im=Image.fromarray(o.astype(np.uint8))
    return im
SC3=[S0,S1,S2,S3,S4,S5,S6,S7,S8,S9,S10,S11,S12]
DD=np.sqrt((XX-540)**2+(YY-1000)**2).astype(np.float32)
def iris(im,mode,p):
    r=eio3(p)*1250; a_=np.asarray(im).astype(np.float32)
    if mode=='cover': al=np.clip(r-DD+0.5,0,1); ring=np.clip(1-np.abs(DD-(r+16))/16,0,1)*(DD>r)
    else: al=np.clip(DD-r+0.5,0,1); ring=np.clip(1-np.abs(DD-(r-16))/16,0,1)*(DD<r)
    a_=a_*(1-al[...,None])+np.array(DTEAL,np.float32)*al[...,None]
    a_=a_*(1-ring[...,None])+np.array(GOLD,np.float32)*ring[...,None]
    return Image.fromarray(a_.astype(np.uint8))
def frame3(fi):
    g=fi/FPS; i=max(j for j in range(NS) if g>=BND[j]-1e-6) if g<BND[-1] else NS-1
    BND_cur[0]=BND[i]; BND_cur[1]=i
    im=SC3[i](g)
    if i not in (11,12):
        q=(g-BND[i])/(BND[i+1]-BND[i]); z=1.0+0.035*q; bw=W/z; bh=H/z
        im=im.resize((W,H),Image.BILINEAR,box=((W-bw)/2,(H-bh)/2,(W+bw)/2,(H+bh)/2))
    if i>0 and g<BND[i]+WD: im=iris(im,'reveal',(g-BND[i])/WD)
    if i<NS-1 and g>BND[i+1]-WD: im=iris(im,'cover',1-(BND[i+1]-g)/WD)
    ImageDraw.Draw(im).rectangle((0,H-8,int(W*g/DUR),H),fill=GOLD)
    return im
BD3='build3/'
def render_scene3(i):
    f0=round(BND[i]*FPS); f1=round(BND[i+1]*FPS)
    tmp=SP+BD3+f's{i:02d}.tmp.mp4'; fin=SP+BD3+f's{i:02d}.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),'-g','30',tmp],stdin=subprocess.PIPE)
    for fi in range(f0,f1): p.stdin.write(frame3(fi).tobytes())
    p.stdin.close(); rc=p.wait()
    if rc==0: os.replace(tmp,fin)
    return i,rc
if __name__=='__main__':
    os.makedirs(SP+BD3,exist_ok=True); os.makedirs(SP+'frames3',exist_ok=True)
    if sys.argv[1]=='frames':
        import time; t_=time.time()
        for t in [float(x) for x in sys.argv[2:]]: frame3(int(t*FPS)).resize((540,960),Image.LANCZOS).save(SP+f'frames3/f_{t:07.2f}.png')
        print('s/frame',(time.time()-t_)/max(1,len(sys.argv)-2))
    elif sys.argv[1]=='all':
        from multiprocessing import Pool
        order=sorted([i for i in range(NS) if not os.path.exists(SP+BD3+f's{i:02d}.mp4')],key=lambda i:-(BND[i+1]-BND[i]))
        print('todo',order,flush=True)
        with Pool(2) as p:
            for r in p.imap_unordered(render_scene3,order): print(r,flush=True)
