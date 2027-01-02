# Exo UX Write-Up

A UX description of the Exoplanets of the Milky Way app as it is built today (`web/index.html`), for a Figma Make session that will restyle it with an existing design system.

**How to use this document.** Every screen element, label, state and interaction listed here exists in the current app. Keep the structure, the content, the copy and the behavior. Change the look: type, color, spacing, corner radius, icons and component styling should come from the design system. Where the current app uses a placeholder, this document says so.

---

## 1. What the app is

An interactive 3D map of every known planet outside our solar system (exoplanets) that NASA has a distance for. The planets sit at their real positions around the Sun, on top of a picture of the Milky Way. People explore the map by panning, zooming, tilting and rotating it, and narrow down which planets are shown with filters in a bottom sheet.

- **Data:** NASA Exoplanet Archive, 6,065 planets on the map. All numbers compare to Earth or the Sun (for example "2.1× Earth"), so non-scientists can read them.
- **Main device:** iPhone in portrait. It also works on desktop browsers with a mouse.
- **Look today:** dark theme, moving to Untitled UI's dark styles one area at a time (the Planet filter sliders, the main tabs and the Similar planets list have already moved). Near-black space background, a dark sheet, white and light-gray text, and purple (`#7F56D9`) slider fills.

---

## 2. Screen layout

The app is one screen with layers stacked on top of each other:

| Layer | Position | What it is |
|---|---|---|
| Map | Full screen, behind everything | The 3D galaxy map |
| Map overlay | Drawn on the map | Sun marker, selection rings, scale bar |
| Map controls | Top right, 16 px from the top and right edges | One button: Display (◐) |
| Bottom sheet | Bottom of the screen, full width on phone (up to 720 px wide and centered on desktop) | Title, tabs and all the filtering UI |
| Planet card | Top of the screen (top right on desktop) | Details for one tapped planet |
| Display panel | Top of the screen (top left on desktop) | Visual tuning settings |
| Tooltip | Next to the mouse pointer (desktop only) | Name of the planet under the pointer |
| Loading message | Center | "Loading map…" while data loads |

---

## 3. The map

### What's on it
- **Galaxy image:** a flat picture of the Milky Way lying in the map's "floor." A sharper close-up image of the area around the Sun fades in when you zoom in.
- **Planets:** one dot per planet. By default, dots are colored by planet size along a four-color gradient: a start color `#4D8DFF` at the far left (0.3× Earth, added Dec 8, 2026 for tuning), blue `#4D8DFF` at Earth's size, pink `#E05CC8` at Neptune's (3.9× Earth) and gold `#FFC23D` at Jupiter's (11.2×) and above. Each color and its position can be changed in the Display panel. The Display panel can switch the colors to distance from the Sun instead (blue at the Sun, pink at 1,735 light-years, gold at 6,310 light-years and beyond). Dots have a thin dark outline. Dots can also be drawn as small shaded spheres (a setting in the Display panel).
- **Height lines and rings:** when the map is tilted, each star gets a thin vertical line (gold `#FFD35C`) dropping from its planets to the galaxy floor, and a small flat ring (pale yellow `#FFF3A8`) where the line meets the floor. These show how far above or below the galaxy's plane each star sits. They fade in as you tilt, and are hidden when the map is viewed straight down.
- **Depth fading:** planets farther from the camera are smaller, darker and more see-through, so the 3D depth reads clearly. An optional blur ("depth of field") softens planets away from the center of the view.
  - **Known problem:** the fade compares the planets on screen to each other. The nearest is fully solid, and the farthest is fully see-through (0%) and shrunk to 0.2× size, however small the real difference in distance. So whenever 2 or more planets are on screen, one is invisible. This makes Earth's 58 matches hard to see, and a planet tapped in the Similar planets list can vanish inside its own selection ring. Replaced by (on by default since Dec 7, 2026; a toggle in the Display panel turns it off):
  - **Spotlight fade:** dots fade by how far they sit from the middle of the view **on screen**, not by depth.
    - The middle is always the middle of the open map area, so focus only changes when the view moves. A selected planet is always drawn solid, wherever it is on screen (with its line and ring).
    - Dots inside the **solid zone** (18% of the open map area's shorter side) are fully solid and 150% size. They ease down to the **faintest dot** opacity (0%, fully faded) and 10% size at the **fade edge** (120%). These defaults were picked by Marcus on Dec 7, 2026.
    - The spotlight is a fixed size on screen, so zooming in pushes neighbors outward and they fade; zooming out pulls them back in.
    - With it on, framing a set of planets (for example Earth's 58 matches) fits them inside a **framing circle** in the middle of the view ("Frame planets within", default 50% of the open map area's shorter side). It used to fit them inside the much smaller solid zone, which zoomed out too far and made the planets look tiny. At 50%, the outermost framed planets start a little faded (about 86%).
    - Height lines and rings fade with their planet.
    - All six numbers are sliders in the Display panel, and "Copy settings" includes them.
- **Sun marker:** a small white ring with a dot in the middle and the label "Sun," drawn on top of the map.
- **Scale bar:** bottom right, 16 px from the right edge and just above the sheet. A white bracket with a label like "100 light-years," always a round number (1, 2 or 5 × a power of ten) and 60–150 px long. When the map is tilted the label adds "(at center)." It moves up and down with the sheet.

### Gestures
| Action | Touch | Mouse |
|---|---|---|
| Move around | Drag with one finger | Left-drag |
| Zoom | Pinch (zooms toward the fingers) | Scroll wheel (zooms toward the pointer) |
| Rotate and tilt | Two-finger twist and drag | Right-drag |
| Select a planet | Tap a dot, or tap it in a Similar planets list | Click a dot |
| See a planet's name | — | Hover over a dot |

- Tilt goes from straight down (2D) to 85° (almost side-on).
- When you let go of a rotation, it eases to a stop over about a second.
- The view centers on whatever is in the middle of the open map area above the sheet. When the sheet moves, the map slides with it so the same point stays centered (see section 5).

### Starting view
The app opens tilted 45° over the whole galaxy (a 3D view, so height lines show), with the sheet at its lowest height. There is no button to switch to a flat, straight-down view; people tilt with two fingers.

---

## 4. Map controls (right edge)

One 40 px button (rounded square), top right, 16 px from the top and right edges of the screen. The planet card and, on phones, the Display panel stop 68 px short of the right edge so they never cover it.

| Button | Label today | What it does |
|---|---|---|
| Display | `◐` | Opens and closes the Display panel (section 11) |

The compass, zoom in (`+`), zoom out (`−`) and 2D/3D buttons were removed. Zooming, turning and tilting are done with gestures only.

---

## 5. The bottom sheet

The main UI. A panel anchored to the bottom of the screen with rounded top corners, a soft shadow and a translucent dark background.

### Structure (top to bottom)
1. **Drag handle:** a short horizontal pill centered at the top.
2. **Title row** (always visible):
   - Left: **"Exoplanets of the Milky Way"** (page title)
   - Right: the live count, for example **"6,065 planets shown"** (the number is bold). It reads "1 planet shown" for one. The number changes instantly (no counting animation).
3. **Tabs:** **Planet filter** | **Search** | **Similar planets**, in sentence case. Planet filter is selected at start.
   - **Look (from the Figma Make file):** an underline tab bar. A 1 px gray line (`#292929`) runs under all three tabs. Labels are 14 px semibold. The selected tab has white text and a 2 px white underline; the others have gray text (`#A3A3A3`) that turns white on hover (desktop). Tabs share the width equally.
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

## 6. Tab 1: Planet filter

Seven range sliders, then a summary, then three buttons.

### Range sliders
Each slider has two handles (a minimum and a maximum). Planets outside the range are hidden from the map immediately.

**Look (from the Figma Make Planet filter file, Untitled UI dark theme):** name 16 px semibold #FAFAFA (dimmed to #B2B2B2 at full range), range and hint 14 px #A3A3A3, 44 px slider row, 6 px #262626 track with a #7F56D9 fill, 24 px white handles with a 2 px #B692F6 ring and a focus ring in the same color, 24 px between sliders.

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
- **Reset view:** flies back to the starting view (whole galaxy, tilted 45°, galaxy center up).

---

## 7. Tab 2: Search

Built from the Figma Make "Search_Tab" design (Untitled UI dark mode colors).

- **Search box:** finds planets by name or star system. Capitals, spaces and dashes don't matter, so "trappist1e" finds TRAPPIST-1 e. While there's text, a **Planets** list appears with up to 8 matches (names that start with the text first), each showing its thumbnail (or a gray circle) and distance. Pressing Enter picks the first one. Typing also narrows Recent and Browse to what matches. A clear (×) button appears at the right of the box while there's text; it's the app's own button, so it shows on iPhone and iPad too (the browser's built-in one is hidden so Mac and PC don't show two).
- **Filter button:** to the right of the box. It doesn't do anything yet, and its number badge stays hidden until there are real filters to count.
- **Recent:** a row of 4 round planet pictures with names (an avatar row). It holds the last 4 planets with their own picture (the ones in the Similar planets lists) selected anywhere in the app (map, Similar planets lists, or search), newest first, and remembers them between visits. Planets without a picture can still be selected, but they don't go in Recent, so every Recent planet shows its picture. The row only updates when the Search tab is opened, so it never reshuffles while you're looking at it. A first visit starts with 4 planets from Earth's Similar planets list that have their own pictures (Proxima Cen b, YZ Cet d, Teegarden's Star c, TRAPPIST-1 f). **Clear** empties it ("No recent planets.").
- **Tapping a planet** in the Planets list or in Recent selects it (name badge on the map) and zooms the map to it.
- **Browse:** 8 tiles in two columns. Counts come from the data: Goldilocks zone (0.35–1.75× Earth's starlight), Earth-size (0.8–1.25× Earth's size), Rocky worlds (up to 1.6×), Within 50 light-years, Earth-like orbits (G-type star at 0.7–1.5 AU), Sun-like stars (G-type stars). **Your saved planets** (outlined) and **Famous exoplanets** still show the design's placeholder numbers (4 and 12). The tiles don't do anything yet.

---

## 8. Tab 3: Similar planets

Compares one solar system planet with every exoplanet, filters the map to the exoplanets that match it, and lists those matches.

**What counts as a match:** within 10% of the solar system planet's size **and** within 10% of its weight (mass).

### Structure (top to bottom)
1. **Planet carousel:** a horizontal, swipeable row of the eight solar system planets in order from the Sun: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune.
   - The current planet is large and centered, 34.5% of the sheet's width. Each planet is real artwork with its own soft glow, cut out from a black background.
   - The previous and next planets peek in at the left and right edges, at 40% opacity. Each shows a sliver 10% of the screen width (about 39 px on a 390 px phone; their glow reaches about 13 px further).
   - **Saturn** is special-cased because of its rings: its ball is sized to the same circle as the other planets, then drawn at 90% (Marcus's choice), so its ball sits just inside their top and bottom lines. The rings hang outside the circle into the gaps, without changing the spacing or how much the neighbors peek in.
   - Snaps to one planet at a time. Starts on **Earth**.
2. **Planet name:** large, centered title (for example "Mars").
3. **Chart header row:** "Every exoplanet by size & mass" on one line on the left, "smaller → bigger" on the right (smaller, muted).
4. **Chart:** a short, wide scatter plot with rounded corners, about 4 times wider than it is tall.
   - Every exoplanet with a size and a mass is a small dot. Size runs left (small) to right (big), and mass runs bottom (light) to top (heavy). Both axes use the same full range for every planet.
   - Tiny label in the top-left corner: "↑ heavier"
   - Two translucent blue bands mark ±10% of the current planet's size (vertical band, with a thin outline) and ±10% of its mass (horizontal band).
   - **Matches**, the dots where the two bands cross, are solid blue (`#4D8DFF`) and drawn on top.
   - Other dots are translucent white. **Hollow** dots are planets whose mass NASA estimated from their size rather than measured. They form a visible diagonal streak.
   - A small white ring marks the current solar system planet's own position.
5. **Position label:** the planet's name in blue, centered under its size band (for example "Mars" under the band). It stays inside the chart's edges at the extremes.
6. **Match count:** for example "1 planet within 10% of Mars's size and mass"
7. **Body text:** one paragraph per planet, written in a warm, wondering voice (in the spirit of Carl Sagan and Neil deGrasse Tyson). Each opens differently and mentions the real match count and a notable match.
8. **Match list:** four tabs and a grouped list of the matching planets (details below).

### Match list

**Tabs:** **Size** | **Sunlight** | **Distance** | **Star**, in that order. Size is selected when you arrive. The tab bar is a dark gray pill (`#141414`, 4 px padding, 8 px corners) holding four equal 44 px buttons, 14 px semibold. The selected tab has a gray background (`#525252`) and white text; the others have gray text. Arrow keys move between tabs. Switching tabs never moves the page up or down: the list keeps at least its previous height until you pick another planet.

**Each tab splits the matches into sections.** Each section has a header (dark gray bar `#141414`, 8 px corners, 10 × 12 px padding, 14 px semibold white text, the count on the right in gray).

| Tab | Sections, in order | Header style |
|---|---|---|
| Size | 98–100% Nearly identical to [planet] · 95–97% Very close to [planet] · 90–94% Close to [planet] | Percentage, then title. Based on size alone, using the rounded size shown in the row (1.02× counts as 98%) |
| Sunlight | Cooler than [planet] (under 0.5×) · Similar to [planet] (0.5–2×) · Hotter than [planet] (2–10×) · Much hotter than [planet] (10× or more) · Sunlight unknown | A colored sun icon, then title |
| Distance | Nearby · within 50 ly · Our region · 50 to 500 ly · Far · 500 to 2,000 ly · Very far · 2,000+ ly | Title only |
| Star | Sun-like stars (G) · White-yellow stars (F) · Orange dwarfs (K) · Red dwarfs (M) · Other or unknown stars | A colored ring icon, then title. Ordered from most to least like the Sun |

Empty sections are left out.

**Each planet row** (20 px padding top and bottom, a 1 px divider below):
- **Left:** a 56 px planet thumbnail. Planets with artwork show their picture (from `web/images/exoplanets/`), with a soft glow spilling about 4 px past the circle. Planets without artwork yet show a plain gray circle (`#262626`). Venus (31), Earth (58), Mars (1) and Jupiter (21) have art for every match. Saturn, Uranus and Neptune's lists still show gray circles.
- **Name:** 16 px semibold white. An optional small badge sits next to it (see below).
- **Two detail lines,** 14 px, 12 px apart, no dot separators:
  - Line 1: size ("1.01× size") and sunlight (sun icon + "5.4× sunlight")
  - Line 2: distance ("217 ly") and star temperature (ring icon + "0.58× Sun's temp")
- **The detail the tab is about gets a gray rounded chip** (`#525252`, semibold) behind it: size on Size, sunlight on Sunlight, distance on Distance, Sun's temp on Star.
- Every row fits on two detail lines on a 375 px wide phone. Weight is not shown, because 49 of Earth's 58 weights are estimated from size.

**What the numbers compare to:**
- **Size and sunlight compare to the picked planet.** On Venus, "1.01× size" means 1.01 times Venus's size, and "0.5× sunlight" means half the sunlight Venus gets.
- **Star temperature compares to the Sun** (5,772 K), the same on every planet.
- **Distance** is light-years from us.

**Icon colors** (the same on all four tabs, so a row's icons don't change color between tabs):
- Sun icon, by sunlight compared to the picked planet: blue `#378ADD` cooler, yellow `#EF9F27` similar, amber `#BA7517` hotter, red `#E24B4A` much hotter, gray `#B4B2A9` unknown.
- Ring icon, by star type: yellow `#EF9F27` Sun-like, gray `#B4B2A9` white-yellow, amber `#BA7517` orange dwarf, red-orange `#D85A30` red dwarf, dark gray `#737373` other.

**Sort order inside each section:** by the tab's own value. Size: closest to the picked planet's size first. Sunlight: least to most. Distance: nearest first. Star: closest to the Sun's temperature first. Ties go to the nearer planet.

**Badge:** one planet per tab gets a small gray badge (12 px semibold, full rounded corners): **"Closest to us"** on the Distance tab (the nearest match) and **"Closest match"** on the other three (the closest size, sunlight or star temperature to the picked planet; sunlight is compared as a ratio, so 0.5× and 2× count as equally far).

**Tap a planet to see it on the map:** tapping a row zooms the map to that planet, the same way the map zooms to Mars's single match. The planet gets the map's white selection ring. The row turns gray (`#1F1F1F`, 8 px corners) with a white ring around its thumbnail. Tap the same row again to zoom back out to all the matches. Scrolling the list never counts as a tap. The pick stays when switching list tabs and clears when you pick another solar system planet. Rows work with the keyboard too (Enter or Space).

### Behavior
- **Moving between planets:** swipe the carousel, tap a peeking neighbor, or use the left and right arrow keys. Swiping sideways on the title, chart, text or list does **not** change the planet; only the carousel does.
- **The centered planet always filters the map.** Opening the tab or landing on a planet sets the Planet filter tab's Planet size and Planet mass sliders to ±10% of that planet. Every other slider opens fully. The sheet's "planets shown" count updates to match the chart's count.
- After a pick, the map glides (ease in, ease out, 1.2 seconds) to frame all the matching planets, keeping the current tilt and heading. With no matches (Mercury) it stays put.
- **Filter motion (all tabs):** when a filter changes, dots that stop matching fade out and shrink over about 0.2 s instead of vanishing, and dots that start matching appear instantly. Height lines and rings still switch instantly. With the system "reduce motion" setting on, dots change instantly.
- Moving any slider by hand on the Planet filter tab clears this link. Returning to Similar planets applies the centered planet again.

### Match counts per planet (current data)
| Mercury | Venus | Earth | Mars | Jupiter | Saturn | Uranus | Neptune |
|---|---|---|---|---|---|---|---|
| 0 | 31 | 58 | 1 | 21 | 8 | 118 | 52 |

Zero is a normal result (Mercury), so the design needs a good "0 planets" state for the chart, the list and the map. Today Mercury's list area just says "This list is coming soon."

---

## 9. Planet card

**Planet name badge (shown first).** Tapping a planet's dot, or a planet in a Similar planets list, selects it and shows a small name badge just left of its dot, instead of opening the card right away:
- **Look (from the Figma Make Search tab):** a dark rounded box (`#0E0E16`, 1 px `#69686E` border, 8 px corners) with a 28 px planet picture and the name in 14 px Inter Medium. A 20 px round × button overlaps its top-right corner.
- **Picture:** the planet's own thumbnail if it has one, otherwise a stand-in blue planet (`web/images/exoplanets/_default.png`).
- **Position:** vertically centered on the dot, 10 px clear of its selection ring. It follows the dot as the map pans, zooms and tilts, and stays the same size on screen. It isn't kept on screen: it slides off with the dot and comes back with it. It hides if the planet is filtered out.
- **Tap the picture or name:** opens the planet card below, a stand-in until the new planet detail page is designed. Closing the card leaves the badge.
- **Tap ×:** closes the badge and clears the selection (and a picked row in a Similar planets list). The map doesn't move.
- **Only one badge:** selecting another planet moves the badge to it. Taps on a badge are ignored for a moment after it appears, so the tap that selected the planet can't also hit the badge's ×.
- **Built as a reusable piece too:** `web/components/planet-badge.html`.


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

### Planets that share a star: rings and a list (Dec 11, 2026)
- **Rings (Dots style only).** Planets around the same star sit at the same spot on the map, so they're drawn as rings around each other: the planet closest to its star is the dot in the middle and the next one out is a ring around it (planets with no orbit distance count as farthest out). At most 2 dots are drawn per star: the middle dot (closest to the star) plus 1 ring, which makes the stack 1.5× a normal dot. A star's 3rd planet and beyond aren't drawn on the map, so busy systems like TRAPPIST-1 (7) and Kepler-90 (8) stay clean; those planets still appear in the star's list when it's tapped. Shaded spheres style is unchanged.
- **Tapping a ringed dot** selects the planet whose ring is under the pointer (inside the middle dot picks the middle planet; outside the outer ring picks the outer drawn planet). Hovering on a computer names that ring's planet.
- **White selection ring** goes around the outside of the whole star, so it never covers one of the rings.
- **Name badge becomes a list.** For a star with several shown planets, the badge lists all of them top to bottom, closest to the star first, each with its picture. The selected planet's row is highlighted and lines up with the dot. Tapping another row selects that planet; tapping the selected row opens its details. × closes it. A lone planet still shows the one-row badge.
- Filters apply: a filtered-out planet leaves the rings and the list.

## Planet details sheet (Dec 16, 2026)
Built from the Figma Make "Planet_Details" version (the B wireframes).
- **Opening:** tap a planet's name in its badge on the map (for a star with several planets, tap the highlighted row). Like a place in Apple or Google Maps, the sheet's explorer content (tabs and panes) is swapped for the planet's details, in the same sheet. It opens at 50% (or stays at 85% if the sheet was already there).
- **Heights:** the same 3 as the explorer: lowest (15% of the screen), 50% and 85%. Drag or tap the handle, or drag the header row ("The planet · 1 of 3").
- **3 pages, swiped left and right:** The planet, Next to Earth, Its orbit. One page marker, 3 white dots (the current page is solid white), stays at the bottom of the visible sheet while you scroll and swipe, as far up from the bottom as "Search" sits in the explorer's tabs at the lowest sheet height (so at the lowest height it lines up with "Search"; about 34 px above the screen's bottom on a phone). Pages slide and scroll under it, on a soft see-through pill, and each page ends with room to clear it. The dots can be tapped, and the arrow keys work on a computer. Every page you swipe to starts at its top (the page you left goes back to its top once the swipe has landed). The header and picture area use the same background as the rest of the page.
- **Closing:** × (or Escape) closes the details and brings back the explorer at the height it had. The planet stays selected with its badge. Only × (or Escape) closes the details: tapping the map or closing the planet's badge leaves them open.
- **Other planets:** selecting another planet while the details are open (on the map or in the badge's list) shows that planet's details, on the same page.
- **Everything comes from the planet's data.** Kind of planet from size (rocky up to 1.6×, mini-Neptune to 4×, Neptune-like to 8×, gas giant above); the one-line summary from size and where it sits in the Goldilocks zone; the 4 tiles (size, starlight, gravity, star temperature; "—" when missing); weight and density as raw numbers with Earth ratios; star temperature, size and age with Sun ratios; Earth and the planet drawn to scale (the bigger one fills its half); bars against Earth; "temperature without air" estimated from starlight (Earth: about −18 °C); both orbits drawn against their own star's Goldilocks zone; where each sits from hot edge to cold edge; the star's size in the planet's sky. Rows the data can't fill are left out.
- **Pictures:** the planet's own art at 256 px (new images/exoplanets/*_256.webp files), otherwise the badge's stand-in picture.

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


**Color planets by: Earth-like** (added Dec 11, 2026). A third choice next to Distance and Planet size. Each planet gets a score where 0 is Earth: the farther from 0, the less like Earth in size and temperature. Smaller or cooler planets get a score below 0 and sit left of Earth on the gradient; bigger or hotter ones get a score above 0 and sit right of it.
- Each doubling (or halving) of Earth's size counts 1 step. Each 1.41× warmer (or cooler) than Earth counts 1 step, so temperature counts twice as much as size. Temperature comes from starlight (a planet's temperature goes with the 4th root of its starlight).
- Size and temperature steps add up like the sides of a right triangle, so being off in both counts more than being off in one. For a planet that is bigger but colder (or smaller but hotter), whichever is farther off decides the side.
- Planets with no starlight value (277) are placed by size alone.
- The gradient bar runs from −6 (much smaller and cooler) to +8 (much bigger and hotter). Default markers: −4, Earth (0), +3.5, +7. Most known planets land well right of Earth (the middle planet is about +3.7).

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
- **Tabs:** each of the three main tabs selected, including the empty Search tab; each of the four list tabs (Size, Sunlight, Distance, Star) selected.
- **Sliders:** off (full range, dimmed), active (part of the range), a handle at the right end ("+"), handles meeting.
- **Counts:** many planets, one planet, zero planets.
- **Similar planets:** a planet with many matches (Uranus, 118), one match (Mars), and zero matches (Mercury). The first (Mercury) and last (Neptune) planets have a neighbor peeking on only one side. List rows with and without a badge, a tapped (selected) row, and rows with "Unknown" sunlight.
- **Map:** straight down (no height lines) and tilted (height lines and rings showing). A planet selected (white ring plus card), and hovered (desktop).
- **Planet card:** with all values, with "Not measured" and estimated notes, and with other planets around the same star.

---

## 14. Placeholders and open items

- **Search tab:** no UI yet.
- **Similar planets:** Most planets in the match list still show a plain gray circle in place of artwork (Venus, Earth, Mars and Jupiter have art; Saturn, Uranus and Neptune's lists don't yet). Mercury's list area says "This list is coming soon."
- **Map control icon:** the `◐` label is a text character standing in for a proper icon.
- **Depth fading:** fix the problem described in section 3 so tapped and on-screen planets stay solid.
- **Display panel:** currently a developer tool. It may later be trimmed or hidden from regular users.

---

## 15. Accessibility notes to keep

- The tabs (main and list), sheet handle, sliders, carousel, list rows and gradient markers all work with the keyboard and have screen-reader labels. List rows are buttons labeled "[planet], show on map" and announce whether they're selected.
- The sheet respects "reduce motion" (no sliding animation).
- Touch targets on phones are larger than they look: sliders respond across their whole row, and gradient markers have extra tap area.
- Text on the map (Sun label, scale bar) has a dark outline so it reads over the bright galaxy image.

### Page 3 orbit drawing at true size (Dec 18, 2026)
- Earth's side is always drawn the same way: Earth's orbit 36 px from the Sun, with the Sun's Goldilocks zone at its real size around it.
- The planet's side uses that same scale when it fits ("true size" under both names).
- A system too small to see (dim red stars like TRAPPIST-1) is zoomed in inside a magnifier circle, labeled "zoomed in 49×". A dashed circle by the Sun on Earth's side marks how big it really is, with dashed lines joining the two.
- A system too big to fit (bright stars, far orbits like HR 8799 b) is shrunk, labeled "shrunk 32×". A dashed ring shows Earth's orbit shrunk the same amount.
- The Goldilocks zone uses the blue highlight from the Similar planets graph (#4D8DFF line, 20% fill), in the drawing and the legend.
- The note under the legend says which of the three cases you're looking at.
- The star's brightness on page 3 now comes from its size and temperature when the data has both. About 1 in 15 catalog starlight numbers don't match their own star (TOI-5893 b says 193× Earth's; its star and distance give about 28×), which made zones too big. Page 3's starlight number and "too hot / too cold" follow from the same brightness.
- When both sides of page 3 are at true size, Earth's orbit is drawn as a dashed ring on the planet's side too, so every case (true size, zoomed in, shrunk) shows a size comparison.
- Whenever the planet's side shows Earth's orbit as a dashed ring (true size or shrunk), two dashed lines join that ring to Earth's orbit on the right, matching the zoomed-in drawing.
- The divider under the picture on all 3 details pages now matches the other dividers: same color (#222), inset to the 16 px side margins instead of running edge to edge.
- The two connecting lines now run from the very top and bottom of the dashed Earth ring to the very top and bottom of Earth's orbit.
- Planet dots on the page 3 orbit drawing are 12 px wide (were 10).

### Save (heart) button on Planet details (Dec 22, 2026)
- Same 44 px square button as the close ×, in the bottom-right corner of the picture area on all 3 pages: 16 px from the right edge (lined up with the ×) and 4 px above the bottom of the picture area (the same gap as between the × and the top of the picture area).
- **Title alignment (Dec 30, 2026):** the page title ("The planet · 1 of 3") lines up with the top of the heart and × buttons, not their middle, so it sits at the same height as the explorer's "Exoplanets of the Milky Way" (33 px below the top of the sheet).
- Tap to save or unsave; the heart fills when saved, on all 3 pages at once. Saved planets are kept on this device.
- The Search tab's "Your saved planets" tile shows the real count ("2 planets · show on map"), or "Tap the heart on a planet to save it" when there are none. Tapping the tile still does nothing yet.
- Moved the heart directly below the close × (8 px between them), still lined up 16 px from the right edge.
- Moved the heart into the sheet header, to the left of the close × (8 px between them). It stays put while swiping between pages and shows each planet's own saved state.
- Stars on the page 3 orbit drawing are now a yellow disc with a soft halo (#FAC775 center 9 px wide, #EF9F27 halo at 30%), on both sides. The closest an orbit is drawn went from 8 to 14 px from the star, so the planet dot never covers the star.

### ⓘ detail button on Similar planets rows (Dec 28, 2026)
- Borrowed from iOS Settings (Wi-Fi, Bluetooth) and Phone › Recents: tapping a row still zooms the map to the planet (and a second tap zooms back out); tapping the ⓘ on the right opens that planet's Planet details sheet.
- 20 px icon with a 1.75 px line (Figma Make's icon size, same as the × and the row's sun/ring icons), in the page's text color, inside a 44 px tap area. The icon sits 36 px from the screen's right edge (double the mock's 18 px).
- Tested in a phone-size browser: a drag that starts on an ⓘ scrolls the list and opens nothing.
- The ⓘ is now 40 px (doubled, line weight scaled with it) in a 48 px tap area, still 36 px from the screen's right edge.
- The ⓘ is now 27 px (a third smaller than 40 px), in a 44 px tap area, still 36 px from the screen's right edge.
- The ⓘ now uses the same gray (#A3A3A3) as the description text above the list ("Here is a number to stir the imagination…").

### Tilt shift (miniature look) (Dec 28, 2026)
- A stand-alone effect in the Display panel with its own on/off checkbox and settings, separate from depth of field, glow and light rays. Any mix of them can be on.
- A sharp strip across the middle of the visible map (above the sheet; it follows the sheet as it moves). The blur builds smoothly above and below it to full at the edges. Colors get a little richer and slightly more contrasty.
- Controls: Sharp band (default 20% of the visible map), Blur strength (60%), Color boost (25%). Off by default.
- Fades out between 25° and 8° of camera tilt, so the straight-down view stays clean.
- Labels, the scale bar, the sheet and buttons stay sharp (they're drawn on top of the map).
- Roll back: the checkpoint before tilt shift is commit 0492583 (tag before-tilt-shift locally; GitHub refused the tag push).

### Depth of field, redone as a camera blur (Dec 29, 2026)
- Replaces the old dots-only depth of field (dots grew and faded). Now the whole map blurs, the galaxy pictures and planet dots alike, the way a camera lens does.
- Focus: where the middle of the visible map (above the sheet) meets the galaxy. Things nearer or farther blur more the farther they are from that distance; things in front go out of focus faster than things behind, like a real lens. Bright dots turn into soft round discs.
- Each planet dot blurs by its own distance (dots float above and below the galaxy), the galaxy by its own.
- Controls (same on/off as before): Sharp zone (default ±8%), Blur amount (50%, the blurriest anything gets), Lens (50%, how quickly things go out of focus). Off by default.
- Fully independent of tilt shift, glow and light rays.
- Labels, the scale bar, the sheet and buttons stay sharp.
- Roll back: checkpoint commit "Checkpoint: before the new depth of field" (8ec1946).

### Estimated Goldilocks zones (Dec 29, 2026)
- 17 planets have an orbit distance and a star temperature but no star size or starlight (found by imaging, microlensing or eclipse timing), so page 3 used to show only Earth's side, with no explanation.
- Their star's brightness is now estimated from its temperature (ordinary stars of a given temperature tend to be a predictable size: radius ≈ (temperature ÷ the Sun's)^1.8), so they get the full orbit drawing.
- On those pages, the text under the drawing describes the orbit as usual, then adds: "Its star's brightness was never measured, so this Goldilocks zone is an estimate based on the star's temperature." The captions under the drawing are unchanged, so all three pages still line up.
- The ⓘ now sits halfway between the text column and the screen's right edge (24 px each side), on any phone width.
- The ⓘ now sits 14 px from the text column and 34 px from the screen's right edge.
- The ⓘ now sits 10 px from the text column and 38 px from the screen's right edge.
- The ⓘ is back to 14 px from the text column and 34 px from the screen's right edge.

### "Goldilocks Zone" label on the orbit drawing (Dec 29, 2026)
- A 1 px blue line (#4D8DFF, the zone outline's blue) centered on Earth's circles, from just under the label down into the middle of Earth's blue band.
- The words "Goldilocks Zone" sit on top of the line, their left edge on the line, in the same type as "true size" under "Earth" (12/18, regular), in the same blue.
- Placed from where the drawing actually sits on screen, so it stays centered at any phone width (checked at 393 and 430 px). The label's top sits 6 px below the heart and × buttons.
- The Goldilocks Zone line now stops 4 px sooner, 4 px above the middle of Earth's band.
- **Orbit key moved to the header (Dec 30, 2026):** on page 3 the key (white line = Orbit, blue square = Goldilocks zone) now sits right under the title "Its orbit · 3 of 3" as a subtitle, 4 px below it, in 14 px gray text. Title and key together fit within the 44 px height of the heart and × buttons, so the header stays the same height on every page. The key only shows on page 3.
- **Goldilocks Zone label removed (Dec 30, 2026):** the blue "Goldilocks Zone" text and line over Earth's drawing are gone. The key under the page title now explains the blue zone.
- **Page 2 subtitle (Dec 30, 2026):** "Planets to Scale" sits under "Next to Earth · 2 of 3", in the same spot, size and gray as page 3's key. Page 1 has no subtitle.
- **Closing details keeps the sheet height (Dec 30, 2026):** pressing × returns to the Explorer at whatever height the details sheet was dragged to (lowest, middle or highest). Before, it jumped back to the height the Explorer had when details opened.
- **Same lowest height (Dec 30, 2026):** at its lowest point the planet details sheet now stops at exactly the same height as the Explorer sheet (it used its own 15%-of-screen rule before and sat 2 px lower). Checked on 393×852, 430×932 and 375×667 screens.
- **Page dots 10 px lower (Dec 30, 2026):** the three page dots on planet details now sit 10 px lower than the line of the word "Search" in the Explorer tabs. Pages still end with room to clear them.
- **Star temperature as a ratio (Jan 1, 2027):** the fourth stat tile on The planet page reads like the other three: the star's temperature divided by the Sun's 5,772 K, shown as "0.44×" over the label "Sun’s temperature". The temperature in Kelvin is still listed in the star facts further down the page.
- **Scrolling titles (Jan 1, 2027, trial):** each details page now starts with its own title ("The planet · 1 of 3", "Next to Earth · 2 of 3" + "Planets to Scale", "Its orbit · 3 of 3" + the Orbit key), which scrolls away with the page. The heart and × float fixed in the top-right corner, and the page content scrolls under them and under the grab handle. Before scrolling, everything sits where the fixed header had it. Fall-back point: checkpoint commit 5c0060b.
- **Scrolling titles rolled back (Jan 1, 2027):** tried and undone. The details header (page title, subtitle or key, heart and ×) is fixed at the top of the sheet again, and content scrolls under it.
- **Subtitles slide behind the title (Jan 1, 2027, trial):** the header stays fixed and pages still scroll under it. On pages 2 and 3 the subtitle moves up as far as the page has scrolled (up to 24 px) and disappears behind the title, which now has a solid black background. Swiping to another page shows that page's subtitle at the right spot for how far it's scrolled. Fall-back: checkpoint 5c0060b (same app as a801536).
- **Sliding subtitles kept; new wording (Jan 1, 2027):** page 2's subtitle is now "Planets drawn to scale", and page 3's title is now "Comparing orbits · 3 of 3" (the small "Its orbit" label above the page's heading is unchanged).
- **Page 2 subtitle (Jan 1, 2027):** back to "Planets to scale" (lowercase "scale").
- **"Star size in its sky" (Jan 1, 2027):** the page 3 fact once called "Star in the sky" now has a label that makes clear it's the star's size as seen from the planet. The value ("3× wider than the Sun") and the color line underneath are unchanged.
- **"larger" instead of "wider" (Jan 1, 2027):** the "Star size in its sky" value reads "3× larger than the Sun". Stars that look smaller than the Sun still read "0.5× as wide as the Sun".
- **Chart labels, Similar planets (Jan 1, 2027):** the size & mass chart's title now names the planet you're on ("Where Earth sits among every exoplanet", "Where Jupiter sits…"). A row above the chart points at its corners, "↙ small & light" on the left and "big & heavy ↗" on the right, in 12 px gray. Inside the chart, "↑ heavier" stays top-left and "bigger →" is new at bottom-right. The old "smaller → bigger" next to the title is gone.
- **Corner row removed (Jan 1, 2027):** the "↙ small & light" / "big & heavy ↗" row above the chart is gone, arrows included. Labels now: the title "Where {planet} sits among every exoplanet", then "↑ heavier" (top-left) and "bigger →" (bottom-right) inside the chart.
