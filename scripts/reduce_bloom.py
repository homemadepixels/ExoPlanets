"""Make a planet's glow lighter in one direction only (default: the upper right, by 15%).

Works on a finished 960x960 planet image. Only the glow's opacity changes: the planet and its
soft edge (within 380 px of the center) are untouched. The change is full within 30 degrees of
the chosen direction and fades out by 80 degrees, so there is no visible seam.

    python3 scripts/reduce_bloom.py web/images/planets/uranus_960.webp out.webp
"""
from PIL import Image; import numpy as np, sys
src,dst=sys.argv[1],sys.argv[2]; amount=0.15
im=Image.open(src).convert('RGBA'); a=np.asarray(im).astype(float); h,w=a.shape[:2]; al=a[...,3]/255
ys,xs=np.nonzero(al>0.98); cy,cx=ys.mean(),xs.mean()
yy,xx=np.mgrid[:h,:w]; d=np.hypot(xx-cx,yy-cy); ang=np.degrees(np.arctan2(-(yy-cy),xx-cx))
def ss(x): x=np.clip(x,0,1); return x*x*(3-2*x)
diff=np.abs((ang-45+180)%360-180)            # degrees away from the upper-right direction
aw=1-ss((diff-30)/50)                         # full within 30 deg, gone by 80 deg
rw=ss((d-380)/20)                             # leave the planet and its soft edge alone; full from 400 px out
k=1-amount*aw*rw
out=a.copy(); out[...,3]=al*k*255
Image.fromarray(out.round().clip(0,255).astype(np.uint8),'RGBA').save(dst,quality=90,method=6)
