"""Make app-ready exoplanet thumbnails from Marcus's source art in web/images/exoplanets/.

Each source is a 256 x 256 PNG on a transparent background (224 px planet + up to 16 px glow).
This shrinks every PNG to a 128 x 128 <name>_128.webp (glow kept), rebuilding all so updated art is picked up, and rewrites the
EXO_THUMBS list in web/index.html to every thumbnail in the folder.
Files starting with _ (like _default.png, the badge's stand-in planet) are shrunk too but aren't planets.
"""
import glob, json, os, re, sys
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'web/images/exoplanets')

def shrink(src, dst):
    a = np.asarray(Image.open(src).convert('RGBA')).astype(np.float32) / 255
    pm = np.dstack([a[..., :3] * a[..., 3:4], a[..., 3:4]])          # premultiply: no dark fringe in the glow
    p = np.asarray(Image.fromarray((pm * 255 + .5).astype(np.uint8), 'RGBA').resize((128, 128), Image.LANCZOS)).astype(np.float32) / 255
    al = p[..., 3:4]; rgb = np.where(al > 1e-4, p[..., :3] / np.maximum(al, 1e-4), 0)
    Image.fromarray((np.clip(np.dstack([rgb, al]), 0, 1) * 255 + .5).astype(np.uint8), 'RGBA').save(dst, 'WEBP', quality=90, method=6)

def slug(n): return re.sub(r'^-|-$', '', re.sub(r'[^a-z0-9]+', '-', re.sub(r"['’]", '', n.lower())))

d = json.load(open(os.path.join(ROOT, 'web/data/planets_web.json')))
names = {slug(dict(zip(d['fields'], r))['planet_name']) for r in d['planets']}
made, unknown = [], []
for src in sorted(glob.glob(os.path.join(DIR, '*.png'))):
    n = os.path.basename(src)[:-4]
    if n not in names and not n.startswith('_'): unknown.append(n); continue   # _default etc. are app pictures, not planets
    im = Image.open(src)
    if im.size != (256, 256) or 'A' not in im.mode: print('check size/transparency:', n, im.size, im.mode)
    dst = os.path.join(DIR, n + '_128.webp')
    shrink(src, dst); made.append(n)   # always rebuilt, so updated art is picked up too
have = sorted(n for n in (os.path.basename(f)[:-len('_128.webp')] for f in glob.glob(os.path.join(DIR, '*_128.webp'))) if not n.startswith('_'))
p = os.path.join(ROOT, 'web/index.html'); s = open(p).read()
s2 = re.sub(r"const EXO_THUMBS = new Set\(\[.*?\]\);", "const EXO_THUMBS = new Set(" + json.dumps(have).replace('"', "'").replace("','", "', '") + ");", s, count=1, flags=re.S)
open(p, 'w').write(s2)
print('made', len(made), made); print('total thumbnails', len(have))
if unknown: print('NO MATCHING PLANET (check the file name):', unknown); sys.exit(1)
