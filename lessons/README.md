# Lessons

The definition in small parts. Each lesson has one takeaway, animations drawn from the geometry the file computes, and a small `.gh` with sample geometry inside, so it runs without the Rhino model. In each animation, the controls at the top carry the names used in the `.gh` file: orange is what moves, grey is held. The full definition is in [`../grasshopper`](../grasshopper).

| Lesson | Takeaway | File |
|---|---|---|
| 1 · [Setup](setup-pleats-ties/README.md#setup) | A few arches, repeated, make every module. | `setup.gh` |
| 2 · [Easing and spirals](skins/README.md) | Turn a point, pull it in, and let a curve say how much. | `skins.gh` |
| 3 · [Gills](gills/README.md) | One strip per step along an arch. | `gills-1-top.gh`, `gills-2-stair.gh` |
| 4 · [Pleats and ties](setup-pleats-ties/README.md#pleats) | Fold the skin level by level, then tie it back. | `pleats.gh`, `ties.gh` |
| 5 · [Sun study](sun/README.md) | Look toward the sun; if the cover is in the way, it is shade. | `sun.gh` |

New to easing functions? Start with [what one is](skins/README.md#what-is-an-easing-function). Every formula on one page: [curves and rules](curves.md).

Made with Rhino 8 and native Grasshopper components, plus small Python blocks for the easing curve lists, which use the [`easing-functions`](https://pypi.org/project/easing-functions/) package (Rhino 8 downloads it the first time).
