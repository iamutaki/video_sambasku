import json, math
import numpy as np
import skia
from PIL import Image
from shapely.geometry import shape
import config as C
W,H=1080,1920
# The GeoJSON (GADM, not redistributable) is optional: without it every module still imports and only the map scenes
# stop, with the reason, when they are rendered.
try: GF=C.geo_path(); _GEO_ERR=None
except SystemExit as e: GF=None; _GEO_ERR=str(e)
_g=json.load(open(GF)) if GF else {'features':[]}
FEAT={}
for f in _g['features']:
    n=f['properties']['NAME_2']; s=shape(f['geometry'])
    tol=0.0015 if n in('Sambas','Singkawang','Bengkayang','Landak') else 0.01
    FEAT[n]=s.simplify(tol,preserve_topology=True)
def _path(geom):
    p=skia.Path()
    polys=geom.geoms if hasattr(geom,'geoms') else [geom]
    for poly in polys:
        for ring in [poly.exterior]+list(poly.interiors):
            c=list(ring.coords)
            p.moveTo(c[0][0],-c[0][1])
            for x,y in c[1:]: p.lineTo(x,-y)
            p.close()
    return p
PATHS={n:_path(s) for n,s in FEAT.items()}
CENT={n:(s.representative_point().x,s.representative_point().y) for n,s in FEAT.items()}
SAMBAS=FEAT.get('Sambas')
# anchor places (verified inside the polygon / at the coast tip of the polygon)
PLACES={'Temajuk':(109.640,2.040),'Kota Sambas':(109.300,1.360)}

class Cam:
    def __init__(s,cx,cy,sc,cyoff=0.0): s.cx,s.cy,s.sc=cx,cy,sc; s.oy=cyoff
    def proj(s,lon,lat,ox=W/2,oy=H/2): return (ox+(lon-s.cx)*s.sc, oy-(lat-s.cy)*s.sc)

_buf=np.zeros((H,W,4),np.uint8)
_info=skia.ImageInfo.Make(W,H,skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType)
_surf=skia.Surface.MakeRasterDirect(_info,_buf,W*4) if hasattr(skia.Surface,'MakeRasterDirect') else skia.Surface(_buf)

def _paint(col,style=skia.Paint.kFill_Style,w=0,blur=0,aa=True):
    p=skia.Paint(AntiAlias=aa,Style=style,StrokeWidth=w)
    p.setColor(skia.Color(*col))
    if blur>0: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    return p

def render(cx,cy,sc,ox=W/2,oy=H/2,sam_a=1.0,glow=1.0,oth_fill=(26,42,92),oth_line=(58,82,148),oth_a=1.0,
           sam_fill=(236,176,44),sam_line=(255,236,170),hl=None,labels=True,sambas_pulse=0.0):
    if _GEO_ERR: raise SystemExit(_GEO_ERR)
    c=_surf.getCanvas(); c.clear(skia.Color(0,0,0,0)); c.save()
    c.translate(ox,oy); c.scale(sc,sc); c.translate(-cx,cy)
    lw=1.6/sc
    step=1.0 if sc<300 else (0.25 if sc<900 else 0.1)
    gp=_paint((150,180,255,22),skia.Paint.kStroke_Style,1.6/sc)
    lo0=math.floor((cx-(W/2+300)/sc)/step)*step; lo1=cx+(W/2+300)/sc; la0=math.floor((cy-(H/2+700)/sc)/step)*step; la1=cy+(H/2+700)/sc
    x=lo0
    while x<=lo1: c.drawLine(x,-la1-1,x,-la0+1,gp); x+=step
    y=la0
    while y<=la1: c.drawLine(lo0-1,-y,lo1+1,-y,gp); y+=step
    for n,p in PATHS.items():
        if n=='Sambas': continue
        a=int(255*oth_a)
        f=_paint(oth_fill+(a,)); c.drawPath(p,f)
        c.drawPath(p,_paint(oth_line+(int(a*0.9),),skia.Paint.kStroke_Style,lw*1.1))
    if hl and hl in PATHS and hl!='Sambas':
        c.drawPath(PATHS[hl],_paint((90,130,230,110)))
    p=PATHS['Sambas']
    if glow>0 and sam_a>0:
        c.drawPath(p,_paint(sam_fill+(int(120*glow*sam_a),),skia.Paint.kStroke_Style,26/sc*(1+0.25*sambas_pulse),blur=22/sc))
        c.drawPath(p,_paint(sam_fill+(int(170*glow*sam_a),),skia.Paint.kStroke_Style,9/sc,blur=7/sc))
    # fill with vertical gradient for depth
    b=p.getBounds()
    sh=skia.GradientShader.MakeLinear([skia.Point(b.centerX(),b.top()),skia.Point(b.centerX(),b.bottom())],
        [skia.Color(255,206,84,int(255*sam_a)),skia.Color(*sam_fill,int(255*sam_a)),skia.Color(214,140,30,int(255*sam_a))],[0,0.5,1])
    fp=skia.Paint(AntiAlias=True,Style=skia.Paint.kFill_Style); fp.setShader(sh); c.drawPath(p,fp)
    c.drawPath(p,_paint(sam_line+(int(255*sam_a),),skia.Paint.kStroke_Style,lw*1.8))
    c.restore()
    img=_surf.makeImageSnapshot()
    return Image.fromarray(_buf.copy(),'RGBA')   # premultiplied; treat as straight (edges slightly dark, fine on dark bg)

def line(c_img_cam,pts,col,w,dash=None,prog=1.0,ox=W/2,oy=H/2):
    pass
