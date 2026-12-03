"""Turn a planet picture (transparent background, optional glow) into carousel art.

Finds the planet's round edge, then crops a square 1.2x the planet's width around its center and
scales it to 960x960, so the planet is 800 px wide in the middle and any glow fits around it.

    python3 scripts/planet_art.py input.png web/images/planets/jupiter_960.webp
"""
import sys
import numpy as np
from PIL import Image

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGBA')
A = np.asarray(im)[:, :, 3].astype(float)
solid = A >= 250                      # the planet is fully opaque; the glow is see-through

# Points along the planet's edge: left and right ends of each row, top and bottom of each column
h, w = solid.shape
pts = []
for y in range(0, h, 8):
    r = np.nonzero(solid[y])[0]
    if len(r): pts += [(r.min(), y), (r.max(), y)]
for x in range(0, w, 8):
    c = np.nonzero(solid[:, x])[0]
    if len(c): pts += [(x, c.min()), (x, c.max())]
P = np.array(pts, float)

# Best-fit circle, then drop stray points (glow that is nearly opaque) and fit again
for _ in range(3):
    M = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]
    cx, cy, c = np.linalg.lstsq(M, (P ** 2).sum(1), rcond=None)[0]
    R = np.sqrt(c + cx * cx + cy * cy)
    err = np.abs(np.hypot(P[:, 0] - cx, P[:, 1] - cy) - R)
    P = P[err < max(3, np.percentile(err, 80))]
print(f'planet center ({cx:.0f}, {cy:.0f}), radius {R:.0f} px, edge fit within {np.median(err):.1f} px')

ys, xs = np.nonzero(A > 3)
reach = np.hypot(xs - cx, ys - cy).max() / R
print(f'glow reaches {reach:.2f}x the radius' + ('  (past the 1.2x frame: fading it out before the edge)' if reach > 1.2 else ''))

half = R * 1.2
out = im.crop(tuple(round(v) for v in (cx - half, cy - half, cx + half, cy + half))).resize((960, 960), Image.LANCZOS)
if reach > 1.2:
    # The glow is wider than the frame: fade it smoothly to nothing between 1.1x and 1.2x the
    # radius, so the frame's edge never shows as a straight cut through the glow.
    yy, xx = np.mgrid[:960, :960]
    d = np.hypot(xx - 479.5, yy - 479.5) / 400          # 1 = the planet's edge
    t = np.clip((1.2 - d) / 0.1, 0, 1); fade = t * t * (3 - 2 * t)
    a = np.asarray(out)[:, :, 3] * fade
    out.putalpha(Image.fromarray(a.round().astype(np.uint8)))
out.save(dst, quality=90, method=6)
print('saved', dst)
