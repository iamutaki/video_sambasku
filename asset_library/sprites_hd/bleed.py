"""Prepare a sprite cut from the character sheet for Upscayl (python bleed.py in.png out.png):
1. decontaminate: pixels in the 3-px edge band are a mix of the sprite and the cream sheet background (249,239,214).
   Each one takes the colour of the nearest interior pixel; if more than half of it was background it is dropped.
2. colour bleed: the RGB under transparent pixels takes the nearest visible colour, so the upscaler can't drag hidden
   background colour into the soft edges (white halo)
then: upscayl-bin -n digital-art-4x -s 4 (Upscayl.app/Contents/Resources/bin), into sprites_hd/<group>/"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage
BG=np.array([249,239,214],float)
src,dst=sys.argv[1],sys.argv[2]
a=np.asarray(Image.open(src).convert('RGBA')).copy()
vis=a[...,3]>0
inner=ndimage.binary_erosion(vis,iterations=3)
band=vis&~inner
_,(iy,ix)=ndimage.distance_transform_edt(~inner,return_indices=True)
F=a[iy,ix,:3].astype(float); c=a[...,:3].astype(float)
d=F-BG; n2=(d*d).sum(-1)
t=np.clip(((c-BG)*d).sum(-1)/np.maximum(n2,1),0,1)
ok=band&(n2>60**2)                                   # interior colour clearly differs from the background
a[ok&(t<0.5),3]=0
fix=ok&(t>=0.5)&(np.abs(c-BG).sum(-1)<np.abs(F-BG).sum(-1)*0.85)   # visibly lightened by the background
a[fix,:3]=F[fix].astype(np.uint8)
vis=a[...,3]>0
lab,nl=ndimage.label(vis,structure=np.ones((3,3)))   # 3. drop loose specks (under 12 px) the cut left behind
if nl>1:
    sz=ndimage.sum(vis,lab,range(1,nl+1)); a[np.isin(lab,1+np.nonzero(sz<12)[0]),3]=0
vis=a[...,3]>0
_,(iy,ix)=ndimage.distance_transform_edt(~vis,return_indices=True)
a[...,:3]=a[iy,ix,:3]
Image.fromarray(a).save(dst)
