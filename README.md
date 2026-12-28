# Bab El-Louk breathes

A new textile cover for a 1912 market hall in Cairo, generated in Grasshopper from the arches of the existing steel structure.

Sebastian Karagozlu · Complex Forming final, IAAC 2026–2027 · Faculty: Hesham Shawqy · Assistant: Angeliki Maragakis

![Main hall seen from above](images/01-main-hall.jpg)
*Illustrated view made with Rendair (AI) from a Rhino capture of the model.*

- **Problem:** the roof of Bab El-Louk market is in decay; the walls, end glass and steel are worth keeping.
- **Proposal:** replace the roof with pleated textile **skins** and bronze **gills** that filter light and become stairs.
- **Result:** one definition generates 97 skin surfaces, 2,985 gill elements and 1,692 ties. A ray-traced sun study informed the values: direct sun reaches 1.7 % of the walkway in summer and 7.5 % in winter.

**How each part works:** [short animated lessons](lessons/README.md), one per part, each with a small Grasshopper file, plus [the curves and rules](lessons/curves.md) on one page.

![The concept: guides, gills, skins, ties and the assembled module](images/03-concept.jpg)

## How it is built

The guide arches of the existing structure drive the whole model. The animation shows the build in six steps.

![Build sequence: vaults, low skins, tall skins, top gills, stair gills, ties](images/form-finding.gif)

The logic splits into skins and gills, which meet again in the pleats and ties.

![Computational logic](images/04-logic.png)

The Grasshopper definition is grouped the same way. Each part below has its own piece of the canvas.

![The whole definition](images/07-definition.png)

**Parts:** [1 · Setup](#1--setup) · [2 · Skins](#2--skins) · [3 · Gills](#3--gills) · [4 · Pleats and ties](#4--pleats-and-ties) · [5 · Output and sun](#5--output-and-sun)

---

## 1 · Setup

**In:** guide arches of the existing structure, from the Rhino model.
**Does:** copies them to the 10 steel frames.
**Out:** the arches, free edges and ribs that the skins and gills are built from.

<img src="images/step-vaults.png" width="520" alt="The existing steel frames and arches">

![Setup group](images/def-1-setup.png)

## 2 · Skins

**In:** one fixed edge, one free edge and the centre arch of each module.
**Does:** turns the free edge around the centre arch, up to half a turn, while its radius shrinks to that arch. Sine easing controls how fast it moves.
**Out:** tall and low skin surfaces.

<img src="images/skin-module.gif" width="420" alt="One skin module opening as its free edge spirals">

[Full board: the four variables and their ranges](images/skin.gif)

![Skin group](images/def-2-skins.png)

## 3 · Gills

**In:** the tall arches.
**Does:** places a gill every 0.18 m along the arch: closed at the flat crown, horizontal where the arch is steep, long or short in a rhythm. Below 8.12 m each one turns a little further around the post, up to 135°.
**Out:** top gills and stair slats.

<img src="images/gills-module.gif" width="380" alt="Gills along one arch and the stair seen from above"> <img src="images/stair-gills.gif" width="420" alt="One stair frame turning from 0 to 135 degrees">

[Full board: turn, slice and tilt, long and short](images/gills.gif)

![Gill groups](images/def-3-gills.png)

## 4 · Pleats and ties

**In:** the skin surfaces.
**Does:** cuts each skin at levels every 0.18 m and pushes every second one out 0.10 m, so there is a fold every 0.36 m. Then it runs ties from the folds to the structure.
**Out:** pleated skins and ties, which also shape the stalls.

<img src="images/step-ties.png" width="520" alt="Pleated skins held by ties">

![Pleats and ties group](images/def-4-pleats-ties.png)

## 5 · Output and sun

**In:** skins, gills and ties.
**Does:** mirrors them to the other row and, with the sun study switched on, traces rays from the floor to the winter sun.
**Out:** the full hall and the light values used to tune the gills.

![Sun study](images/08-sun-study.jpg)

![Output and sun groups](images/def-5-output-sun.png)

---

## Design iterations

Six steps from the first opening spiral to the chosen rule (F12n), then three variations generated from it.

![Iterations in plan, elevation and section](images/iterations.gif)

## Drawings

![Long and cross sections](images/09-sections.jpg)

![Rhino model: skins and gills on the existing steel](images/02-rhino-model.jpg)

## The Grasshopper file

[`grasshopper/bab-el-louk-breathes.gh`](grasshopper/bab-el-louk-breathes.gh): Rhino 8, native Grasshopper components only.

The south short side was modelled by hand and is kept apart in its own group. The guide geometry is saved inside the file, so it opens and runs in Rhino 8 without the Rhino model, which is not included because of its size.

[`bab-el-louk-breathes-easing.gh`](grasshopper/bab-el-louk-breathes-easing.gh) is the same definition with a list for swapping the easing curves. The [lessons](lessons/README.md) break it into small files, each with an animation.

## Tools

Rhino 8 and Grasshopper for the design. Rendair for the illustrated view. Claude Code to help tidy the definition and produce presentation material.

Full project story: [blog.iaac.net/el-louk-breathes](https://blog.iaac.net/el-louk-breathes/)
