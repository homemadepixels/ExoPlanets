# Exoplanet thumbnails

Thumbnail art for each exoplanet in the Similar planets lists. Each one shows in the 80 px circle at the left of a planet's row.

## Naming

Name each file after the planet, all lowercase, with spaces and other symbols turned into dashes:

| Planet | File name |
|---|---|
| Proxima Cen b | `proxima-cen-b.png` |
| TRAPPIST-1 f | `trappist-1-f.png` |
| Teegarden's Star c | `teegardens-star-c.png` |
| K2-72 d | `k2-72-d.png` |

## Size and format

- **Source art (your files):** 256 × 256 px PNG with a transparent background. The planet is a 224 px circle in the middle, with up to 16 px of glow around it.
- **App files (made from the source):** `<name>_128.webp`, shrunk to 128 × 128 px (planet 112 px, glow 8 px). The app shows them at half that size on screen, so the planet fills the 56 px circle and stays sharp on iPhone.
- To bring new art into the app, run `python3 scripts/exo_thumbs.py`. It rebuilds the `_128.webp` for every PNG (so new and updated art are both picked up), updates the `EXO_THUMBS` list in `web/index.html`, and warns if a file name doesn't match a planet.
