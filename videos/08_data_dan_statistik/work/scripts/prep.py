from PIL import Image, ImageDraw
import numpy as np, collections, os
import sys, config as C
# usage: python3 prep.py [SHEET.png] [OUTDIR]   -> raw cut-outs; then run sprclean.py on OUTDIR
# The crop boxes below match the SambasKu presenter character sheet (1536x1024-ish). A different sheet needs new boxes.
SHEET=sys.argv[1] if len(sys.argv)>1 else C.find('sheet')
S=(sys.argv[2] if len(sys.argv)>2 else C.WORK+'assets_raw').rstrip('/')+'/'; os.makedirs(S,exist_ok=True)
sp=Image.open(SHEET).convert('RGB')
crops={
 'bust_point':(450,360,725,680),
 'bust_arms':(735,360,965,680),
 'bust_open':(985,365,1285,680),
 'bust_think':(1285,365,1515,680),
 'head_smile':(465,30,730,330),
 'head_laugh':(735,30,985,330),
 'chibi_walk':(440,705,590,980),
 'chibi_run':(590,705,780,980),
 'chibi_cheer':(795,705,1010,985),
 'chibi_laptop':(1005,745,1205,990),
}
def cutout(im,tol=34):
    a=np.array(im).astype(int); h,w,_=a.shape
    bg=np.array([251,240,219])
    d=np.abs(a-bg).sum(2)
    cand=d<tol*1.6
    seen=np.zeros((h,w),bool); q=collections.deque()
    for x in range(w):
        for y in (0,h-1):
            if cand[y,x] and not seen[y,x]: seen[y,x]=True;q.append((y,x))
    for y in range(h):
        for x in (0,w-1):
            if cand[y,x] and not seen[y,x]: seen[y,x]=True;q.append((y,x))
    while q:
        y,x=q.popleft()
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            ny,nx=y+dy,x+dx
            if 0<=ny<h and 0<=nx<w and cand[ny,nx] and not seen[ny,nx]:
                seen[ny,nx]=True;q.append((ny,nx))
    al=np.where(seen,0,255).astype(np.uint8)
    out=np.dstack([a.astype(np.uint8),al])
    o=Image.fromarray(out,'RGBA')
    bb=o.getbbox(); return o.crop(bb)
sheet=Image.new('RGB',(1800,700),(120,160,160)); x=0
for k,b in crops.items():
    c=cutout(sp.crop(b)); c.save(S+k+'.png')
    t=c.copy(); 
    sheet.paste(t,(x,10),t); x+=t.width+10
    print(k,c.size)
sheet.save(S+'_contact.png')
# full-body panel + mic panel
sp.crop((0,0,452,1024)).save(S+'panel_full.png')
sp.crop((1210,705,1515,990)).save(S+'panel_mic.png')
