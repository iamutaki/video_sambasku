import numpy as np, cv2
from PIL import Image
from scipy import ndimage
def clean(img, keep_small=14):
    """remove the white/grey sticker-outline residue and stray fragments from a cut-out sprite"""
    a=np.asarray(img.convert('RGBA')).copy(); H,W=a.shape[:2]
    alpha=a[...,3]>20
    # 1) keep the largest body only
    lab,n=ndimage.label(alpha)
    if n>1:
        sz=ndimage.sum(alpha,lab,range(1,n+1)); keep=1+int(np.argmax(sz)); alpha=ndimage.binary_dilation(lab==keep,iterations=1)&alpha
    rgb=a[...,:3].astype(int); mn=rgb.min(2); mx=rgb.max(2)
    whitish=alpha&(mn>150)&((mx-mn)<60)
    # 2) whitish blobs: big ones or ones touching the outside are residue; tiny interior ones are eye highlights
    outside=~ndimage.binary_fill_holes(alpha)
    near_out=ndimage.binary_dilation(outside,iterations=4)
    lab,n=ndimage.label(whitish,structure=np.ones((3,3)))
    rem=np.zeros_like(alpha)
    for i in range(1,n+1):
        m=lab==i; c=m.sum()
        if c>=keep_small or (m&near_out).any(): rem|=m
    rem=ndimage.binary_dilation(rem,iterations=1)&alpha
    # 3) edge pixels that are light & not skin are fringe
    edge=alpha&~ndimage.binary_erosion(alpha,iterations=2)
    lum=rgb.mean(2); skin=(rgb[...,0]>170)&(rgb[...,0]-rgb[...,2]>45)
    fringe=edge&(lum>105)&~skin
    kill=(rem&near_out)|fringe
    inner=rem&~kill          # interior white blobs -> repaint from neighbours
    alpha2=alpha&~kill
    out=a.copy()
    if inner.any():
        bgr=cv2.cvtColor(out[...,:3],cv2.COLOR_RGB2BGR)
        bgr=cv2.inpaint(bgr,(inner|kill).astype(np.uint8)*255,4,cv2.INPAINT_TELEA)
        out[...,:3]=cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB)
    # tidy: drop leftover specks, smooth 1px edge
    lab,n=ndimage.label(alpha2)
    if n>1:
        sz=ndimage.sum(alpha2,lab,range(1,n+1)); alpha2=lab==(1+int(np.argmax(sz)))
    alpha2=ndimage.binary_opening(alpha2,iterations=1)|(alpha2&ndimage.binary_erosion(alpha2,iterations=1))
    out[...,3]=np.where(alpha2,255,0)
    return Image.fromarray(out,'RGBA')
def clean_chibi(img):
    a=np.asarray(img.convert('RGBA')).copy(); al=a[...,3]>20; rgb=a[...,:3].astype(int)
    cream=al&(rgb[...,0]>215)&(rgb[...,1]>205)&(rgb[...,2]>180)
    lab,k=ndimage.label(cream); kill=np.zeros_like(al)
    for i in range(1,k+1):
        if (lab==i).sum()>600: kill|=(lab==i)
    teal=al&(rgb[...,1]-rgb[...,0]>18)&(rgb[...,2]-rgb[...,0]>8)&(rgb[...,1]>120)
    kill|=ndimage.binary_dilation(teal,iterations=1)&al&(rgb.mean(2)>95)
    kill=ndimage.binary_dilation(kill,iterations=1)&al&(rgb.mean(2)>95)
    al2=al&~kill
    lab,n=ndimage.label(al2)
    if n>1:
        sz=ndimage.sum(al2,lab,range(1,n+1)); al2=lab==(1+int(np.argmax(sz)))
    # white hair-edge residue above the shoes
    H_=al2.shape[0]; up=np.zeros_like(al2); up[:int(H_*0.78)]=True
    mn=rgb.min(2); mx=rgb.max(2); wh=al2&up&(mn>150)&((mx-mn)<60)
    outside=~ndimage.binary_fill_holes(al2); near=ndimage.binary_dilation(outside,iterations=4)
    lab,k=ndimage.label(wh,structure=np.ones((3,3))); rm=np.zeros_like(al2)
    for i in range(1,k+1):
        m=lab==i
        if m.sum()>=10 or (m&near).any(): rm|=m
    rm=ndimage.binary_dilation(rm,iterations=1)&al2&up
    edge=al2&~ndimage.binary_erosion(al2,iterations=2); skin=(rgb[...,0]>170)&(rgb[...,0]-rgb[...,2]>45)
    rm|=edge&up&(rgb.mean(2)>105)&~skin
    al2=al2&~(rm&ndimage.binary_dilation(outside,iterations=5))
    a[...,3]=np.where(al2,255,0); return Image.fromarray(a,'RGBA')

if __name__=='__main__':
    # usage: python3 sprclean.py RAWDIR OUTDIR   (RAWDIR = output of prep.py)
    import sys, os
    RAW=sys.argv[1].rstrip('/')+'/'; OUT=sys.argv[2].rstrip('/')+'/'; os.makedirs(OUT,exist_ok=True)
    for n in ('bust_point','bust_arms','bust_open','bust_think','head_smile','head_laugh'):
        im=Image.open(RAW+n+'.png').convert('RGBA'); c=clean(im); c.save(OUT+n+'.png'); print(n,im.size)
    for n in ('chibi_walk','chibi_run','chibi_cheer','chibi_laptop'):
        im=Image.open(RAW+n+'.png').convert('RGBA'); c=clean_chibi(im); c.save(OUT+n+'.png'); print(n,im.size)
