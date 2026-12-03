"""Soften where a planet's glow fades into transparency, so it has no visible outer edge.

Works on a finished 960x960 planet image (planet in the middle). Outside the solid planet, the
glow's opacity is multiplied by a long, gentle falloff that starts just past the planet edge and
reaches zero before the frame edge, then lightly blurred so the last bit of glow tapers smoothly.
The planet itself is untouched.

    python3 scripts/soften_glow.py web/images/planets/uranus_960.webp out.webp [start end power blur]

start, end: where the falloff begins and ends, in pixels from the image center (default 400 479)
power: how quickly it fades after it begins; higher fades sooner (default 0.9)
blur: softening of the glow, in pixels (default 8)
"""
from PIL import Image; import numpy as np, sys
from scipy.ndimage import gaussian_filter
src, dst = sys.argv[1], sys.argv[2]
start, end, power, blur = (float(v) for v in (sys.argv[3:7] + ['400', '479', '0.9', '8'][len(sys.argv[3:7]):]))
im = Image.open(src).convert('RGBA'); a = np.asarray(im).astype(float); h, w = a.shape[:2]
al = a[..., 3] / 255
# center of the solid planet
ys, xs = np.nonzero(al > 0.98); cy, cx = ys.mean(), xs.mean()
yy, xx = np.mgrid[:h, :w]; d = np.hypot(xx - cx, yy - cy)
# glow only: everything past the solid disk
solid = d < start - 4
glow = np.where(solid, 0, al)
# blur the glow (premultiplied, so its color carries into the softened tail)
def gblur(x): return gaussian_filter(x, blur)
s = np.clip((d - start) / (end - start), 0, 1)
mixb = s * s * (3 - 2 * s)                          # near the planet keep the sharp glow, further out use the blurred one
g2 = (1 - mixb) * glow + mixb * gblur(glow)
fall = (1 - s) ** power                              # long, gentle fade to zero
newA = np.where(d < start, al, g2 * fall)            # the planet and its own rim stay as they were
# color: blurred premultiplied color / blurred alpha, so the faint tail keeps the glow's tint
rgb = a[..., :3]
prem = [gblur(rgb[..., k] / 255 * glow) for k in range(3)]
gb = np.maximum(gblur(glow), 1e-4)
tint = np.dstack([p / gb for p in prem]) * 255
C = np.where(solid[..., None] | (d[..., None] < start), rgb, (1 - mixb[..., None]) * rgb + mixb[..., None] * tint)
out = np.dstack([C, newA * 255]).round().clip(0, 255).astype(np.uint8)
Image.fromarray(out, 'RGBA').save(dst, quality=90, method=6)
print('saved', dst)
