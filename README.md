# ExoPlanets

A catalog of every confirmed exoplanet with a known distance, one entry per planet, built from NASA's data. It's the starting point for placing exoplanets on a map of the Milky Way.

**Pass 1** covers five categories: position, planet size, distance from its star, star type, and star size.
**Pass 2** adds four more for finding Earth-like planets: planet mass, starlight received, star age, and surface gravity.

## Current numbers

| | |
|---|---|
| Planets in NASA's file | 6,473 |
| Planets in this catalog | 6,416 |
| Skipped (no distance from Earth) | 57 (see `catalog/skipped_no_distance.csv`) |
| NASA download date | Nov 22, 2026, 18:40:45 |

## Files

- `Nasa_Database_2026.11.22_18.40.45.csv.zip`: the original NASA download, untouched. Everything else is built from this file.
- `scripts/build_catalog.py`: the script that builds the catalog.
- `catalog/planets.csv`: the catalog, one row per planet, sorted from nearest to farthest. Opens in any spreadsheet app.
- `catalog/planets.json`: the same data for code and web use, plus a `meta` section with the counts and download date.
- `catalog/skipped_no_distance.csv`: planets left out because NASA lists no distance for them.

## Where the data comes from

NASA Exoplanet Archive, **Planetary Systems Composite Parameters** table
(https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=PSCompPars), downloaded with all columns and all rows, as CSV, with "Values only" unchecked.

This table has one row per planet. For each planet, NASA picks the best available value for each field, and sometimes those values come from different scientific papers.

## Empty values

An empty cell means the value hasn't been measured. Wherever people will see the data, show it as **"Not measured"**. Every category also has a `_source` column that says this in words.

## Fields

### IDs and basics
| Field | Meaning |
|---|---|
| `planet_name` | NASA's official planet name. This is the ID for each planet. |
| `star_system` | Name of the star the planet orbits. Planets with the same value share a star system. |
| `planets_in_system` | How many known planets that star system has. |
| `found_by` | How the planet was discovered (Transit, Radial Velocity, Microlensing, Imaging, and others). This explains a lot of the gaps: transit planets usually have a measured size, while radial velocity (wobble) planets usually don't. |

### 1. Position
| Field | Meaning |
|---|---|
| `sky_ra_deg`, `sky_dec_deg` | Position in Earth's sky (right ascension and declination), in degrees. |
| `galactic_lon_deg`, `galactic_lat_deg` | The same position, measured against the Milky Way instead of Earth. Longitude 0 points to the galaxy's center. |
| `distance_ly` | Distance from Earth, in light-years. NASA gives this in parsecs; 1 parsec = 3.26156 light-years. |
| `distance_ly_plus`, `distance_ly_minus` | How far above and below that value the true distance could be. |
| `x_ly`, `y_ly`, `z_ly` | 3D position in light-years, with the Sun at 0,0,0. **x** points toward the galaxy's center, **y** points in the direction the Sun is moving around the galaxy, and **z** points up out of the galaxy's flat disk. These are the numbers used to place planets on a galaxy map. |

### 2. Planet size
| Field | Meaning |
|---|---|
| `planet_size_earths` | Planet radius. Earth = 1. |
| `planet_size_plus`, `planet_size_minus` | Give-or-take range. |
| `planet_size_source` | `measured`, `estimated from mass` (NASA calculated the size from the planet's mass because it wasn't measured directly), `lower limit` (the planet is at least this big), or `not measured`. |

### 3. Distance from its star
| Field | Meaning |
|---|---|
| `star_distance_au` | Average distance between the planet and its star, in AU. 1 AU is the distance from Earth to the Sun. |
| `star_distance_plus`, `star_distance_minus` | Give-or-take range. |
| `star_distance_source` | `measured`, `lower limit`, or `not measured`. |

### 4. Star type
| Field | Meaning |
|---|---|
| `star_type` | The star's type, such as `G2 V`. The first letter is the main type, from hottest to coolest: O, B, A, F, G, K, M. The Sun is a G star. |
| `star_type_source` | `measured`, `estimated from temperature`, or `not measured`. |
| `star_temp_k` | The star's surface temperature in Kelvin. When NASA lists no star type, the type is estimated from this temperature using these standard ranges: O 30,000+, B 10,000–30,000, A 7,500–10,000, F 6,000–7,500, G 5,200–6,000, K 3,700–5,200, M below 3,700. Estimated types are only the letter, with no number or size class. |

### 5. Star size
| Field | Meaning |
|---|---|
| `star_size_suns` | Star radius. Sun = 1. |
| `star_size_plus`, `star_size_minus` | Give-or-take range. |
| `star_size_source` | `measured` or `not measured`. |

### 6. Planet mass (pass 2)
| Field | Meaning |
|---|---|
| `planet_mass_earths` | Planet mass. Earth = 1. |
| `planet_mass_plus`, `planet_mass_minus` | Give-or-take range. |
| `planet_mass_source` | `measured`; `minimum mass` (the wobble method only gives a lower bound, so the true mass can be higher); `estimated from size` (NASA calculated it from the planet's size, so it adds no new information); `upper limit`; `lower limit`; or `not measured`. |

### 7. Starlight received (pass 2)
| Field | Meaning |
|---|---|
| `starlight_earths` | How much energy the planet gets from its star. Earth = 1. This is the best single test for the "habitable zone." |
| `starlight_plus`, `starlight_minus` | Give-or-take range. |
| `starlight_source` | `measured`, `calculated from star brightness and orbit`, or `not measured`. |

### 8. Star age (pass 2)
| Field | Meaning |
|---|---|
| `star_age_gyr` | Star age in billions of years. The Sun is 4.6. Star ages are rough. |
| `star_age_plus`, `star_age_minus` | Give-or-take range. |
| `star_age_source` | `measured`, `upper limit`, `lower limit`, or `not measured`. |

### 9. Surface gravity (pass 2, calculated here)
| Field | Meaning |
|---|---|
| `surface_gravity_earths` | How heavy you would feel standing on the planet. Earth = 1. Calculated by this project as mass ÷ size², both in Earth units. |
| `surface_gravity_source` | `calculated from measured mass and size`; `calculated from minimum mass (true value may be higher)`; `uses estimated values` (the mass or the size was estimated, so this value isn't independent); or `not measured`. |

## How complete each category is

| Category | Measured | Estimated | Limit only | Not measured |
|---|---|---|---|---|
| Position | 6,416 | – | – | 57 skipped |
| Planet size | 4,832 | 1,530 (from mass) | 5 | 49 |
| Distance from star | 5,915 | – | 4 | 497 |
| Star type | 2,398 | 3,758 (from temperature) | – | 260 |
| Star size | 6,089 | – | – | 327 |
| Planet mass | 2,241 + 885 minimum mass | 3,022 (from size) | 237 | 31 |
| Starlight received | 4,512 | 1,315 (calculated) | – | 589 |
| Star age | 4,774 | – | 126 | 1,516 |
| Surface gravity | 1,577 + 16 minimum mass | 4,750 (uses estimates) | – | 73 |

## Things to know

- **Star values can differ a little between planets of the same star.** NASA picks star values separately for each planet, so in 191 star systems the star size isn't identical on every planet's row. The catalog keeps NASA's values as they are.
- **Some skipped planets orbit well-known stars.** For example, GJ 504 b is skipped because NASA's table leaves its distance blank, even though its star is well studied.
- **Planets found by microlensing** are often far away, toward the galaxy's center, and usually have only rough values.

## Updating the catalog

1. Download a new copy of the NASA table (same settings as above) and zip it.
2. Replace the old zip in the repo root. There must be only one `.csv.zip` there.
3. From the repo root, run `python3 scripts/build_catalog.py` (needs Python with pandas).
4. Update the numbers at the top of this file.

## Interactive map (`web/`)

`web/index.html` shows the planets on top of a Milky Way image. The image and the planets are separate layers: the images are only backgrounds, and the planets are drawn by code from `web/data/planets_web.json`, so they can be filtered in real time.

- **3D map:** built with Three.js (included in `web/vendor/three/`, version 0.170.0, MIT license), so the page needs no outside website. The galaxy lies flat, and each planet sits at its real 3D position, including its height above or below the galaxy's disk (`z_ly`). When you tilt the camera, thin lines (60% opacity) drop from each planet to the galaxy plane to show its height, each ending in a small white ring (40% opacity) (10 px across at the map's center) that lies flat on the plane where the line meets it. There is one line and ring per star, not per planet, so stars with many planets don't look brighter.
- **Camera rules:** the camera always orbits the point at the center of the open map area (the part not covered by the panel). It tilts from top-down (0°) to 85°, which stops 5° short of a side view, and it can turn all the way around the vertical axis. Zooming toward the cursor never turns or tilts the view: the vendored OrbitControls.js has a small, commented change so steep views no longer swing sideways while zooming. The compass button shows which way the galaxy's center is, and clicking it turns the map back so the center is up. It zooms toward the cursor, from the whole galaxy down to 1 light-year = 20 px.
- **Two background images:** the whole-galaxy image (`web/images/milky_way_full_1920.jpg`) is the base layer. The detailed image of the region around the Sun (`web/images/solar_region_20kly_4096.webp`, 20,000 light-years across, Sun at its exact center, with soft transparent edges) sits exactly on top of its spot and fades in as you zoom in, once the galaxy image starts to look blurry (measured in real device pixels, so phones behave like desktops). Both are based on the ESA Gaia map by Stefan Payne-Wardenaar. The map starts with the whole galaxy in view; "Reset view" returns there.
- **Type, spacing and colors:** taken from a Figma Make version of the Similar Planets tab built on the Untitled UI design system (December 2026). Inter (in `web/fonts`, SIL Open Font License) in a 12 / 14 / 16 / 20 px ramp; text #F5F5F5 with secondary text #A3A3A3; sheet background #0A0A0A; chart background #141414; drag handle #737373; spacing on a 4 px grid (16 px sides, 32 px between the tabs and the content). The tabs keep their segmented look but are 44 px tall. The Planet Filter tab follows a second Figma Make file in Untitled UI's dark theme: slider names 16 px semibold (#FAFAFA, dimmed to #B2B2B2 while a slider is at full range), values and hints 14 px #A3A3A3; 44 px tall sliders with a 6 px #262626 track, a purple #7F56D9 fill and 24 px white handles with a #B692F6 ring; Earth / Sun ticks 20 px and Mars / Jupiter ticks 12 px rising from the track, with 12 px labels; 24 px between sliders and around the group dividers; outlined 44 px buttons (#404040 outline, #D4D4D4 text, darker when hovered or pressed, a #B692F6 ring when focused).
- **Bottom sheet:** all controls live in a Material-style bottom sheet that floats over the map. Its title row, "Exoplanets of the Milky Way" with the number of planets shown on the right, always stays visible, and three tabs sit below it: **Planet Filter** (the default, holding the sliders), **Search** (empty for now), and **Similar Planets**. Everything below the title row scrolls inside the sheet. The sheet rests at three heights: lowest (title row plus the tabs), 50% of the screen, or 85%. Drag the handle or title up or down (it snaps to the nearest height, and a quick flick moves one step), or tap the handle to cycle through them. Whatever is in the middle of the open map area stays in the middle as the sheet moves: when the sheet rises to 50% or 85%, the map slides up with it so the same point stays centered in the space left above the sheet, and slides back down when the sheet lowers. It follows the sheet while you drag, and the zoom doesn't change. The ◐ Display panel opens at the top left. When a filter changes, the "planets shown" number rolls to its new value (about 0.4 s), and dots fade and shrink out over about 0.2 s instead of popping, while dots that start matching appear instantly; height lines and rings still switch instantly. Both are instant with the system "reduce motion" setting.
- **Range sliders (two handles), with thin lines separating the location, planet, and star sliders:** distance from Earth, planet size, planet mass, surface gravity, starlight received, star temperature (× our Sun, 5,772 K), and star age. Most use a log scale because the values span huge ranges. A white tick on each slider marks Earth's or the Sun's value. Gray ticks mark Mars and Jupiter on the planet size, mass, gravity, and starlight sliders. Slider ends are open: at the far left or right, values beyond the slider still count.
- **Missing data:** distance, planet size, and star temperature are required, so 351 planets missing size or star temperature are never shown (6,065 are). For the other sliders, planets with no value are hidden only while that slider is in use, and the panel says how many.
- **Measure depth from (◐ Display panel):** two ways to decide what counts as near and far for the fading and depth of field. *Nearest to farthest* (the default) fades from the nearest planet on screen to the farthest. *Camera zoom* keeps the map's center in focus and fades and blurs planets the farther they sit in front of or behind it, over a range set as a percentage of the camera's distance (*Zoom range*, ±50% to start). Zoomed all the way out everything is in focus; zooming in narrows the in-focus slice around the center. In this mode the near and far dot sizes become "in focus" and "out of focus" sizes.
- **Depth of field (◐ Display panel, off by default):** planets near the map's center stay sharp, and planets in front of or behind it blur into soft, fainter discs, like out-of-focus lights in a photo. *Sharp zone* sets how far in front of and behind the center planets stay sharp, as a percentage of the camera's distance, so it follows the camera as you zoom. *Blur amount* sets how blurry the nearest and farthest planets on screen get. Blur builds smoothly between the two, and a lone planet on screen always stays sharp. It works on phones too, since each dot does its own blur.
- **Color planets by (◐ Display panel):** a two-button switch, *Planet size* (the default: colored by radius, spaced like the Planet size slider from 0.3 to 80× Earth) or *Distance* (colored by distance from the Sun, evenly to Kepler-1283 b). Both use the same three gradient colors, but each has its own marker positions on the gradient bar: distance starts at 0, 1,735 and 6,310 ly; size starts at Earth (1×), Neptune (3.9×) and Jupiter (11.2×). The matching slider (Distance or Planet size) shows the gradient as its fill; the other goes back to purple. Trial: in Planet size mode, a checkbox (off by default) also scales the dots from half size at 0.3× Earth to double size at 80× Earth; it's one marked block in the dot shader plus one checkbox, so it's easy to remove.
- **Distance slider steps:** the Distance slider snaps to round values: every 1,000 ly from 30,000 down to 1,000, every 100 ly down to 100, every 10 ly down to 10, and every 1 ly down to 5 (the left end is 4 ly, where the nearest planets are). Arrow keys move one step at a time. The Distance slider's fill uses the planet colors: each point along it is the color of a planet at that distance, so it changes when the gradient colors or markers change. Gray marks at 10 ly, 100 ly, 1k ly and 10k ly sit evenly spaced along it.
- **Dragging the sliders:** the whole slider row is the touch area, not just the small handles. A sideways drag moves the nearer handle, a tap moves the nearer handle to that spot, and an up-and-down swipe still scrolls the sheet. Handles are larger on touch screens. Estimated masses and gravities are always included; the detail card says which values are estimates.
- **Similar Planets tab:** a swipeable carousel of the eight solar system planets, Mercury to Neptune (it opens on Earth), with the neighboring planets peeking in at each side. Swipe the circles or the text, tap a neighbor, or use the arrow keys. The planet in the middle sets the Planet Filter size and mass sliders to within 10% of its values (every other slider opens fully). Below its name, a short, wide chart plots every exoplanet that has a size and a mass, by size (across) and mass (up), on the same full-range axes for every planet. Blue ±10% bands (kept at least 3 px wide) and a white ring show where the planet sits among them; the matches, where the bands cross, are blue, and hollow dots are planets whose mass NASA estimated from their size. The count under the chart matches the number shown on the map. Moving a slider by hand clears the pick. The circles and the text below the count are placeholders for now. After a pick, the map glides (easing in and out over 1.2 seconds) to frame all the matching planets, keeping the current tilt and heading; with no matches it stays put.
- **Zoom to shown planets:** frames the Sun and every planet currently shown.
- **Controls (like Google or Apple Maps):** drag to pan; scroll or pinch to zoom; right-drag or Ctrl-drag to tilt (up and down) and turn (left and right); on touch, two fingers tilt and turn. On-screen buttons: compass (galaxy center up), + and − zoom, and 3D/2D switches between tilted (45°) and top-down. Tap or click a planet for its details, including other planets around the same star.
- **Planet style:** the ◐ Display panel switches planets between flat dots and shaded spheres. Spheres use Lambert shading (like the default sphere in Maya or Blender), lit by a soft light from the upper left of the camera, with the same colors as the dots. Depth cueing applies to both.
- **Depth cueing:** inspired by Softimage's viewport. Measured from the nearest to the farthest planet currently on screen, fading linearly between them, so it works the same at any zoom. Only planets you can see count: those in the open map area above the sheet (planets behind the sheet or past the screen edges are ignored, with a thin band at the edges so they ease in), so with far dot visibility at 0% the farthest visible planet disappears. Far dot size can go down to 0%. The range glides to new values over about 0.3 s, so colors don't pop as you pan, zoom, and orbit: near dots are solid and larger, far dots are partly see-through (so they blend into whatever is behind them) and smaller, with a little optional darkening. Dots are drawn far to near, so near dots sit on top. The ◐ button in the map controls opens a tuning panel: on/off, far dot visibility, near and far dot size, darkening and fade color, where the effect starts and reaches full strength, curve, how much height lines and rings fade and dim with their planet (default 100%: exactly like the dots, including depth-of-field dimming; 0% = no fade), and a preview mode that colors planets yellow (near) to blue (far). "Copy settings" copies the current values. Defaults live in `DEPTH_DEFAULTS` at the top of the script in `web/index.html`.
- **On-screen guides:** a scale bar shows distance (measured at the map's center when tilted), and the background darkens once you zoom past the image's real detail. Planets are colored by their distance from the Sun, blending from blue (#4D8DFF) at the Sun to pink (#E05CC8) at 1,735 light-years to gold (#FFC23D) at 6,310 light-years and beyond. A gradient bar in the ◐ Display panel has three markers (near, middle, far) you can drag to set where each color sits; each shows its distance in light-years. Planets closer than the near marker get the solid near color, and planets past the far marker the solid far color. The markers start at 0, 1,735 and 6,310 light-years, and can't pass each other. The blend is even (linear) from the Sun to Kepler-1283 b (about 9,500 light-years); planets farther than Kepler-1283 b get the far color. Colors show on screen exactly as picked, and blend the way they do in Figma or Photoshop. It is fixed for each planet, so a planet's color never changes as filters show or hide others. Height lines are gold (#FFD35C) and rings pale yellow (#FFF3A8). All five colors can be changed under Colors in the ◐ Display panel, with a color picker, a hex value, or red, green and blue values (0–255). Reset returns them to these defaults.

To run it locally, serve the `web` folder (for example `python3 -m http.server` from inside `web/`) and open `index.html`. Opening the file directly won't load the data.

After rebuilding the catalog, run `python3 scripts/build_web_data.py` to refresh the map's data.

To swap a background image, replace the file and check the settings at the top of the script in `web/index.html` (`PX_PER_LY`, `GALAXY`, `REGION`). The detailed image must stay centered on the Sun and cover exactly 20,000 light-years, or `REGION.size` must be changed to match.

## Next passes

Ideas: more sliders (orbit shape, year length, density, number of planets in the system), an Earth Similarity Score, atmosphere readings, and a better way to handle planets with missing data.

## Credit

Data: NASA Exoplanet Archive, operated by Caltech under contract with NASA. Please credit the archive when using this data.
