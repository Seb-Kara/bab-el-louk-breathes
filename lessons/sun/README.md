# Lesson: sun study (ray tracing)

> **Takeaway:** from each point on the floor, look toward the sun. If the cover is in the way, the point is in shade.

![Sun and shade on the floor at four winter hours](sun-hours.gif)

[`sun.gh`](sun.gh)

- **In:** 3,456 points on the floor, the cover as one mesh, and four sun directions (21 December, 9, 11, 13 and 15 h).
- **Does:** one ray per point per hour, checked for blocking (Grasshopper `Occlusion`).
- **Out:** the share of the floor in direct sun: 37.8 %.
- **Try:** change a sun direction, or swap in your own cover mesh.

**Not the same figure as on the project page.** The page's 7.5 % comes from a separate study of the walkway only, with the hall walls and steel also blocking the sun. This file measures the whole floor rectangle, which extends past the cover, with just the textile cover. The sample cover is meshed coarsely to keep the file small; the result is unchanged.
