# Lesson: gills

> **Takeaway:** one strip per step along an arch. A few simple rules (how often, how long, how tilted) give the whole texture.

Both files are cut from the full definition and give the same geometry for one row of the hall. Sample arches are saved inside, so they run without the Rhino model.

## 1 · Top gills · [`gills-1-top.gh`](gills-1-top.gh)

### Spacing

> **Takeaway:** spacing alone takes the arch from separate ribs to a dense surface.

![Gill spacing from 0.60 m to 0.18 m](gills-spacing.gif)

### Rotation

> **Takeaway:** each slat rotates from flat on the arch at the crown to horizontal at the foot, so the arch goes from closed to open.

![Section through one bay as the tilt goes from closed to the design](gills-rotation.gif)

Drawn as a section, with the spacing opened to 0.5 m so each slat can be read. The `LESSON tilt` slider was added to this file for teaching; at 1 it gives your design.

### Long and short

> **Takeaway:** how often a full-length slat appears sets the rhythm. The others are 25 to 75 % long.

![Every slat full, then every 2nd, 3rd, 4th, 6th and 8th](gills-long-short.gif)

### One bay, crown to foot

![Gills appearing on one bay from crown to foot](gills-one-bay.gif)

- **In:** nine arches.
- **Does:**
  1. Divides each arch every 0.18 m.
  2. Makes every Nth gill full length (`Gill N per bay`) and the others 25 to 75 %, growing to full near the seam.
  3. Tilts each strip with a smoothstep curve and pushes its lower edge up to 0.28 m into the hall.
- **Out:** 1,080 ruled strips.
- **Try:** `Gill spacing`, `Gill length`, `Gill push at the seam`, `Gill N per bay`.

## 2 · Stair gills · [`gills-2-stair.gh`](gills-2-stair.gh)

### Turn

> **Takeaway:** turning flat slats around one vertical line makes a twisted surface.

![Stair turn from 0 to 135 degrees](stair-turn.gif)

The first bay stays flat: the definition leaves slats unturned where they would hit the short side.

### Easing curve

> **Takeaway:** the turn stays at 135 degrees. Only *how fast it gets there* changes, and the shape changes completely.

![Ten easing curves applied to the stair, each with its graph](stair-easing.gif)

- **In:** a vertical line under each arch, up to 8.12 m, divided every 0.18 m.
- **Does:** places a 0.28 m slat at each step and turns it around the line, following a curve.
- **Out:** 405 slats.
- **Try:** `Stair turn per frame (deg)`, `Stair rise`, `Seam height`, and the `STAIR TURN curve` list. `graph (as built)` is the design.

The curve list uses the [`easing-functions`](https://pypi.org/project/easing-functions/) Python package. Rhino 8 downloads it the first time you open the file.

Opened and checked in Rhino 8.
