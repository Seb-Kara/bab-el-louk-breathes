# Curves and rules

> **Takeaway:** every curve takes a position `t` from 0 to 1 and returns `e` from 0 to 1. Its shape decides where along the part the change happens.

New to easing functions? [This animation shows what one does](skins/README.md#what-is-an-easing-function).

![Nine curves with their formulas: the three used in the design and the six others in the lists](curves.png)

## Which curve drives what

| Part | Curve in the design | `t` | `e` sets | Swap it with |
|---|---|---|---|---|
| [Spiral](skins/README.md) | Sine graph | height, from `Start height` down to the foot | angle and radius | `SKIN TURN + RADIUS curve` |
| [Gill tilt](gills/README.md) | smoothstep graph | height, crown to foot of the top gills | how open each slat is | `GILL TILT curve` |
| [Short slats](gills/README.md) | smoothstep graph | height, crown to foot of the top gills | how far a short slat has grown | `SHORT GILL FADE curve` |
| [Stair](gills/README.md) | Bézier graph | height, top to floor | share of the turn | `STAIR TURN curve` |

`LinearInOut` to `ExponentialEaseInOut` come from the [`easing-functions`](https://pypi.org/project/easing-functions/) package; `SineEaseInOut` in the lists is the same curve as the Sine graph. The formulas match the values the lesson files compute.

## The rules

**Which slats are long.** `N` is the bay's value in `Gill N per bay`.

```
every Nth slat:  length = Gill length
all others:      length = Gill length × (s + (1 − s) × e)
                 s = a random share from 25 to 75 %
```

**How a top gill opens.** The slat hangs from one point on the arch, the hinge. This places its lower edge.

```
lower edge = hinge
           + along the arch × Gill spacing × (1 − e)
           + into the hall  × Gill push    × e
```

At `e = 0` the lower edge reaches the next hinge, so the strips tile the arch and it is closed. At `e = 1` it sticks out horizontally, 0.28 m into the hall.

**Stair.** Each slat turns around one vertical line, which makes a helicoid with an easing curve:

```
θ = 135° × e
x = r cos θ     y = r sin θ     z = 8.12 × (1 − t)
```

`r` runs along the slat, out from the pole. With `e = t` this is a true helicoid.

**Spiral.** See [the formula](skins/README.md).

**Pleats.** A level every 0.18 m; every second level moves 0.10 m along the surface normal, giving a fold every 0.36 m.

**Sun.** From each floor point, a ray toward the sun. If it hits the cover the point is in shade.

```
floor in direct sun = points whose ray is clear / all 3456 points
```
