"""Cut a planet out of a photo on a black background, as carousel art with no glow.

The planet's shadow side fades into the black, so its edge is found from the lit side only: the
right end of each row, plus the top and bottom of each column on the lit half. A best-fit circle
through those points gives the whole outline, including the dark side. The planet is cut out with
a smooth edge and placed 800 px wide in the middle of a transparent 960x960 image, the same frame
as the glow images from planet_art.py, so every planet lines up in the carousel.

    python3 scripts/planet_cutout.py input.jpg web/images/planets/mercury_960.webp [lit side: right|left]
"""
import sys
import numpy as np
from PIL import Image, ImageDraw

src, dst = sys.argv[1], sys.argv[2]
side = sys.argv[3] if len(sys.argv) > 3 else 'right'
im = Image.open(src).convert('RGB')
lit = np.asarray(im).astype(float).mean(2) > 25
h, w = lit.shape
ys, xs = np.nonzero(lit); mid = (xs.min() + xs.max()) / 2

pts = []
for y in range(0, h, 8):
    r = np.nonzero(lit[y])[0]
    if len(r): pts.append((r.max() if side == 'right' else r.min(), y))
for x in range(0, w, 8):
    if (x < mid) if side == 'right' else (x > mid): continue
    c = np.nonzero(lit[:, x])[0]
    if len(c): pts += [(x, c.min()), (x, c.max())]
P = np.array(pts, float)
for _ in range(3):
    M = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]
    cx, cy, c = np.linalg.lstsq(M, (P ** 2).sum(1), rcond=None)[0]
    R = np.sqrt(c + cx * cx + cy * cy)
    err = np.abs(np.hypot(P[:, 0] - cx, P[:, 1] - cy) - R)
    P = P[err < max(3, np.percentile(err, 85))]
print(f'planet center ({cx:.0f}, {cy:.0f}), radius {R:.0f} px, edge fit within {np.median(err):.1f} px')

R -= R * 0.004                       # cut just inside the edge so no black rim shows
half = R * 1.2
crop = im.crop(tuple(round(v) for v in (cx - half, cy - half, cx + half, cy + half))).resize((960, 960), Image.LANCZOS)
S = 4                                # smooth edge: draw the circle 4x larger, then shrink it
mask = Image.new('L', (960 * S, 960 * S), 0)
ImageDraw.Draw(mask).ellipse((80 * S, 80 * S, 880 * S - 1, 880 * S - 1), fill=255)
out = crop.convert('RGBA'); out.putalpha(mask.resize((960, 960), Image.LANCZOS))
out.save(dst, quality=90, method=6)
print('saved', dst)
