"""Cut a planet out of a photo on a black background while keeping its glow.

The planet edge is fitted from its lit side; inside the circle everything stays solid (the dark
side is part of the planet). Outside it, the black becomes see-through: each pixel keeps its glow
color with brightness turned into opacity, so the glow blends over any background. Output: a
960x960 image with the planet 800 px wide in the middle, like planet_art.py; glow past 1.1-1.2x
the radius fades out before the frame edge.

    python3 scripts/planet_glow_on_black.py input.jpg web/images/planets/neptune_960.webp
"""
from PIL import Image, ImageDraw; import numpy as np, sys
src,dst=sys.argv[1],sys.argv[2]
im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(float); L=a.max(2); h,w=L.shape
lit=L>120
pts=[]
for y in range(0,h,6):
    r=np.nonzero(lit[y])[0]
    if len(r): pts.append((r.min(),y))            # left edge (lit side)
for x in range(0,w,6):
    c=np.nonzero(lit[:,x])[0]
    if len(c): pts.append((x,c.min()))            # top edge
P=np.array(pts,float)
for k in range(4):
    M=np.c_[2*P[:,0],2*P[:,1],np.ones(len(P))]; cx,cy,c=np.linalg.lstsq(M,(P**2).sum(1),rcond=None)[0]; R=np.sqrt(c+cx*cx+cy*cy)
    err=np.abs(np.hypot(P[:,0]-cx,P[:,1]-cy)-R)
    # keep only the clean lit arc (drops the dark-side points where the threshold cuts inside the planet)
    P=P[err<max(2,np.percentile(err,70))]
print(f'center ({cx:.0f},{cy:.0f}) radius {R:.0f} fit {np.median(err):.2f}px from {len(P)} edge points')
# Glow outside the planet: the background is black, so brightness becomes see-through-ness.
# Each pixel's alpha is its brightness above the background, and its color is lifted to full
# strength so it looks the same over black but blends correctly over the sheet.
bg=3.0
alpha=np.clip((L-bg)/(255-bg),0,1)
col=np.where(alpha[...,None]>0, np.clip(a/np.maximum(alpha[...,None],1e-6),0,255), 0)
# Inside the planet everything is solid (the dark side is part of the planet, not background).
yy,xx=np.mgrid[:h,:w]; d=np.hypot(xx-cx,yy-cy)
Rin=R*0.996
solid=np.clip((Rin-d)+0.5,0,1)          # 1 px soft edge
A=np.maximum(alpha,solid)
C=solid[...,None]*a+(1-solid[...,None])*col
out=Image.fromarray(np.dstack([C,A*255]).round().clip(0,255).astype(np.uint8),'RGBA')
ys,xs=np.nonzero(A>0.02); print('glow reaches', round((np.hypot(xs-cx,ys-cy)).max()/R,3),'x radius')
half=R*1.2
out=out.crop(tuple(round(v) for v in (cx-half,cy-half,cx+half,cy+half))).resize((960,960),Image.LANCZOS)
# fade anything past 1.1-1.2x radius so the frame edge never cuts the glow
y2,x2=np.mgrid[:960,:960]; dd=np.hypot(x2-479.5,y2-479.5)/400; t=np.clip((1.2-dd)/0.1,0,1); fade=t*t*(3-2*t)
o=np.asarray(out).astype(float); o[...,3]*=fade
Image.fromarray(o.round().astype(np.uint8),'RGBA').save(dst,quality=90,method=6)
print('saved',dst)
