# Exo UX Write-Up

A UX description of the Exoplanets of the Milky Way app as it is built today (`web/index.html`), for a Figma Make session that will restyle it with an existing design system.

**How to use this document.** Every screen element, label, state and interaction listed here exists in the current app. Keep the structure, the content, the copy and the behavior. Change the look: type, color, spacing, corner radius, icons and component styling should come from the design system. Where the current app uses a placeholder, this document says so.

---

## 1. What the app is

An interactive 3D map of every known planet outside our solar system (exoplanets) that NASA has a distance for. The planets sit at their real positions around the Sun, on top of a picture of the Milky Way. People explore the map by panning, zooming, tilting and rotating it, and narrow down which planets are shown with filters in a bottom sheet.

- **Data:** NASA Exoplanet Archive, 6,065 planets on the map. All numbers compare to Earth or the Sun (for example "2.1× Earth"), so non-scientists can read them.
- **Main device:** iPhone in portrait. It also works on desktop browsers with a mouse.
- **Look today:** dark theme. Near-black space background, a translucent dark sheet, white and light-gray text, and a pale violet accent (`#C9B8FF`) on slider fills and selected states.

---

## 2. Screen layout

The app is one screen with layers stacked on top of each other:

| Layer | Position | What it is |
|---|---|---|
| Map | Full screen, behind everything | The 3D galaxy map |
| Map overlay | Drawn on the map | Sun marker, selection rings, scale bar |
| Map controls | Top right, 16 px from the top and right edges | A column of 5 round buttons |
| Bottom sheet | Bottom of the screen, full width on phone (up to 720 px wide and centered on desktop) | Title, tabs and all the filtering UI |
| Planet card | Top of the screen (top right on desktop) | Details for one tapped planet |
| Display panel | Top of the screen (top left on desktop) | Visual tuning settings |
| Tooltip | Next to the mouse pointer (desktop only) | Name of the planet under the pointer |
| Loading message | Center | "Loading map…" while data loads |

---

## 3. The map

### What's on it
- **Galaxy image:** a flat picture of the Milky Way lying in the map's "floor." A sharper close-up image of the area around the Sun fades in when you zoom in.
- **Planets:** one dot per planet. Dots are colored by distance from the Sun along a three-color gradient: blue `#4D8DFF` at the Sun, pink `#E05CC8` at 1,735 light-years, gold `#FFC23D` at 6,310 light-years and beyond. Dots have a thin dark outline. Dots can also be drawn as small shaded spheres (a setting in the Display panel).
- **Height lines and rings:** when the map is tilted, each star gets a thin vertical line (gold `#FFD35C`) dropping from its planets to the galaxy floor, and a small flat ring (pale yellow `#FFF3A8`) where the line meets the floor. These show how far above or below the galaxy's plane each star sits. They fade in as you tilt, and are hidden when the map is viewed straight down.
- **Depth fading:** planets farther from the camera are smaller, darker and more see-through, so the 3D depth reads clearly. An optional blur ("depth of field") softens planets away from the center of the view.
- **Sun marker:** a small white ring with a dot in the middle and the label "Sun," drawn on top of the map.
- **Scale bar:** bottom right, 16 px from the right edge and just above the sheet. A white bracket with a label like "100 light-years," always a round number (1, 2 or 5 × a power of ten) and 60–150 px long. When the map is tilted the label adds "(at center)." It moves up and down with the sheet.

### Gestures
| Action | Touch | Mouse |
|---|---|---|
| Move around | Drag with one finger | Left-drag |
| Zoom | Pinch (zooms toward the fingers) | Scroll wheel (zooms toward the pointer) |
| Rotate and tilt | Two-finger twist and drag | Right-drag |
| Select a planet | Tap a dot | Click a dot |
| See a planet's name | — | Hover over a dot |

- Tilt goes from straight down (2D) to 85° (almost side-on).
- When you let go of a rotation, it eases to a stop over about a second.
- The view centers on whatever is in the middle of the open map area above the sheet. When the sheet moves, the map slides with it so the same point stays centered (see section 5).

### Starting view
The app opens looking straight down at the whole galaxy, with the sheet at its lowest height.

---

## 4. Map controls (right edge)

A vertical stack of five 40 px buttons (rounded squares), top right, 16 px from the top and right edges of the screen, 6 px apart. The planet card and, on phones, the Display panel stop 68 px short of the right edge so they never cover these buttons.

| Button | Label today | What it does |
|---|---|---|
| Compass | Arrow icon (red tip, gray tail) | The arrow always points toward the galaxy's center. Tap to turn the map so the galaxy's center is "up." |
| Zoom in | `+` | Zooms in 2× toward the center |
| Zoom out | `−` | Zooms out 2× |
| Tilt | `3D` / `2D` | Shows "3D" when looking straight down: tap to tilt to 45°. Shows "2D" when tilted: tap to look straight down. |
| Display | `◐` | Opens and closes the Display panel (section 8) |

All camera moves from buttons animate smoothly (0.4–0.9 seconds).

---

## 5. The bottom sheet

The main UI. A panel anchored to the bottom of the screen with rounded top corners, a soft shadow and a translucent dark background.

### Structure (top to bottom)
1. **Drag handle:** a short horizontal pill centered at the top.
2. **Title row** (always visible):
   - Left: **"Exoplanets of the Milky Way"** (page title)
   - Right: the live count, for example **"6,065 planets shown"** (the number is bold). It reads "1 planet shown" for one. When a filter changes, the number rolls to its new value (about 0.4 s, slowing as it lands).
3. **Tabs** (a segmented control): **Planet Filter** | **Search** | **Similar Planets**. Planet Filter is selected at start.
4. **Tab content:** scrolls inside the sheet. Everything from the tabs down scrolls; the handle and title row stay put.

### Heights
The sheet rests at three heights:

| Height | Covers | What shows |
|---|---|---|
| Lowest (start) | About 16% of the screen (132 px on a 390 × 844 phone) | Handle, title row and tabs |
| Middle | 50% of the screen | Plus the top of the tab content |
| Highest | 85% of the screen | Most of the tab content |

- **Drag** the handle or title row up or down. It follows the finger, then snaps to the nearest height on release. A quick flick moves one step.
- **Tap** the handle to step through the heights: lowest → middle → highest → lowest.
- **Keyboard:** Enter or Space on the handle steps through the heights.
- Moving to the lowest height scrolls the content back to the top.
- **The map follows the sheet:** whatever is centered in the open map area stays centered as the sheet rises or falls, without changing the zoom.

---

## 6. Tab 1: Planet Filter

Seven range sliders, then a summary, then three buttons.

### Range sliders
Each slider has two handles (a minimum and a maximum). Planets outside the range are hidden from the map immediately.

**Look (from the Figma Make Planet Filter file, Untitled UI dark theme):** name 16 px semibold #FAFAFA (dimmed to #B2B2B2 at full range), range and hint 14 px #A3A3A3, 44 px slider row, 6 px #262626 track with a #7F56D9 fill, 24 px white handles with a 2 px #B692F6 ring and a focus ring in the same color, 24 px between sliders.

**Anatomy of one slider:**
- **Top row:** the slider's name on the left (for example "Planet size"), and the current range on the right in smaller, muted text (for example "0.5 – 2× Earth").
- **Track:** a thin bar. The part between the handles is filled with the accent color.
- **Two round handles** (24 px).
- **Reference ticks:** small vertical marks with tiny labels above the track:
  - **Earth** (or **Sun** on the star sliders): white tick and label
  - **Mars** and **Jupiter** (on four sliders): a shorter gray tick (60% of Earth's height) and gray label
  - On the Starlight slider, where Mars and Earth sit very close, the Mars label is shifted left and the Earth label right so they don't overlap.

**Behavior:**
- When both handles are at the ends, the slider is "off" (all planets pass) and its name and range dim slightly.
- A handle at the right end includes everything above it, so the range text gets a "+" (for example "4 – 30,000+ ly").
- **Touch:** the whole slider row responds, not just the handles. Dragging sideways moves the nearer handle; tapping a spot moves the nearer handle there; swiping up or down scrolls the sheet instead.
- **Keyboard:** arrow keys move a handle.
- Handles can't cross; one stops at the other.
- Order: Planet size, Distance from Earth, Planet mass, Surface gravity, Starlight received, then one thin divider line (no group title), then Star temperature and Star age.

**The sliders:**

| Group | Name | Range | Scale | Reference ticks | Range text example |
|---|---|---|---|---|---|
| Location | Distance from Earth | 4 – 30,000 ly | Snaps to round steps: every 1 ly to 10, every 10 to 100, every 100 to 1,000, every 1,000 above that. Fill uses the planet color gradient instead of purple | Gray marks at 10 ly, 100 ly, 1k ly, 10k ly | 4 – 30,000+ ly |
| Planet | Planet size | 0.3 – 80× Earth | Log | Earth 1, Mars 0.53, Jupiter 11.2 | 0.3 – 80+× Earth |
| Planet | Planet mass | 0.03 – 13,000× Earth | Log | Earth 1, Mars 0.107, Jupiter 318 | |
| Planet | Surface gravity | 0.03 – 100× Earth | Log | Earth 1, Mars 0.38, Jupiter 2.53 | |
| Planet | Starlight received | 0.001 – 100,000× Earth | Log | Earth 1, Mars 0.43, Jupiter 0.037 | |
| Star | Star temperature | 0.09 – 10× Sun | Log | Sun 1 | |
| Star | Star age | 0 – 14 billion yrs | Linear | Sun 4.6 | 0 – 14+ billion yrs |

"Log" means equal distances along the slider are equal multiples (×10), so small values get as much room as big ones.

### Summary (below the sliders)
Small, muted text:
- When a filter hides planets that have no value for it: "1,234 more hidden because they have no data for planet mass, star age"
- Always: "351 always hidden: missing planet size or star temperature"

### Buttons
Three buttons in a row (wrapping on narrow screens):
- **Zoom to shown planets:** flies the map to fit all planets currently shown.
- **Reset sliders:** returns every slider to its full range.
- **Reset view:** flies back to the starting view (whole galaxy, straight down, galaxy center up).

---

## 7. Tab 2: Search

**Empty for now.** It's reserved for a planet search UI that hasn't been designed yet. Selecting the tab shows a blank content area.

---

## 8. Tab 3: Similar Planets

Compares one solar system planet with every exoplanet, and filters the map to the exoplanets that match it.

### Structure (top to bottom)
1. **Planet carousel:** a horizontal, swipeable row of the eight solar system planets in order from the Sun: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune.
   - The current planet is a large circle centered on screen, 34.5% of the sheet's width.
   - The previous and next planets peek in at the left and right edges (14% of each visible).
   - **Placeholder:** every planet is a plain gray circle today. The current one is lighter gray (white at 50%) and the neighbors darker (white at 14%). These should become real planet artwork or illustrations.
   - Snaps to one planet at a time. Starts on **Earth**.
2. **Planet name:** large, centered title (for example "Mars").
3. **Chart header row:** "Every exoplanet by size and mass" on the left, "smaller → bigger" on the right (smaller, muted).
4. **Chart:** a short, wide scatter plot with rounded corners, about 4 times wider than it is tall.
   - Every exoplanet with a size and a mass is a small dot. Size runs left (small) to right (big), and mass runs bottom (light) to top (heavy). Both axes use the same full range for every planet.
   - Tiny label in the top-left corner: "↑ heavier"
   - Two translucent blue bands mark ±10% of the current planet's size (vertical band, with a thin outline) and ±10% of its mass (horizontal band).
   - **Matches**, the dots where the two bands cross, are solid blue (`#4D8DFF`) and drawn on top.
   - Other dots are translucent white. **Hollow** dots are planets whose mass NASA estimated from their size rather than measured. They form a visible diagonal streak.
   - A small white ring marks the current solar system planet's own position.
5. **Position label:** the planet's name in blue, centered under its size band (for example "Mars" under the band). It stays inside the chart's edges at the extremes.
6. **Match count:** for example "1 planet within 10% of Mars's size and mass"
7. **Body text: placeholder.** A paragraph of lorem ipsum, to be replaced with real copy later.

### Behavior
- **Moving between planets:** swipe the carousel, swipe sideways on the title, chart or text, tap a peeking neighbor, or use the left and right arrow keys.
- **The centered planet always filters the map.** Opening the tab or landing on a planet sets the Planet Filter tab's Planet size and Planet mass sliders to ±10% of that planet. Every other slider opens fully. The sheet's "planets shown" count updates to match the chart's count.
- After a pick, the map glides (ease in, ease out, 1.2 seconds) to frame all the matching planets, keeping the current tilt and heading. With no matches (Mercury) it stays put.
- **Filter motion (all tabs):** when a filter changes, dots that stop matching fade out and shrink over about 0.2 s instead of vanishing, and dots that start matching fade in twice as fast (about 0.1 s). Height lines and rings still switch instantly. With the system "reduce motion" setting on, the count and dots change instantly.
- Moving any slider by hand on the Planet Filter tab clears this link. Returning to Similar Planets applies the centered planet again.

### Match counts per planet (current data)
| Mercury | Venus | Earth | Mars | Jupiter | Saturn | Uranus | Neptune |
|---|---|---|---|---|---|---|---|
| 0 | 31 | 58 | 1 | 21 | 8 | 118 | 52 |

Zero is a normal result (Mercury), so the design needs a good "0 planets" state for both the chart and the map.

---

## 9. Planet card

Appears when a planet dot is tapped or clicked. Top right on desktop (290 px wide), and full width across the top on phones.

- **Close button** (×) in the top-right corner. Tapping empty map also closes it.
- **The selected planet** gets a white ring around its dot on the map.

**Content:**
- **Title:** planet name (for example "Kepler-452 b")
- **Subtitle** (muted): "Star system: Kepler-452 · Found by Transit"
- **A two-column list of label → value:**

Example values below are for Kepler-452 b:

| Label | Value example |
|---|---|
| Distance from Earth | 1,799 ly |
| Planet size | 1.63× Earth |
| Planet mass | 3.29× Earth, with "estimated from size" below it |
| Surface gravity | 1.24× Earth |
| Starlight received | 1.1× Earth |
| Distance from its star | 1.05 AU |
| Star type | G2 |
| Star temperature | 5,757 K, with "1× Sun" below it |
| Star size | 1.11× Sun |
| Star age | 6 billion yrs |

- **Missing values** read "Not measured" in muted text.
- **Estimated values** get a small muted note under the value saying how they were estimated (for example "estimated from size").
- **Other planets around the same star** (if any) are listed at the bottom under "Also around this star (same spot on the map):". Planets hidden by the current filters show "(filtered out)."

---

## 10. Tooltip (desktop only)

Hovering over a planet shows a small dark label with its name next to the pointer, and a faint ring around the dot.

---

## 11. Display panel (◐)

**A tuning tool for the app's makers, not a main user feature.** It controls how the map looks. It opens over the top left of the map on desktop (280 px wide) and across the top on phones. It scrolls if it's taller than the space above the sheet. Lower priority for visual design, but it should still use the design system's components.

- **Header:** "Display" and a close (×) button.
- **Planet style:** segmented control: **Dots** | **Shaded spheres**.
- **Color planets by:** segmented control: **Distance** | **Planet size** (Planet size is the default). Changes what the planet gradient means, and which slider (Distance or Planet size) shows the gradient as its fill.
- **Colors:**
  - **Planet gradient:** a horizontal color bar showing the planet gradient, with three draggable markers (near, middle, far). Each marker is a small rounded square filled with its color, with its distance below it (for example "1,735 ly"). The scale under the bar reads "Sun" on the left and "Kepler-1283 b" on the right. Markers can't pass each other.
  - **Five color rows:** Gradient start, Gradient middle, Gradient end, Height lines, Rings. Each row has a color swatch (opens a color picker), a hex field, and R, G and B number fields (0–255). All three stay in sync.
- **Depth cueing:**
  - On (checkbox)
  - Preview: show depth as colors (checkbox; yellow = near, blue = far)
  - Measure depth from: segmented control: **Nearest to farthest** | **Camera zoom**. The **Zoom range** slider (±5% to ±200%) appears only for Camera zoom.
  - Sliders: Far dot visibility, Near dot size, Far dot size, Darkening, Starts at, Full strength at, Curve, Lines and rings fade
  - Fade color: color swatch
- **Depth of field:**
  - On (checkbox)
  - Sliders: Sharp zone (±0–50%), Blur amount (0–100%)
- **Live readout:** a line describing the current depth range, then a monospaced block listing every setting.
- **Buttons:** **Copy settings** | **Reset**

Each slider has a name and value on one row, then the slider, then a short muted hint sentence explaining it.

---

## 12. Copy and number style

- Sentence case everywhere ("Planet size," not "Planet Size").
- Compare to familiar things: "× Earth," "× Sun," "billion yrs," "ly" (light-years), "AU" (Earth–Sun distances).
- Thousands separators ("30,000"). Up to 2 decimals for small values, and no trailing zeros ("0.5," not "0.50").
- Ranges use an en dash with spaces: "0.5 – 2× Earth." A "+" means "and above" at the top end.
- Missing data reads "Not measured," never blank or "N/A."
- Counts handle singular: "1 planet shown," "1 planet within 10%…"

---

## 13. States to design

- **Loading:** "Loading map…" centered over a black screen.
- **Sheet:** lowest, middle and highest heights, and mid-drag.
- **Tabs:** each of the three selected, including the empty Search tab.
- **Sliders:** off (full range, dimmed), active (part of the range), a handle at the right end ("+"), handles meeting.
- **Counts:** many planets, one planet, zero planets.
- **Similar Planets:** a planet with many matches (Uranus, 118), one match (Mars), and zero matches (Mercury). The first (Mercury) and last (Neptune) planets have a neighbor peeking on only one side.
- **Map:** straight down (no height lines) and tilted (height lines and rings showing). A planet selected (white ring plus card), and hovered (desktop).
- **Planet card:** with all values, with "Not measured" and estimated notes, and with other planets around the same star.
- **Map controls:** Tilt button reading "3D" and reading "2D." Compass arrow at an angle.

---

## 14. Placeholders and open items

- **Search tab:** no UI yet.
- **Similar Planets:** gray circles stand in for planet artwork, and the lorem ipsum paragraph stands in for real copy.
- **Map control icons:** the `+`, `−`, `3D`/`2D` and `◐` labels are text characters standing in for proper icons.
- **Display panel:** currently a developer tool. It may later be trimmed or hidden from regular users.

---

## 15. Accessibility notes to keep

- The tabs, sheet handle, sliders, carousel and gradient markers all work with the keyboard and have screen-reader labels.
- The sheet respects "reduce motion" (no sliding animation).
- Touch targets on phones are larger than they look: sliders respond across their whole row, and gradient markers have extra tap area.
- Text on the map (Sun label, scale bar) has a dark outline so it reads over the bright galaxy image.
