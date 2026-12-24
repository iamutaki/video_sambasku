"""Shared motion checks. Run from a prepared episode, e.g. videos/12_layanan_publik."""
import math

import numpy as np
from PIL import Image, ImageDraw

from boot import kit


def check_screen(scene):
    # A bright line pans across one source pixel in quarter-pixel steps.
    w,h=scene['SW'],scene['SH']
    src=Image.new('RGB',(w,h+4))
    ImageDraw.Draw(src).rectangle((0,99,w,102),'white')
    errors=[]
    for top in (0,0.25,0.5,0.75,1):
        screen=scene['screen4'](src,(w/2,top,1))
        col=np.asarray(screen)[:,w//2,0]
        center=np.average(np.arange(h)+0.5,weights=col)
        errors.append(abs(center-(101-top)))
    assert max(errors)<0.1, errors
    screen=scene['screen4'](src,(w/2,100.5,1))
    assert screen.getpixel((0,h-1))==(10,10,12)
    for y in (545.25,545.75):
        scene['phone_crop'](Image.new('RGB',(1080,1920)),screen,540.25,y,1.35)
        point=scene['phone_pt'](w/2,200.5)
        assert np.allclose(point,(540.25,y+(scene['BZ']+100)*1.35)),point
    print(f'PASS fractional pan (max error {max(errors):.3f} px), edge fill and phone coordinates')


def check_camera(scene):
    scene.update(BND=[0,4,8],NS=2,DRIFT=0.015,PUNCH=[(1,0.04)])
    scene['char4'].REACT=[(1,'shock')]
    drift,scale=scene['drift_scale'],scene['camera_scale']
    assert math.isclose(scale(1.2),drift(1.2)*1.09)  # strongest accent, never both
    scene['PUNCH']=[]
    for key in ('READ','CALM'):
        scene[key]=[(1.3,1.5)]
        for g in (1.2,1.4,1.6):
            assert scale(g)==drift(g)
        scene[key]=[]
    assert math.isclose(scale(4-1e-5),scale(4+1e-5))
    # A cross at the focal point cannot move under zoom.
    target=Image.new('RGB',(1080,1920))
    x,y=scene['LY'].FOCUS
    ImageDraw.Draw(target).rectangle((x-2,y-2,x+1,y+1),'white')
    out=scene['camera_move'](target,1.2)
    assert out.size==target.size
    assert out.getbbox() and np.allclose(np.array(out.getbbox()).reshape(2,2).mean(0),(x,y))
    print('PASS camera focus, continuous drift, single accent, READ and CALM')


def check_transitions(scene):
    nav=scene['vnav']
    w,h=scene['SW'],scene['SH']
    base=Image.new('RGB',(w,h))
    panel=Image.new('RGB',(w,h),'navy')
    panel.info['src_map']=(0,40,2,None)
    ImageDraw.Draw(panel).rectangle((0,120,w,125),'yellow')
    loc=[]
    for u in (0,0.25,0.5,0.75,1):
        a=nav(u,0,lambda:base,lambda:panel,'sheet',1,sheet_y=100)
        b=nav(1-u,0,lambda:panel,lambda:base,'unsheet',1,sheet_y=100)
        assert a.tobytes()==b.tobytes()
        if u==0:
            assert a is base
            continue
        rows=np.flatnonzero(np.asarray(a)[:,0,0])
        assert len(rows)==6
        loc.append(rows[0])
        if u<1: assert 'src_map' not in a.info
        else: assert a is panel
    assert all(x>y for x,y in zip(loc,loc[1:])) and loc[-1]==120,loc
    a=Image.new('RGB',(1080,1920))
    b=Image.new('RGB',a.size,'white')
    for u in (0,0.5,1):
        out=scene['trans']('stack',a,b,u,0)
        assert np.count_nonzero(np.asarray(out)[:,540,0]==255)==int(u*a.height)
    print('PASS sheet travel and reversal, source mapping, stack endpoints and midpoint')


if __name__=='__main__':
    scene={'__name__':'check_motion'}
    kit(scene,'scene_kit')
    scene['SMOOTH_MOTION']=True
    kit(scene,'scene_main')
    check_screen(scene)
    check_camera(scene)
    check_transitions(scene)
