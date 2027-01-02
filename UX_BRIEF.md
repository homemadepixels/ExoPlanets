# UX Brief: ExoPlanets

_Last updated: Dec 1, 2026 (evening) by App UX Partner_

## What the app is
- **One line:** An iPhone app for exploring every known exoplanet on a map of the Milky Way, and finding the ones most like Earth.
- **Platforms:** iOS · phone
- **Who it's for:** Curious people who want to explore exoplanets visually (no login, no onboarding; people jump straight in).
- **Main job:** Find exoplanets on the galaxy map, narrow them down by how Earth-like they are, and learn about one planet before backing out to look for another.

## Current stage
2 Shaping · 3 Flows · 5 Critique (first ideation round; nothing is set in stone yet)

## Screens (Marcus's current plan, still open to change)
| Screen | Type | Purpose | Key UI | Notes |
| --- | --- | --- | --- | --- |
| Galaxy map | Maps and location | Home screen. Shows where exoplanets are. | Milky Way map with planet dots; floating card at the bottom with sliders (size vs Earth, warmth vs Earth, etc.) | Built as a web prototype in `web/index.html` |
| Search and A–Z list | Search and filters, Lists | Find a planet by name, or browse the planets that match the current sliders | Inside the floating card, possibly as a tab | |
| Planet details | Detail page | Picture of the planet and a short description | One card in a swipeable carousel | |
| Planet vs Earth | Detail page | Compare the planet with Earth | Second card in the carousel | |
| Its solar system vs ours | Detail page | Compare the planet's star system with ours | Third card in the carousel | |

## Flows (decided)
- None yet.

## Navigation model
- Not decided. Current leaning: the map is the one main screen, with everything else floating above it.

## Design decisions
| Date | Decision | Layer (proven / standout / avant-garde) | Why | Reference |
| --- | --- | --- | --- | --- |
| Nov 24, 2026 | No login and no onboarding; people start on the map | Proven | Let people get value first | `references/app-structure-and-flows.md` ("Ask only what you need") |

## Suggested in round 1, waiting on Marcus
| Date | Idea | Layer | Reference |
| --- | --- | --- | --- |
| Nov 24, 2026 | Map is the only main screen; no tab bar. Everything else is a sheet over it. | Proven | Uber ride flow, AllTrails (Mobbin) |
| Nov 24, 2026 | Bottom sheet with 3 heights: peek (search box + "1,204 planets match" + filter chips), half (results list), full (list with sort + A–Z index). One list instead of tabs. | Proven | Klook, Strava map filters (Mobbin) |
| Nov 24, 2026 | Sliders move out of the card into one filter sheet per chip, with a live match count; a one-tap "Like Earth" preset | Proven + standout | Strava length filter (Mobbin) |
| Nov 24, 2026 | Planet opens as a sheet over the map (map flies to it). Swipe down or X returns to the same results, filters and zoom. | Proven | Airbnb map card, AllTrails place sheet (Mobbin) |
| Nov 24, 2026 | Replace the 3-card side-swipe carousel with one scrolling detail page with jump chips (Overview · vs Earth · Its system). Use side-swipe for next/previous planet in the results instead. | Proven | `references/detail-pages.md` |
| Nov 24, 2026 | Earth comparison as paired bars plus plain-English lines ("A year here lasts 37 days") | Proven + standout | Hevy comparison, MLS stats (Mobbin) |
| Nov 24, 2026 | "Sky from here" view: the star's size and color in the sky vs our Sun | Avant-garde | Sky Guide (ADA Spatial Computing finalist 2024) for the motion idea |
| Nov 24, 2026 | Discovery timeline slider that replays planets appearing 1992 → today | Avant-garde | Needs discovery year added to the catalog |
| Nov 24, 2026 | Extra screens: Saved planets, Famous planets / tours, About the data, "New since your last visit" | Proven + standout | |
| Nov 28, 2026 | Similar Planets tab, option A: a row of the 8 planets drawn by size (pick one), then 3 checkbox rows (Size, Mass, Gravity) each with its own count, a "Matching all checked" total, and a "Show N on map" button. One set of trait choices instead of 24 buttons. | Proven | Lovi, Snapchat (Mobbin), Crouton checklist (Mobbin) |
| Nov 28, 2026 | Similar Planets option B: count grid, planets as rows and Size / Mass / Gravity as columns, each cell shows how many exoplanets match and is tinted by that count; tap a cell to show those planets | Standout | Premier League fixture grid (Mobbin) |
| Nov 28, 2026 | Similar Planets option C: planets lined up to scale, one trait chip at a time, and a strip of every exoplanet's value with a shaded "close enough" band around the picked planet that people can drag wider or narrower | Avant-garde | Strava length filter sheet (Mobbin) for the range control |
| Dec 1, 2026 | Option A, variant A1: scrolling row of planets drawn by size, an iOS grouped list with a switch for Size / Mass / Gravity (each row shows its count and how the planet compares with Earth), a big result number, then a description | Proven | iOS Settings grouped lists; Klook chips (Mobbin) |
| Dec 1, 2026 | Option A, variant A2: one large planet with its name and size vs Earth, a row of small planet dots to switch planets, three tap-to-toggle fact tiles (value vs Earth plus count), a result line with a bar out of 2,017 | Standout | Key facts strip in detail pages (Alma, Noom on Mobbin); Hevy comparison (Mobbin) |
| Dec 1, 2026 | Option A, variant A3: planets placed along a curved orbit line from the Sun, and an overlap diagram of three circles (Size, Mass, Gravity) with a count in every region; tap a circle to light it, and the match is where lit circles overlap. Breaks the proven list of toggles on purpose. | Avant-garde | |
| Dec 1, 2026 | Option B, variant B1: the count grid as a cleaner heat-map table, with a small planet icon by each name, cells tinted in 4 steps with a Fewer/More key, the tapped cell outlined, and a result card | Proven | Premier League fixture grid (Mobbin) |
| Dec 1, 2026 | Option B, variant B2: one row per planet with the planet drawn by size and three short bars (Size, Mass, Gravity) whose length shows the count; tap a bar to pick it | Standout | Hevy comparison bars, Careem list with counts (Mobbin) |
| Dec 1, 2026 | Option B, variant B3: planets lined up across the top in order from the Sun, with three lanes below (Size, Mass, Gravity) holding a bubble sized by count; numbers show only for the tapped bubble. Breaks the proven rule of showing every number. | Avant-garde | |
| Dec 1, 2026 | Review round: legend sheet for what dot color, height lines and rings mean | Proven | Strava map legends, Shell legend (Mobbin) |
| Dec 1, 2026 | Review round: map empty state when filters leave nothing in view ("0 in view · Show the 58 matches") | Proven | Google Maps no results, Blackbird "No matches for filter" (Mobbin) |
| Dec 1, 2026 | Review round: group planets into one glowing cluster with a count when zoomed out to the whole galaxy | Proven | Airbnb map search (Mobbin) |
| Dec 1, 2026 | Review round: quiet the tilted view (height lines only for the selected star and those near the center) | Proven | FocusFlight dark map (Mobbin) |
| Dec 1, 2026 | Review round: histogram of planets behind every slider | Proven | Airbnb price filter (Mobbin) |
| Dec 1, 2026 | Review round: preset tiles above the sliders (Like Earth, Nearest 50, Hot Jupiters, Oldest stars) | Standout | Airbnb "Recommended for you" filter tiles (Mobbin) |
| Dec 1, 2026 | Review round: tap the Earth / Mars / Jupiter tick to set a ±10% range around it | Avant-garde | |
| Dec 1, 2026 | Review round: count rolls like an odometer and dots fade in and out when filters change | Standout | Flighty (ADA Interaction winner 2023) |
| Dec 1, 2026 | Review round: one color system (one accent), real icons instead of text characters, the count as the sheet's hero number | Proven + standout | Untitled UI icons; Flighty |
| Dec 1, 2026 | Review round: dot color = star temperature (real star colors), dot size = planet size | Avant-garde | Sky Guide (ADA Spatial Computing finalist 2024) |
| Dec 1, 2026 | Review round: "light-travel rings" around the Sun labeled with when that light left ("1,000 ly: light left in the 1020s") | Standout (signature) | |
| Dec 1, 2026 | Review round: "Look up from Earth" view: camera at the Sun, planets placed where they are in our night sky | Avant-garde (signature) | Sky Guide (ADA Spatial Computing finalist 2024) |
| Dec 1, 2026 | Review round: opening that starts at the Sun and pulls back to the galaxy, showing how small the explored patch is | Standout (signature) | Moonlitt (ADA Interaction winner 2026) for easy first run |
| Dec 1, 2026 | Review round: Similar Planets uses the matched planet artwork, a "Closest twin" card and a "Show on map" action; chart dots tappable | Proven + standout + avant-garde | Hevy comparison (Mobbin); Tide Guide (ADA Visuals and Graphics winner 2026) |
| Dec 1, 2026 | Review round: sheet height eases to fit each tab's content; idle galaxy drifts slowly; reduce-motion respected | Standout + avant-garde | Family wallet sheets (benji.org/family-values); (Not Boring) Weather (ADA finalist 2021) |
| Dec 3, 2026 | Search tab starts from option 1 (Browse first): Recent, Browse tiles ("Famous exoplanets" replaces "Within 100 ly"), the filter option from option 3, Popular searches (to help beginners), and a place for Saved planets | Proven | App Store browse grid, Google Maps category tiles, foodpanda popular searches (Mobbin, iPhone) |

- **Similar Planets list (built, Dec 4, 2026):** under each planet's paragraph, four tabs (Size, Sunlight, Distance, Star), Size on by default. Earth's Size list is filled in: 58 planets in three groups (98–100% Nearly identical, 95–97% Very close, 90–94% Close), nearest first in each group. Each row: gray circle, name, a "Closest to us" badge on the nearest one, then two lines: a shaded size chip and sunlight, then distance in ly and star temperature compared to the Sun (no dots between). Weight was dropped because 49 of the 58 weights are estimated from size. Group headers show the percentage as plain text, with no chip behind it. Styling comes from the Figma Make version. The Distance tab (built Dec 5) uses the same rows in four groups with text-only headers: Nearby · within 50 ly, Our region · 50 to 500 ly, Far · 500 to 2,000 ly, Very far · 2,000+ ly (Earth: 10 / 9 / 24 / 15), nearest first. The Sunlight tab (built Dec 5) groups by sunlight compared to Earth, each header with the app's sun icon in its own color: Cooler than Earth (under 0.5×, blue), Similar to Earth (0.5–2×, yellow), Hotter than Earth (2–10×, amber), Much hotter than Earth (10× or more, red), Sunlight unknown (gray). Earth: 2 / 3 / 11 / 35 / 7, nearest first. Row sun icons use their group's color on every tab. The Star tab (built Dec 5) groups by star type, each header with the app's ring icon in its own color: ordered from most to least like the Sun: Sun-like stars (G, yellow), White-yellow stars (F, gray), Orange dwarfs (K, amber), Red dwarfs (M, red-orange). Earth: 22 / 7 / 11 / 18, nearest first. Row rings use their group's color on every tab. The shaded chip moves to whichever detail the tab is about: size on Size, distance on Distance, sunlight on Sunlight, star temperature on Star. Other tabs and planets say "This list is coming soon."

## Explored but not chosen
| Date | Idea | Why not | Reference |
| --- | --- | --- | --- |
| Dec 3, 2026 | Search options 2 (type-ahead + name decoder), 4 (shelves) and 5 (fill-in-the-blank sentence) | Marcus picked option 1 as the base; option 3 survives only as the filter button and sheet | See "Search tab" section below |

### Explored, waiting on Marcus: list of matching exoplanets in Similar Planets (Dec 3, 2026)
Five rough wireframes for listing each solar system planet's matches (Mercury 0, Mars 1, Earth 58). Not decisions yet.
| Option | Idea | Layer | Reference |
| --- | --- | --- | --- |
| 1 Ranked list | Count plus sort menu ("Nearest to us"), numbered rows with distance, first few then "Show all 58"; tap a row to fly the map there | Proven | Strava segment leaderboard, OpenTable map results count, Jira sort sheet (Mobbin, iPhone) |
| 2 Map-linked list | Chart / List switch; rows and map dots light up together; "12 of 58 in view" updates as the map moves | Proven + standout | Slopes (ADA Interaction winner 2022), Fresha "venues in map area", OpenTable (Mobbin, iPhone) |
| 3 Twin cards | Swipeable cards, each showing the match at true scale against a dashed outline of the solar system planet, with distance, star, size, mass and year length | Standout | lululemon compare products, AllTrails cards (Mobbin, iPhone) |
| 4 Tappable chart | The ±10% box zooms in and becomes the list: labeled dots, tap or drag to scrub, a small card for the picked planet | Standout + avant-garde (breaks the scannable list on purpose) | Tide Guide (ADA Visuals and Graphics winner 2026), Strava workout chart (Mobbin) |
| 5 Distance ruler + tour | Matches placed on a light-year ruler from the Sun; "Play tour" flies the map stop to stop, nearest first, with a one-line story per stop | Avant-garde (signature) | Flighty (ADA Interaction winner 2023) for turning data into a clear journey; NYT Games for a ritual |
Data notes found while sketching: sorting Earth's matches by "closest match" puts weight-estimated planets on top (all exactly 1.01×), so "Nearest to us" is the better default. Mercury needs a "closest misses" state (Kepler-444 b, 118.8 ly).

Option 1 variants (Dec 3, 2026), still waiting on Marcus. Each pairs a sort with a row style:
| Variant | Sort | Row shows | Layer | Reference |
| --- | --- | --- | --- | --- |
| A | Nearest to us (sort chips always visible) | Big distance number, name, "Red dwarf · found by star wobble", "Closest" badge | Proven | AllTrails saved list, Strava leaderboard (Mobbin, iPhone) |
| B | Most like Earth | Two mini ±10% scales (size, weight), filled dot = measured, hollow = estimated | Standout | Yuka rating dots (Mobbin, iPhone) |
| C | Sunlight like ours | Thumbnail tinted by star color, pills: sunlight ×, distance, star type; "Much hotter than Earth (46)" section | Standout | OpenTable results, AllTrails explore (Mobbin, iPhone) |
| D | Best measured first | Groups by how size and weight were found; check mark on weighed planets; "~" on estimates | Standout | Instagram verified check (Mobbin, iPhone) |
| E | Sun-like star | Big art card with one highlight badge per planet ("Sun's twin star": Kepler-1328 b) | Avant-garde | AllTrails explore, OpenTable (Mobbin, iPhone) |
Data notes: only 4 of Earth's 58 matches have a measured weight (3 also a measured size: Gliese 12 b, TRAPPIST-1 f, LP 791-18 d). Sunlight is measured for 51 of 58. Sorting by "most like Earth" needs a tie-breaker because 1.01× estimates tie. Sunlight must never be labeled as temperature or "habitable".
Marcus liked A (sort buttons on top, name, distance, "Closest" flag) and C (small planet image, groups by sunlight). Dec 3, 2026: five more variants built from A and C, treating estimated numbers as true:
| Variant | Controls | Groups | Icon size | Layer | Reference |
| --- | --- | --- | --- | --- | --- |
| 1 | Chips | Sunlight, cold to hot (Cooler 2, Similar 3, Hotter 11, Much hotter 35) | 24 px, one line | Proven | AllTrails chips, Apple Notes sections (Mobbin) |
| 2 | Two dropdowns (group, sort) | Sunlight, "Similar" open, others folded with counts | 40 px, two lines | Proven + standout | DoorDash sort sheet, AllTrails sort menu (Mobbin) |
| 3 | Chips + a bar sized by group count; tap a part to show it | Sunlight | 52 px, three lines | Standout (no direct example found) | The tab's own "every exoplanet" chart |
| 4 | Chips | Distance in words (Nearby <50 ly 10, Our region 50-500 9, Far 500-2,000 24, Very far 2,000+ 15) | 64 px with tag pills | Standout | OpenTable results, AllTrails saved (Mobbin) |
| 5 | View dropdown | Star type (Sun-like 22, Red dwarfs 18, Orange dwarfs 11, White-yellow 7) | No icon, compact table | Standout | Strava leaderboard (Mobbin) |
Icon rims tinted by star color in every variant. Size groups were left out: 54 of Earth's 58 matches are the same size. Suggested mix: variant 2 base, variant 1 chips for grouping, sort in a dropdown, variant 3 bar as a summary line, 40 px icons.
Marcus's combination, wireframed Dec 3, 2026 (his current direction, not yet built): four buttons on top (Similarity, Distance, Sunlight, Star); gray group bars from variant 1 (title left, count right); rows from variant 2 (40 px planet image with star-color rim, name on line 1 with a "Closest to us" flag, distance plus one callout on line 2). Each group shows a few rows and "Show N more", nearest first. Groups and callout per button:
- Similarity: Nearly identical (within 2%) 10, Very close (within 5%) 17, Close (within 10%) 31. Callout: size and weight vs Earth.
- Distance: Nearby (<50 ly) 10, Our region (50-500) 9, Far (500-2,000) 24, Very far (2,000+) 15. Callout: star type.
- Sunlight: Cooler 2, Similar 3, Hotter 11, Much hotter 35, Unknown 7. Callout: sunlight vs Earth.
- Star: Sun-like 22, Red dwarfs 18, Orange dwarfs 11, Hotter white-yellow 7. Callout: sunlight vs Earth.
Revised Dec 3, 2026 (Marcus's direction, not yet built): no icon rim; plain planet images. Each tab has its own glyph in the gray bar and a glyph + words for one detail on each row:
| Tab | Bar glyph | Row detail |
| --- | --- | --- |
| Similarity | 3 dots (more filled = closer) | Twin circles (dashed Earth + planet) + size and weight |
| Distance | 4 bars (more filled = farther) | Star ring + star type |
| Sunlight | Sun tinted cool to hot (blue, green, orange, red) | Star ring + star type (Marcus's request) |
| Star | Star ring (red, orange, yellow, pale) | Colored sun + sunlight × |
Notes: rings show that every cooler/similar-sunlight match orbits a red dwarf, and Sun-like stars appear only 2,000+ ly out. Keep words next to every color (red/orange are close for color-blind users). Green for "similar" may read as "good"; consider a neutral color. Left out: thermometer (implies temperature), per-row light-year ruler (too wide), discovery-method icon (one more visual language).
Dec 3, 2026: Marcus loves the sunlight suns and star rings (keep as is). He rejected the similarity dots, the twin-circle size glyph and the distance squares. Explored replacements (waiting on Marcus):
- Similarity: 1 match score pill ("94% match" = 100% minus the bigger of the size/weight difference), 2 gauge dial, 3 bullseye (Earth at center, filled ring = group), 4 twin bars (size and weight bars off an Earth line, shows direction), 5 family words (Earth's twins / siblings / cousins).
- Distance: 1 log ruler (dot on a line, ticks at 10 / 100 / 1,000 ly), 2 when the light left ("Light left in 2022"), 3 mini radar (Sun at center, real direction plus distance), 4 shaded distance chip, 5 Voyager travel time ("75,000 yrs by Voyager", at about 17 km/s).
Suggested: similarity = family word in the group bar plus a % match pill on rows; distance = log ruler plus number on rows, with "light left in…" saved for the planet detail view.
Full phone wireframes of these, paired into five options (Similarity tab + Distance tab each, dark app look, star rings and suns unchanged), are on the Design canvas "EXO · Similarity and distance visuals" (https://claude.ai/artifact/5G1Z9eWRDNqMk1ZvgLKbT9): 1 match score + log ruler, 2 family words + when the light left, 3 bullseye + mini radar, 4 twin bars + Voyager time, 5 gauge + shaded distance chip.
Dec 4, 2026, Marcus's picks for the match list (current direction, not yet built):
- Group headings: Similarity = % range pill + words ("98–100% Nearly identical to Earth", 95–97% Very close, 90–94% Close); Distance = log ruler with a shaded band + words ("Nearby · within 50 ly"…); Sunlight = colored sun + Cooler / Similar / Hotter / Much hotter than Earth; Star = colored ring + Sun-like stars / Red dwarfs / Orange dwarfs / White-yellow stars.
- Rows, one detail each: Similarity "217 ly · 1.01× size · 1.01× weight"; Distance just "4.2 ly"; Sunlight "4.2 ly · ring + star type"; Star "4.2 ly · sun + 0.64× sunlight".
- Alternative being compared: every row shows all four details on two lines under the name (line 1: distance · size and weight; line 2: sun + sunlight · ring + star type), 48 px planet image.
Both drawn on the Design canvas as "Next round" rows (Round A and Round B, four tabs each).

### Explored, waiting on Marcus: Search tab (Dec 3, 2026)
Five rough wireframes so Search is more than a box and a list. Not decisions yet.
| Option | Idea | Layer | Reference |
| --- | --- | --- | --- |
| 1 Browse first | Before typing: recent planets as round pictures, a 2-column grid of category tiles with counts (Earth-size 508, Within 100 ly 511, Sun-like stars 2,546, Red dwarf stars 606, Hot Jupiters 742, Photographed 82), popular search chips | Proven | App Store and Apple Games search grids, Google Maps "search along route" tiles, foodpanda popular searches (Mobbin, iPhone) |
| 2 Type-ahead + name decoder | Scope chips (All, Planets, Star systems, Catalogs); results grouped by type, nearest first; a top card that explains a catalog name ("Kepler: found by NASA's Kepler space telescope, 2009–2018 · 2,741 planets · Show all on map") | Proven + standout (signature: name decoder) | AllTrails search scopes, Deezer grouped results (Mobbin, iPhone) |
| 3 Quick chips + filter rail | Removable filter chips under the search box; "Filters" opens a sheet with a left rail (Suggested, Size, Distance, Star, Found by, Catalog, Sort), presets, plain-English discovery methods with counts, and "Show 171 planets" | Proven | Google Maps result chips, Amazon filter sheet with left rail and "Show N results" (Mobbin, iPhone) |
| 4 Shelves | Sideways rows: Record holders (nearest, biggest, smallest), Famous worlds (51 Peg b, TRAPPIST-1 e), Planet families (41 stars with 5+ planets) | Standout (signature: record holders) | DoorDash "New arrivals" shelves, AllTrails guides, Roku grouped results (Mobbin, iPhone) |
| 5 Fill-in-the-blank sentence | "Show me [Earth-size] planets [within 1,000 ly] that circle a [Sun-like] star" with a big live count (31), example sentences, and an "Ask" box | Avant-garde (breaks the filter sheet on purpose) | Search that answers (Reddit Ask on Mobbin; Arc Search, ADA Interaction finalist 2024) |
Data notes: there is no discovery year in the data, so "New" or "Found this year" needs it added. The oldest star age in the data is 16.1 billion years (TOI-561), older than the universe, so an "Oldest star" record needs a check first. Counts use Earth-size = 0.8–1.25× Earth and Sun-like = 5,300–6,000 K; those cutoffs are not decided.

Search tab, round 2 (Dec 3, 2026): three variants of option 1, each placing Saved planets and the filter differently. Waiting on Marcus.
| Variant | Saved planets | Filter | Layer | Reference |
| --- | --- | --- | --- | --- |
| 1A | A Recent / Saved switch on the same row of round planet pictures | Filter button next to the search box | Proven | eBay Saved tabs, Pinterest "Recently saved" in search (Mobbin, iPhone) |
| 1B | Its own "Saved planets" shelf above Recent | Chips under the search box (Filters, Earth-size, Sun-like star, Distance) | Proven + standout | eBay saved shelves, Google Maps chips (Mobbin, iPhone) |
| 1C | Heart button with a count beside the search box, plus a "Your saved planets" tile first in Browse that shows them on the map | Filter button with a count; active filters show as removable chips | Standout | Google Maps place Save button (Mobbin, iPhone) |
Shared by all three: the filter sheet from option 3 gains a "Saved planets only" choice; a heart on the planet card and result rows saves a planet, with "Saved · Undo". Popular searches mix beginner phrases ("Closest to Earth", "Most like Earth", "Biggest planet") with names; phrases need to map to presets.

## Open questions
- [ ] Similar Planets: Marcus is developing option C. Should the center planet be drawn to scale, or always the same size? Where do Mass and Gravity go now that the trait buttons are removed?
- [ ] Should "similar" stay fixed at within 10%, or should people be able to change it?
- [ ] Keep the 3-card side-swipe for details, or switch to one scrolling page with jump chips?
- [ ] Which 3–4 filters show as chips by default, and which go under "More filters"?
- [ ] How should the planet picture be labeled, since almost all are artist's impressions?
- [ ] How does a tap pick a planet when many dots overlap on a phone screen?
- [ ] Which desktop prototype controls stay on phone (zoom buttons, depth tuning panel)?
- [ ] Similar Planets match list: which of the five layouts (or which mix)? Default sort: nearest to us, or closest match? Should rows mark planets whose weight was measured versus estimated?
- [ ] Search tab: which of 1A, 1B or 1C (or which mix)? Which ~12 planets are "Famous exoplanets"? Saved planets have no login, so they live on the phone only: is that OK? What exact cutoffs define "Earth-size" and "Sun-like"? Should Search and Planet Filter share the same filters?

## Session log
- Nov 24, 2026: First session. Wrote the brief from Marcus's description of the app and the README. Gave round 1 of written suggestions on structure, the map sheet, filters, details and comparison pages, and extra screens.
- Nov 28, 2026: Critiqued the Similar Planets tab (24 look-alike buttons, no counts per choice, link to the sliders hidden). Sketched three rough wireframes (A, B, C), waiting on Marcus to pick.
- Nov 30, 2026: Marcus took option C further: an iOS wireframe with a swipeable carousel (center planet large, neighbors smaller with only a quarter peeking in from each edge, no arrows), the planet name as a heading below it, the same "every exoplanet by size" strip at phone width, and a placeholder description under the strip. The Size / Mass / Gravity buttons were removed.
- Dec 1, 2026: Turned option A into three iPhone wireframes (A1 grouped list, A2 big planet and tiles, A3 orbit and overlap diagram), each with a placeholder description at the bottom. Waiting on Marcus to pick or mix.
- Dec 1, 2026: Turned option B (count grid) into three iPhone wireframes (B1 heat-map table, B2 bar list, B3 lineup with bubbles), each with a placeholder description. Waiting on Marcus.
- Dec 1, 2026: Refined the option C carousel wireframe: planets 35% bigger, side planets peek in 40% instead of 25%, the planet label now sits directly under its shaded band, twice the space under the title, and the "Show on map" button removed. Made a matched set of solar system planet images (same angle, light and size, transparent PNGs) in a plain and a cinematic version, built from Solar System Scope maps (CC BY 4.0, credit needed in the app).
- Dec 1, 2026 (evening): Full design review of the built prototype (map, sheet, Planet Filter, Similar Planets, planet card, motion). Found bugs: no legend for dot colors, empty map with no message when filters leave nothing in view, scale bar collides with the top-right buttons at 50% and 85% sheet heights, text characters standing in for icons, very busy tilted view. Gave prioritized suggestions across all three layers.
- Dec 3, 2026: Sketched five wireframes for listing each planet's matching exoplanets in Similar Planets (ranked list, map-linked list, twin cards, tappable chart, distance ruler with a tour). Waiting on Marcus to pick or mix.
- Dec 3, 2026: Five variants of the ranked match list (option 1), each with its own sort (nearest, most like Earth, sunlight, best measured, Sun-like star) and row style. Suggested mix: A's sort chips and distance, C's pills, D's weighed check mark. Waiting on Marcus.
- Dec 3, 2026: Five wireframes for the Search tab (browse grid, type-ahead with a catalog-name decoder, quick chips with a filter rail, shelves with record holders, fill-in-the-blank sentence). Waiting on Marcus.
- Dec 3, 2026: Marcus liked variants A and C. Made five more combining them (chips vs dropdowns, sunlight / distance / star groups, icon sizes 0 to 64 px). Waiting on Marcus.
- Dec 3, 2026: Wireframed Marcus's chosen combination for the match list (four buttons, variant 1 group bars, variant 2 rows, Similarity groups added). Next: Marcus to confirm before building it in the app.
- Dec 3, 2026: Redrew the match list as four tab wireframes (Similarity, Distance, Sunlight, Star) with no icon rim and a glyph system (dots, bars, colored suns, star rings, twin circles). Waiting on Marcus.
- Dec 3, 2026: Marcus picked Search option 1 (Browse first). Drew three variants (1A, 1B, 1C) that differ in where Saved planets and the filter go, plus the shared filter sheet and the heart on the planet card. Waiting on Marcus.
- Dec 3, 2026: Explored five similarity glyphs and five distance glyphs to replace the dots, twin circles and squares. Waiting on Marcus.
- Dec 3, 2026 (evening): Turned the similarity and distance glyph ideas into ten full phone wireframes on a Design canvas, five paired options. Waiting on Marcus.
- Dec 4, 2026: Marcus picked heading styles per tab (% ranges, ruler band, suns, rings) and simple row details. Drew one screen per tab with one detail per row, and one per tab with all four details per row, for comparison.
- Dec 4, 2026: Built the four tabs and Earth's 58-planet Similarity list into the app from the Figma Make file.
- Dec 5, 2026: Only the planet carousel changes planets now. Swiping sideways on the chart, text or list no longer does.
- Dec 5, 2026: Renamed the Similarity tab to Size, show size only (not weight), rows rearranged so every row fits on two lines, and removed the gray chip behind the group percentages. Grouping kept as is (10 / 17 / 31) at first; later changed to size only.
- Dec 5, 2026: Restyled the main tabs (Planet filter, Search, Similar planets) to match the Figma Make file: a white underline under the selected tab, gray text for the others, and sentence-case labels. Scrolling was left as it was.
- Dec 5, 2026: Built Earth's Distance tab: four distance groups with text-only headers (no ruler icons), same rows as Size, with the shaded chip behind the ly number.
- Dec 5, 2026: Switching the Size / Distance / Sunlight / Star tabs no longer moves the page up or down. The list area keeps at least its old height until you pick another planet.
- Dec 5, 2026: Built Earth's Sunlight tab: five sunlight groups with color-coded sun icons in the headers and rows, and the shaded chip behind the sunlight value.
- Dec 5, 2026: Built Earth's Star tab: four star-type groups with color-coded rings in the headers and rows, and the shaded chip behind the Sun's temp value. All four of Earth's tabs are now done.
- Dec 5, 2026: The sun and ring icons in every row now use the Sunlight and Star group colors on all four tabs, not just their own tabs.
- Dec 5, 2026: Reordered the Star tab groups from most to least like the Sun: Sun-like, White-yellow, Orange dwarfs, Red dwarfs.
- Dec 5, 2026: Reordered the list tabs to Size, Sunlight, Distance, Star.
- Dec 5, 2026: Inside each section, planets are now sorted by the tab's own value (the one in the chip): Size, closest to Earth's size first; Sunlight, least to most; Distance, nearest first; Star, closest to the Sun's temperature first. Ties go nearest first. Section order already followed the same rule.
- Dec 5, 2026: The Size tab now groups by size alone, using the rounded size shown in the chip (1.02× counts as 98%). Earth: 42 / 15 / 1. Weight still decides which planets make the list (within 10%).
- Dec 5, 2026: The badge now marks the planet closest to Earth's value on each tab: "Closest match" on Size, Sunlight and Star, "Closest to us" on Distance. Earth: TOI-2267 b (size), GJ 1002 b (sunlight, compared as a ratio), Proxima Cen b (distance), Kepler-1990 c (star). Ties go to the nearer planet.
- Dec 5, 2026: Turned on all four list tabs for Venus (31 planets) and Mars (1 planet), with the same layout, groups, sorting, icons and badges as Earth. Size headers name the picked planet; Sunlight was first compared to Earth, then changed (below).
- Dec 5, 2026: Sunlight now compares to the picked planet everywhere: the "× sunlight" numbers, the section headers ("Cooler than Venus", "Hotter than Venus"…), the sorting, the sun icon colors and the badge. Labels stay short ("0.06× sunlight"). Earth's list is unchanged.
- Dec 5, 2026: Turned on all four list tabs for Jupiter (21 planets) and Saturn (8 planets), same rules as Venus, Earth and Mars.
- Dec 5, 2026: Turned on all four list tabs for Uranus (118 planets) and Neptune (52 planets). Every planet but Mercury now has lists. Uranus's Star tab shows a fifth section, "Other or unknown stars", for one planet around a hot white A-type star (HD 56414 b).
- Dec 5, 2026: New feature (Earth's list only for now): tap a planet in the Similar planets list and the map zooms to it, like Mars's single match. The row turns gray with a white ring around its circle, and the planet gets the map's white selection ring. Tap the same row again to zoom back out to all matches. Scrolling the list never counts as a tap. The pick stays when switching list tabs and clears when picking another solar system planet.
- Dec 5, 2026: Tap-to-zoom now works in every planet's list (Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune). Mercury still has no list.
- Dec 5, 2026: Updated Exo_UX_WriteUp.md to match the app as built (map controls, starting view, main tabs, the Similar planets match list and tap-to-zoom), and noted the depth-fade problem and its proposed fix.
- Dec 5, 2026: First exoplanet thumbnails (test): Marcus's art for 5 of Earth's matches, shrunk to half size with their glow, shown in the list rows. The thumbnail circle is now 56 px (was 80 px) for every row; rows without art keep the gray circle.
- Dec 5, 2026: Added 10 more exoplanet thumbnails (15 of Earth's 58 now have art, the first 15 on its Size tab). New script scripts/exo_thumbs.py shrinks new art and updates the app's list.
- Dec 5, 2026: All 58 of Earth's matches now have thumbnail art (43 added; EPIC 206215704 b and EPIC 201833600 c redrawn without lava since their sunlight is unknown). The thumbnail script now rebuilds every image so updated art is picked up.
- Dec 6, 2026: Built a trial "Spotlight fade" (Display panel toggle, off by default) to replace the depth fade that made planets vanish: dots fade by their on-screen distance from the selected planet or the middle of the view. Sliders for solid zone (30%), fade edge (70%), faintest dot (15%), and dot size in the middle (150%) and at the edge (40%). With it on, framing keeps every shown planet inside the solid zone. Marcus will tune the numbers and pick defaults.
- Dec 7, 2026: Set Marcus's Spotlight fade defaults: solid zone 18%, fade edge 120%, faintest dot 0%, dot size 150% in the middle and 10% at the fade edge. The toggle itself is still off by default.
- Dec 7, 2026: Imported thumbnail art for Venus's 31 matches (plus Mars's one, Kepler-444 e). Venus, Earth and Mars now have art for every planet in their lists: 90 thumbnails in all.
- Dec 7, 2026: Imported thumbnail art for Jupiter's 21 matches (111 thumbnails in all). Saturn, Uranus and Neptune still to come.
- Dec 7, 2026: Extracted the planet name badge from Marcus's Figma Make file (Search tab) into web/components/planet-badge.html: styles plus a planetBadge(name, image, onClose) builder, with colors measured from his 4x export. Not placed in the map yet; Marcus will say how to use it.
- Dec 7, 2026: Tapping a planet (on the map or in a Similar planets list) now shows the planet name badge just left of its dot, following it at a fixed screen size. Tapping the picture or name opens the current planet card (stand-in for the new detail page); × closes the badge and clears the selection. Planets without art use the blue stand-in from the Figma file.
- Dec 7, 2026: Spotlight fade is now on by default. Fixed a bug where tapping a second planet on the map closed its badge at once (the tap's follow-up click landed on the new badge's ×); selecting another planet now moves the badge to it.
- Dec 7, 2026: Spotlight fade no longer jumps to a tapped planet (that shifted focus without the view moving). It always stays on the middle of the open map area; the selected planet alone is kept solid wherever it is.
- Dec 7, 2026: Saved a restore point: branch `stable-2026-12-07` (commit ec6b186), with the Similar planets lists, thumbnails, name badge and spotlight fade all working.
- Dec 7, 2026: Picking a planet in Similar planets zoomed out too far (framing fit the matches inside the 18% solid zone). Framing now uses its own setting, "Frame planets within" (default 50%), a slider in the Display panel. Earth, Mars and Jupiter's matches now fill about 2.8× more of the screen.
- Dec 8, 2026: Cut the Similar planets carousel peek from 14% to 10% of the screen width per side (gap between planets 19% → 22.75%; planet size unchanged).
- Dec 8, 2026: Added a fourth color to the Planet gradient: "Gradient start (far left)", #4D8DFF at 0.3× Earth (at the Sun in distance mode), with its own marker and color fields. Marcus will tune it live.
- Dec 8, 2026: Added Marcus's Saturn art (Saturn_Tilt_04) to the Similar planets carousel. Its ball is sized to the same circle as the other planets (top and bottom aligned); the rings hang outside it. Spacing and neighbor peek unchanged.
- Dec 8, 2026: Fixed the carousel scrolling up and down after Saturn was added (its picture box reached past the carousel's height). Saturn's picture is now cropped to its visible area, and the carousel is locked to sideways scrolling.
- Dec 8, 2026: Drew Saturn 10% smaller in the carousel (its ball is now 90% of the other planets' circle), shrunk around its own center. Slots, spacing and neighbor peek unchanged.
- Dec 9, 2026: Wireframed 3 new Search page layouts on the "EXO · Similarity and distance visuals" canvas (Search 2A Best bets first, 2B Ladder to another Earth, 2C Shelves and lists). All keep the search box, filter button, Recent and Your saved planets; the heart button and Popular searches are gone. New Earth-like browse categories: Goldilocks zone (284), Rocky worlds (1,195), Earth-like orbits (115), Within 50 light-years (222), plus a "31 rocky planets in the Goldilocks zone" shortcut. Assumes Goldilocks = 0.35–1.75× Earth's sunlight and rocky = up to 1.6× Earth's size. Not chosen yet.
- Dec 9, 2026: iPad and iPad mini in landscape: the bottom sheet is now iPhone-wide (393 px) and docked on the right edge. The map frames, centers and fades planets in the area left of it, and the scale bar and planet card move left of the sheet (the Display button stays in the top-right corner, above the sheet). Portrait iPads, phones and computers are unchanged. Add ?ipad to the address to try it on a computer.
- Dec 11, 2026: Built the Search tab from Marcus's Figma Make "Search_Tab" design: search box (finds planets by name or star system, shows up to 8 matches, tap to zoom), filter button (no action yet, badge hidden), Recent avatar row (last 4 planets selected anywhere, remembered between visits, Clear), and 8 Browse tiles with live counts (no action yet; saved planets and Famous keep placeholder numbers).
- Dec 11, 2026: Recent now starts with 4 planets from Earth's Similar planets list that have pictures (Proxima Cen b, YZ Cet d, Teegarden's Star c, TRAPPIST-1 f). Earlier visitors' saved recents were reset so everyone sees the new start.
- Dec 11, 2026: Added "Earth-like" to Color planets by in the Display panel: a score where 0 is Earth, smaller/cooler planets left of Earth on the gradient and bigger/hotter right. Temperature (from starlight) counts twice as much as size.
- Dec 11, 2026: Search box has its own clear (×) button (shows on iOS too). Recent now only updates when the Search tab is opened, not while it's showing.
- Dec 11, 2026: Recent only holds planets with their own picture (the Similar planets ones), so it never shows a blank circle.
- Dec 11, 2026: iPad landscape: the Display button now stays in the top-right corner (above the side sheet) instead of moving left of it.
- Dec 11, 2026: Planets that share a star are drawn as rings around one another (closest to the star in the middle, at most 2× a dot, Dots style only). The name badge lists all of the star's planets, closest first; tap a row to select it. Fixes HD 93351 b being hidden under HD 93351 c.
- Dec 11, 2026: Ring stacks now show at most 3 dots per star (middle + 2 rings); the rest of a star's planets appear only in its tap list.
- Dec 11, 2026: Ring stacks now draw 2 dots per star (middle + 1 ring, 1.5× a dot); a star's other planets appear only in its tap list.
- Dec 14, 2026: Wireframed 3 planet-detail layouts (3 swipeable pages each: planet, vs Earth, orbit) on the "EXO · Similarity and distance visuals" canvas, using TRAPPIST-1 e: A safe (title bar, tabs, picture, grouped list and comparison table), B elegant (full-bleed picture, story-style progress bar, headline, stat tiles, bars with an Earth marker, one shared Goldilocks diagram), C avant-garde ("stand on it" sky view, Earth's outline laid over the planet, orbits unrolled onto one true-distance ruler). Not chosen yet. Data gap: orbit length (year) isn't in the app's data.
- Dec 16, 2026: Built the Planet details sheet from the Figma Make version: tapping a planet's name in its badge swaps the explorer for 3 swipeable pages (planet, next to Earth, orbit) in the same sheet with the same 15/50/85% heights; × or Escape returns to the explorer. All values come from each planet's data. Added 256 px planet pictures.
- Dec 16, 2026: Fixed: at 50% the Planet details pages couldn't scroll to their last rows (part of the sheet sits below the screen); each page now has end space as tall as the hidden part.
- Dec 16, 2026: Planet details pages keep your place: swiping lands at the same scroll height on the next page.
- Dec 16, 2026: Planet details pages no longer show a scroll bar (it appeared as a thin line beside the next page while swiping).
- Dec 16, 2026: Planet details: the top area now uses the page's background, and every page you swipe to starts at its top (replaces keeping the same scroll height).
- Dec 16, 2026: Planet details: one floating page marker for all 3 pages (stays put under the picture while pages slide and scroll beneath it), instead of a marker on each page.
- Dec 16, 2026: Planet details page marker moved to the bottom of the visible sheet (12 px above the screen edge at every height); pages end with extra space so their last line clears it.
- Dec 16, 2026: Planet details page marker is now an edge-to-edge strip with no gap to the bottom of the screen.
- Dec 17, 2026: Planet details page marker is now 3 white dots, placed at the same height as "Search" in the explorer's tabs (shows at the lowest sheet height too).
- Dec 17, 2026: Planet details dots now stay at the bottom of the visible sheet while scrolling (same distance up as Search at the lowest height).
- Dec 17, 2026: Planet details sheet only closes with its × (or Escape); tapping the map no longer closes it.
- Dec 17, 2026: Planet details: "Compared to Earth" (was "with"); page 1's top line puts the kind of planet on the left and the distance on the right.
- Dec 17, 2026: Planet details page 1: distance on the top line reads "635 ly away".
- Dec 17, 2026: Red-lined all 6 sheet pages (3 explorer tabs, 3 planet details pages) on the "EXO · Similarity and distance visuals" canvas with a comparison board. Findings: section headings use 3 different sizes, page titles only on some pages, one off-ramp line height (14/24), weight 500 only in the explorer, explorer spacing off the 4 px grid (2, 5, 14, 10), row padding 20 vs 16. Side margins (16) and body text (14/20) already match.
- Dec 18, 2026: Page 3 of Planet details now draws orbits and Goldilocks zones at true size. Earth's side never changes; small systems zoom in with a magnifier, big ones shrink. Zone color is the Similar planets graph blue.
- Dec 18, 2026: Page 3 works out the star's brightness from its size and temperature (fixes wrong zone sizes such as TOI-5893 b). Orbit captions can no longer be text-selected by a long press.
- Dec 18, 2026: Page 3 true-size drawings now show Earth's orbit as a dashed ring on the planet's side.
- Dec 18, 2026: Page 3 dashed Earth rings now have two connecting lines to Earth's orbit, like the zoomed-in view.
- Dec 18, 2026: Details pages' picture divider now inset and colored like the other dividers.
- Dec 19, 2026: Page 3 connecting lines now meet the top and bottom of each orbit.
- Dec 20, 2026: Page 3 orbit drawing planet dots 2 px wider (12 px).
- Dec 22, 2026: Added a save (heart) button to Planet details, bottom-right of the picture area on all 3 pages; the Search tab's saved tile shows the real count.
- Dec 22, 2026: Moved the save (heart) button directly below the close ×.
- Dec 22, 2026: Moved the save (heart) button into the header, left of the close ×.
- Dec 22, 2026: Page 3 star is now a yellow halo disc; closest orbit raised to 14 px.
- Dec 26, 2026: Undid the change above at Marcus's request: Similar planets list rows zoom the map again (second tap zooms back out) and don't open the details sheet.
- Dec 28, 2026: Added an ⓘ detail button to Similar planets rows; it opens Planet details, while the row tap still zooms the map.
- Dec 28, 2026: The live app also has a glow and light-rays option (Display panel, added by another session on Dec 26) that isn't in git yet; merged it with the ⓘ change on the live page.
- Dec 28, 2026: Doubled the Similar planets ⓘ to 40 px.
- Dec 28, 2026: Shrank the Similar planets ⓘ by a third, to 27 px.
- Dec 28, 2026: Similar planets ⓘ now matches the description text's gray.
- Dec 28, 2026: Checkpoint before tilt shift: git now matches the live app, including the glow and light rays option, random planet pictures and the 3D effect files. Tagged before-tilt-shift for an easy roll back.
- Dec 28, 2026: Added tilt shift (Display panel, own on/off). To roll back, revert this commit or go back to checkpoint 0492583.
- Dec 29, 2026: Checkpoint before the new camera-style depth of field. To roll back, go back to this commit (the one titled "Checkpoint: before the new depth of field").
- Dec 29, 2026: Depth of field redone as a camera blur (whole map, focus at the middle of the visible map). To roll back, go back to checkpoint 8ec1946.
- Dec 29, 2026: Page 3 now estimates the Goldilocks zone from the star's temperature for the 17 planets with no star size or starlight, with a sentence saying so.
- Dec 29, 2026: Merged another session's live change (tilt shift's color boost is now its own Color boost setting in the Display panel) into git with the estimated-zone change.
- Dec 29, 2026: Similar planets ⓘ centered between the text column and the screen edge (24 px each side).
- Dec 29, 2026: Merged another session's live changes (Color boost on by default at 20%; sliders reset when moving to Planet filter or Search) into git with the ⓘ centering.
- Dec 29, 2026: Similar planets ⓘ placed 14 px from the text column, 34 px from the screen edge.
- Dec 29, 2026: Similar planets ⓘ placed 10 px from the text column, 38 px from the screen edge.
- Dec 29, 2026: Merged another session's live change (the ⓘ's circle drawn at 1.25 px and its stem at about 2 px) with the 10 px / 38 px placement.
- Dec 29, 2026: Similar planets ⓘ moved back to 14 px / 34 px.
- Dec 29, 2026: Added a "Goldilocks Zone" label with a blue line pointing into Earth's zone on page 3's orbit drawing.
- Dec 29, 2026: Shortened the Goldilocks Zone line by 4 px inside Earth's zone.
- Dec 29, 2026: Updated the "Details · Its orbit" red-line on the design canvas with the current page (true-size drawing, yellow stars, captions, Goldilocks Zone label, heart button) and refreshed the comparison board's numbers.
- Dec 29, 2026: Saved the six red-lined sheet pages as web page files for importing into Figma with html.to.design.
- Dec 30, 2026: Top-aligned the details page title ("The planet · 1 of 3") with the heart and × buttons, so it sits 33 px below the top of the sheet, the same as "Exoplanets of the Milky Way".
- Dec 30, 2026: Moved the orbit drawing's key (Orbit / Goldilocks zone) from the text below the drawing into the header on page 3, right under "Its orbit · 3 of 3", as a subtitle.
- Dec 30, 2026: Removed the "Goldilocks Zone" label and its blue line above Earth's drawing on page 3 (the key in the header now explains the blue zone).
- Dec 30, 2026: Added the subtitle "Planets to Scale" under "Next to Earth · 2 of 3" on page 2, matching page 3's key.
- Dec 30, 2026: Closing planet details with × now keeps the sheet at the height the details sheet was at (lowest, middle or highest), instead of going back to the Explorer's earlier height.
- Dec 30, 2026: The planet details sheet's lowest height now matches the Explorer sheet's lowest height exactly (before, it sat 2 px lower).
- Dec 30, 2026: Moved the planet details page dots 10 px lower (they no longer line up with "Search" in the Explorer).
- Jan 1, 2027: The fourth stat tile on page 1 now shows the star's temperature as a ratio to the Sun's (for example "0.44×" over "Sun’s temperature"), matching the other three tiles. The Kelvin value stays in the star facts below.
- Jan 1, 2027 (trial, checkpoint 5c0060b to roll back): Planet details titles now scroll with each page; only the heart and × stay fixed top-right, and content scrolls under them and under the grab handle.
- Jan 1, 2027: Rolled back the scrolling-titles trial to checkpoint 5c0060b. The details header (title, heart and ×) stays fixed again. Not chosen: titles scrolling with the page.
- Jan 1, 2027 (trial, roll back to checkpoint 5c0060b / commit a801536 if not kept): On pages 2 and 3, the subtitle ("Planets to Scale" / the Orbit key) slides up behind the title as the page scrolls; the title has a solid black background. The header itself stays fixed.
- Jan 1, 2027: Kept the sliding subtitles. Renamed page 2's subtitle to "Planets drawn to scale" and page 3's title to "Comparing orbits · 3 of 3".
- Jan 1, 2027: Page 2 subtitle changed back to "Planets to scale".
- Jan 1, 2027: Page 3 fact label "Star in the sky" renamed to "Star size in its sky" (the star's width as seen from the planet, compared to the Sun seen from Earth). Explored but not chosen: naming the planet in the label, a sentence-style value, "Its sun vs our Sun", "Standing on …", and a full-Moons comparison.
- Jan 1, 2027: "Star size in its sky" value now reads "…× larger than the Sun" (was "wider").
- Jan 1, 2027: Similar planets size & mass chart relabeled (option C, "Plain corners", plus inside labels): title "Where {planet} sits among every exoplanet", a row above pointing at the corners ("↙ small & light" / "big & heavy ↗"), and "↑ heavier" top-left and "bigger →" bottom-right inside the chart. Explored but not chosen: A (textbook axes: Mass up the side, Size along the bottom) and B ("Each dot is one known exoplanet" with a three-item key).
- Jan 1, 2027: Removed the "↙ small & light" / "big & heavy ↗" row above the Similar planets chart. The chart keeps its planet-named title and "↑ heavier" / "bigger →" inside.
