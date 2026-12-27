# Lesson: easing and spirals

File: [`skins.gh`](skins.gh). It gives the same 18 skins as the full definition. The sample fixed edges, free edges and spines are saved inside.

- **In:** a fixed edge, a free edge (the next frame's arch) and a spine halfway between them.
- **Does:** turns each point of the free edge around the spine, pulls it toward the spine, and applies a "share" of that move.
- **Out:** a ruled skin between the turned edge and the fixed edge.

## 1 · Spiral: turn

> **Takeaway:** rotating each point by a little more than the one above it twists a flat edge into a spiral.

![One module turning from straight to spiral](spiral-turn.gif)

**Try:** `Tall turn per module (deg)`.

## 2 · Spiral: radius

> **Takeaway:** turning alone keeps the distance. Pulling in as it turns is what makes it a spiral.

![The radius at the foot going from 1 to 0.01](spiral-radius.gif)

**Try:** `Tall radius at the foot`, `Low radius at the foot`.

## 3 · Easing and spiral together

> **Takeaway:** same edges, same turn, different curve: a different form.

![Easing curves applied to the spiral, each with its graph](spiral-easing.gif)

The eased value decides both the angle and the radius. **Try:** the `SKIN TURN + RADIUS curve` list. `graph (as built)` is the design.

## 4 · How much of the spiral

> **Takeaway:** one number per module tunes the whole row from straight to fully open.

![The share of the spiral going from 0 to the design](spiral-share.gif)

**Try:** `Share per module`, `Start height`.
