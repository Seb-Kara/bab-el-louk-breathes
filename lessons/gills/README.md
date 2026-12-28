# Lesson: gills

> **Takeaway:** one strip per step along an arch. A few simple rules (how often, how long, how tilted) give the whole texture.

Both files are cut from the full definition and give the same geometry for one row of the hall. Sample arches are saved inside, so they run without the Rhino model. Each animation changes **one** thing and shows one arch.

The formulas behind the lengths, the tilt and the stair are in [curves and rules](../curves.md).

## Top gills · [`gills-1-top.gh`](gills-1-top.gh)

### From one surface to gills

> **Takeaway:** the arch pushed along the hall is one surface. Cut it into strips, shorten most of them, and swing each lower edge out.

![The surface is cut into strips, some are shortened, and their lower edges open](gills-made.gif)

**Try:** the `LESSON tilt` slider.

### 1 · How many slats

> **Takeaway:** spacing alone takes the arch from separate ribs to a dense surface.

![Slat spacing from 0.60 m to 0.18 m, with the arch unrolled and an axon](gills-spacing.gif)

**Try:** `Gill spacing`.

### 2 · Which slats are full length

> **Takeaway:** how often a full-length slat appears sets the rhythm.

![Every slat full, then every 2nd, 3rd, 4th, 6th and 8th](gills-long-short.gif)

**Try:** `Gill N per bay`.

### 3 · The curve for the short slats

> **Takeaway:** near the seam the short slats grow to full length. A curve says where that happens.

![Different curves for how the short slats grow, with the arch unrolled and an axon](gills-fade-curve.gif)

**Try:** the `SHORT GILL FADE curve` list.

### 4 · The curve for the tilt

> **Takeaway:** each slat goes from flat on the arch (closed) to horizontal (open). The curve decides where the arch opens.

![Different curves for the tilt, front view and axon](gills-tilt-curve.gif)

**Try:** the `GILL TILT curve` list, or the `LESSON tilt` slider (at 1 it is the design).

- **In:** nine arches.
- **Does:**
  1. Divides each arch every 0.18 m.
  2. Makes every Nth slat full length and the others 25 to 75 %, growing to full near the seam.
  3. Tilts each strip and pushes its lower edge up to 0.28 m into the hall.
- **Out:** 1,080 ruled strips.

## Stair gills · [`gills-2-stair.gh`](gills-2-stair.gh)

### How the helicoid works

> **Takeaway:** one slat, copied down a vertical line, each copy turned a bit more than the one above. The outer ends draw a helix; the slats between it and the line are the helicoid.

![One slat copied down a line, turned more at each step, then eased with a curve](stair-helicoid.gif)

### 5 · How far it turns

> **Takeaway:** turning flat slats around one vertical line makes a helicoid: `θ = turn × e`, `x = r cos θ`, `y = r sin θ`, `z = height × (1 − t)`. With `e = t` it is a true helicoid; the Bézier graph starts it straighter.

![Stair turn from 0 to 135 degrees, compared with a true helicoid, below the top gills](stair-turn.gif)

**Try:** `Stair turn per frame (deg)`.

### 6 · The curve

> **Takeaway:** the turn stays at 135 degrees. Only *how fast it gets there* changes, and the shape changes completely.

![Easing curves applied to the stair, plan, axon and graph](stair-easing.gif)

**Try:** the `STAIR TURN curve` list.

- **In:** a vertical line under each arch, up to 8.12 m, divided every 0.18 m.
- **Does:** places a 0.28 m slat at each step and turns it around the line, following a curve.
- **Out:** 405 slats. The bay at the east end stays flat on purpose, because turned slats would hit the short side there; the animations show a middle bay.

`graph (as built)` in each list is the design. The lists use the [`easing-functions`](https://pypi.org/project/easing-functions/) Python package, which Rhino 8 downloads the first time you open a file.
