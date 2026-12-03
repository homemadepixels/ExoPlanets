"""Cut a planet out of a photo on a black background while keeping its glow.

The planet edge is fitted from its lit side; inside the circle everything stays solid (the dark
side is part of the planet). Outside it, the black becomes see-through: each pixel keeps its glow
color with brightness turned into opacity, so the glow blends over any background. Output: a
960x960 image with the planet 800 px wide in the middle, like planet_art.py; glow past 1.1-1.2x
the radius fades out before the frame edge.

    python3 scripts/planet_glow_on_black.py input.jpg web/images/planets/neptune_960.webp [sides] [edge brightness, default 120] [angles a0:a1] [solid fraction]

solid fraction: how much of the radius is kept fully solid (default 0.996). For a soft-edged or
slightly out-of-round planet use less (e.g. 0.93), so its real edge comes from the photo.

angles: for a soft-edged planet, find the edge where brightness falls to half, along lines out
from the center between these angles (0 = right, 90 = down), leaving out the sides with glow.

sides: which edges to measure the planet from, e.g. left,top (default) or left. Use sides with a
sharp edge; where the glow sits on the edge it blurs it and throws the measurement off.
"""
from PIL import Image, ImageDraw; import numpy as np, sys
src,dst=sys.argv[1],sys.argv[2]
sides=(sys.argv[3] if len(sys.argv)>3 else 'left,top').split(',')
thr=float(sys.argv[4]) if len(sys.argv)>4 else 120   # brightness that counts as planet when finding the edge
im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(float); L=a.max(2); h,w=L.shape
lit=L>thr
pts=[]
for y in range(0,h,6):
    r=np.nonzero(lit[y])[0]
    if len(r) and 'left' in sides: pts.append((r.min(),y))
    if len(r) and 'right' in sides: pts.append((r.max(),y))
for x in range(0,w,6):
    c=np.nonzero(lit[:,x])[0]
    if len(c) and 'top' in sides: pts.append((x,c.min()))
    if len(c) and 'bottom' in sides: pts.append((x,c.max()))
P=np.array(pts,float)
if len(sys.argv)>5:
    # Soft-edged planet: the edge is where brightness falls to half of the planet just inside it,
    # measured along lines out from a first guess of the center, over the given angles (degrees,
    # 0 = right, 90 = down), so the sides with glow can be left out.
    a0,a1=map(float,sys.argv[5].split(':'))
    M=np.c_[2*P[:,0],2*P[:,1],np.ones(len(P))]; gx,gy,gc=np.linalg.lstsq(M,(P**2).sum(1),rcond=None)[0]; gR=np.sqrt(gc+gx*gx+gy*gy)
    pts=[]
    for _ in range(2):
        for deg in np.arange(a0,a1,2):
            t=np.radians(deg); rs=np.arange(gR*0.6,gR*1.3)
            xs=(gx+rs*np.cos(t)).astype(int); ys=(gy+rs*np.sin(t)).astype(int)
            ok=(xs>=0)&(xs<w)&(ys>=0)&(ys<h); v=np.zeros(len(rs)); v[ok]=L[ys[ok],xs[ok]]
            inner=np.median(v[(rs>gR*0.75)&(rs<gR*0.85)]); below=np.nonzero((v<inner*0.5)&(rs>gR*0.85))[0]
            if len(below): pts.append((gx+rs[below[0]]*np.cos(t), gy+rs[below[0]]*np.sin(t)))
        P=np.array(pts,float); M=np.c_[2*P[:,0],2*P[:,1],np.ones(len(P))]
        gx,gy,gc=np.linalg.lstsq(M,(P**2).sum(1),rcond=None)[0]; gR=np.sqrt(gc+gx*gx+gy*gy); pts=[]
for k in range(4):
    M=np.c_[2*P[:,0],2*P[:,1],np.ones(len(P))]; cx,cy,c=np.linalg.lstsq(M,(P**2).sum(1),rcond=None)[0]; R=np.sqrt(c+cx*cx+cy*cy)
    err=np.abs(np.hypot(P[:,0]-cx,P[:,1]-cy)-R)
    # keep only the clean lit arc (drops the dark-side points where the threshold cuts inside the planet)
    P=P[err<max(2,3*np.median(err))]       # drop only stray points
print(f'center ({cx:.0f},{cy:.0f}) radius {R:.0f} fit {np.median(err):.2f}px from {len(P)} edge points')
# Glow outside the planet: the background is black, so brightness becomes see-through-ness.
# Each pixel's alpha is its brightness above the background, and its color is lifted to full
# strength so it looks the same over black but blends correctly over the sheet.
bg=3.0
yy,xx=np.mgrid[:h,:w]; d=np.hypot(xx-cx,yy-cy)
if len(sys.argv)>6:
    # Soft edge: judge each pixel against how bright the planet is just inside the edge in that
    # direction, so the planet's own rim stays solid and only its fade into space turns see-through.
    ang=((np.degrees(np.arctan2(yy-cy,xx-cx))+360)%360).astype(int)
    ring=(d>R*0.82)&(d<R*0.9); ref=np.zeros(360)
    for k in range(360): v=L[ring&(ang==k)]; ref[k]=np.median(v) if len(v) else 255
    ref=np.convolve(np.r_[ref[-10:],ref,ref[:10]],np.ones(21)/21,'same')[10:-10]   # smooth around the circle
    alpha=np.clip((L-bg)/(ref[ang]-bg),0,1)
else:
    alpha=np.clip((L-bg)/(255-bg),0,1)
col=np.where(alpha[...,None]>0, np.clip(a/np.maximum(alpha[...,None],1e-6),0,255), 0)
# Inside the planet everything is solid (the dark side is part of the planet, not background).
Rin=R*(float(sys.argv[6]) if len(sys.argv)>6 else 0.996)   # fully solid inside this; past it, brightness sets opacity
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
