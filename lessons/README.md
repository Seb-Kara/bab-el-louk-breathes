# Lessons

The definition in small parts. Each lesson has one takeaway, a GIF recorded from the file and a small `.gh` with sample geometry inside, so it runs without the Rhino model. The full definition is in [`../grasshopper`](../grasshopper).

| Lesson | Takeaway | File |
|---|---|---|
| 1 · [Setup](setup-pleats-ties/README.md#setup) | A few arches, repeated, make every module. | `setup.gh` |
| 2 · [Easing and spirals](skins/README.md) | Turn a point, pull it in, and let a curve say how much. | `skins.gh` |
| 3 · [Gills](gills/README.md) | One strip per step along an arch. | `gills-1-top.gh`, `gills-2-stair.gh` |
| 4 · [Pleats and ties](setup-pleats-ties/README.md#pleats) | Fold the skin level by level, then tie it back. | `pleats.gh`, `ties.gh` |
| 5 · [Sun study](sun/README.md) | Look toward the sun; if the cover is in the way, it is shade. | `sun.gh` |

Made with Rhino 8 and native Grasshopper components, plus two small Python blocks for the easing curve list, which use the [`easing-functions`](https://pypi.org/project/easing-functions/) package (Rhino 8 downloads it the first time).
