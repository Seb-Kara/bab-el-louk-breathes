# Lessons: setup, pleats, ties

## Setup

> **Takeaway:** a few arches, repeated along the hall, make every module.

![One frame with its two arches, copied along the hall, then one module picked out](setup-frames.gif)

[`setup.gh`](setup.gh) · **In:** the guide arches of one frame. **Does:** copies them along the hall and pairs each frame with the next. **Out:** fixed edges, free edges and spines. **Try:** `Frames`, `Frame spacing`.

## Pleats

> **Takeaway:** cut a surface into horizontal levels and push every second one out: it becomes a fold.

![Pleat depth going from 0 to 0.30 m on a plain skin, with a section, then the same on a spiral skin](pleats-depth.gif)

[`pleats.gh`](pleats.gh) · **In:** the skins. **Does:** contours each one every 0.18 m and moves every second level along the surface normal, so there is one fold every two levels (0.36 m). **Out:** pleated skins. **Try:** `Pleat depth`, `Pleat level spacing`.

## Ties

> **Takeaway:** two lists of points with the same count, joined in order, make the whole tie net.

![The guide arch is bent by the spiral, both lines are divided into points, and the points are joined](ties-count.gif)

The animation shows one tall module.

[`ties.gh`](ties.gh) · **In:** turned edges, ribs and fixed edges. **Does:** tall skins tie from the rib to the spiral edge; low skins tie from pleat levels to the outer column, skipping ties under 0.3 m. **Out:** 846 ties per row. **Try:** `Tall ties per edge`, `Low tie levels`.
