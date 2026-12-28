# Lesson: easing and spirals

File: [`skins.gh`](skins.gh). It gives the same 18 skins as the full definition. The sample fixed edges, free edges and spines are saved inside.

- **In:** a fixed edge, a free edge (the next frame's arch) and a spine halfway between them.
- **Does:** turns each point of the free edge around the spine, pulls it toward the spine, and applies a "share" of that move.
- **Out:** a ruled skin between the turned edge and the fixed edge.

At each height `t` along the edge (0 at the top, 1 at the foot):

```
u = (t − start) / (1 − start), never below 0
e = curve(u)
angle  = e × turn
radius = 1 − e × (1 − foot radius)
point  = spine + rotate(free − spine, angle) × radius
edge   = free + share × (point − free)
```

`start` is the `Start height` panel: 0.5 on the tall skins, 0.63 on the low ones. Above it `u` stays 0, so the edge does not move. That is the flat part of the graph.

Each animation changes one of these; the line it changes is highlighted. The curves are written out in [curves and rules](../curves.md).

## What is an easing function

> **Takeaway:** an easing function takes an even count, `t` from 0 to 1, and returns an uneven one, `e`. Same start and same end, different pace in between. `value = start + e × (end − start)`.

![A curve turning even steps into uneven ones, and all 18 skin edges following it](easing-explained.gif)

Used this way, **one curve drives many parts at once**: here it sets the pace for all 18 skin edges, while each module keeps its own turn and share. The gill tilt, the short slats and the stair work the same way, each with its own curve.

## 1 · Spiral: turn

> **Takeaway:** rotating each point by a little more than the one above it twists a flat edge into a spiral.

![The turn going from 0 to 210 degrees, plan, axon and formula](spiral-turn.gif)

**Try:** `Tall turn per module (deg)`.

## 2 · Spiral: radius

> **Takeaway:** turning alone keeps the distance. Pulling in as it turns is what makes it a spiral.

![The radius at the foot going from 1 to 0.01, plan, axon and formula](spiral-radius.gif)

**Try:** `Tall radius at the foot`, `Low radius at the foot`.

## 3 · Easing and spiral together

> **Takeaway:** same edges, same turn, different curve: a different form.

![Easing curves applied to the spiral, each with its graph](spiral-easing.gif)

The eased value decides both the angle and the radius. **Try:** the `SKIN TURN + RADIUS curve` list. `graph (as built)` is the design.

## 4 · How much of the spiral

> **Takeaway:** `share` says how far the edge goes from the plain arch (0) to the full spiral (1). One number per module tunes the whole row.

![One module going from share 0 to 1, above all 18 modules with their design values](spiral-share.gif)

**Try:** `Share per module`, `Start height`.
