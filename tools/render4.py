"""Round 4: gills from the front, how the helicoid works, what easing is, pleats on the plain loft.
Usage: render4.py <out folder> [made helicoid easing pleats]"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw import *

ROOT = sys.argv[1]
ONLY = sys.argv[2:]
PURPLE = (132, 70, 150)


def want(name):
    return not ONLY or name in ONLY


def elevation(page, view, strips, edge=1.0):
    """Slats seen straight on: a shut slat is a band, an open (level) one is just a line."""
    for q in strips:
        xy = [view(p) for p in q]
        page.g.polygon(xy, fill=FILL)
        page.line(xy + [xy[0]], LINE, edge)


def steps(page, y, rows, now):
    for k, row in enumerate(rows):
        page.text(24, y + 34 * k, row, 21, ORANGE if k == now else GREY, k == now)


# ------------------------------------------------------------------ 0 · how the gills are made
def made():
    B, G = data("build"), data("gills")
    states = B["states"]
    closed, open_ = states[0]["strips"], states[-1]["strips"]
    arch = G["arch"]
    L = max(math.dist(q[0], q[1]) for q in closed)

    def full(q):
        out = [list(p) for p in q]
        for a, b in ((0, 1), (3, 2)):
            d = math.dist(q[a], q[b])
            out[b] = [q[a][k] + (q[b][k] - q[a][k]) * L / d for k in range(3)]
        return out

    surface = [full(q) for q in closed]
    pts = arch + [p for q in surface + open_ for p in q]
    axon = View(128, 18).fit(pts, (10, 130, 530, 720))
    front = View(90, 0).fit(pts, (560, 140, 880, 720))
    rows = ["1 · the arch pushed along the hall: one surface", "2 · cut into strips, one every Gill spacing",
            "3 · only every Nth strip keeps the full length", "4 · each strip swings open around its top edge"]

    def page_of(step, strips, tilt):
        page = Page(1000)
        page.title("How the gills are made", rows[step - 1])
        page.text(24, 112, "axon", 19, GREY)
        page.text(560, 112, "front view (from inside the hall)", 19, GREY)
        if step == 1:
            page.faces(axon, strips, FILL, None)
            for q in strips:
                page.g.polygon([front(p) for p in q], fill=FILL)
        else:
            page.faces(axon, strips, FILL, LINE, 1.0)
            elevation(page, front, strips)
        page.curve(axon, arch, ORANGE, 1.6)
        steps(page, 750, rows, step - 1)
        page.text(24, 900, "lower edge = hinge + along the arch × (1 − e) + into the hall × Gill push × e", 21, INK)
        page.text(24, 934, "e = TILT EASE curve: 0 at the crown (stays shut), 1 at the foot (opens fully)", 19, GREY)
        page.slider("LESSON tilt (0 closed, 1 design)", tilt, 0, 1, "%.1f" % tilt, step == 4)
        page.panel("Gill N per bay", "1 1 2 3 2 1 1 4 8".split(), 7, step == 3)
        page.slider("Gill spacing (m)", 0.5, 0.1, 1.0, "0.50", step == 2)
        return page.done()

    frames = [page_of(1, surface, 0.0), page_of(2, surface, 0.0), page_of(3, closed, 0.0)]
    frames += [page_of(4, s["strips"], s["value"]) for s in states[1:]]
    save_gif(ROOT + "/gills/gills-made.gif", frames, [2400, 2400, 2400] + [350] * 9 + [3200])


# ------------------------------------------------------------------ how the helicoid works
def helicoid():
    ST = data("stair")
    flat = ST["turn"][0]                                    # turn = 0: the same slats, not turned
    linear = [s for s in ST["ease"] if s["value"] == "LinearInOut"][0]
    design = [s for s in ST["ease"] if s["value"] == "graph (as built)"][0]
    base = flat["pole"][0]
    order = lambda s: sorted(s["strips"], key=lambda q: -q[0][2])
    slats = order(flat)
    n = len(slats)
    te, tl = design["curve"][1:], linear["curve"][1:]      # the first curve value is the top edge, above slat one
    height = max(p[2] for p in flat["pole"])

    def far(q):
        return max(q[:2], key=lambda p: math.hypot(p[0] - base[0], p[1] - base[1]))

    def turned(q, deg, sign):
        c, s = math.cos(math.radians(deg) * sign), math.sin(math.radians(deg) * sign)
        return [[base[0] + c * (p[0] - base[0]) - s * (p[1] - base[1]),
                 base[1] + s * (p[0] - base[0]) + c * (p[1] - base[1]), p[2]] for p in q]

    def error(sign, curve, state):
        return max(min(math.dist(a, b) for b in order(state)[i]) for i, q in enumerate(slats)
                   for a in turned(q, 135 * curve[i][1], sign))

    sign = min((1.0, -1.0), key=lambda s: error(s, tl, linear))
    print("helicoid check, largest gap to the file's slats: linear %.3f m, design %.3f m"
          % (error(sign, tl, linear), error(sign, te, design)))

    r = math.hypot(far(slats[0])[0] - base[0], far(slats[0])[1] - base[1])
    disc = [[base[0] + r * math.cos(a / 10.0), base[1] + r * math.sin(a / 10.0), z]
            for a in range(63) for z in (0.0, height)]
    axon = View(75, 26).fit(disc, (10, 130, 560, 760))
    plan = View(0, 90).fit(disc, (580, 140, 890, 450))
    mark = n // 2
    rows = ["1 · one slat, out from a vertical line", "2 · copy it down: each step is a bit lower",
            "3 · turn each copy a bit more than the one above", "4 · ease the turn with a curve"]

    def page_of(step, count, angles, turn, curve_name, ghost=False):
        page = Page(1060)
        page.title("How the helicoid works", rows[step - 1])
        page.text(24, 112, "axon", 19, GREY)
        page.text(580, 112, "plan (looking down)", 19, GREY)
        now = [turned(slats[i], angles[i], sign) for i in range(count)]
        helix = [far(q) for q in now]
        page.curve(axon, flat["pole"], INK, 2.6)
        page.faces(axon, now, FILL, LINE, 0.8)
        if ghost:
            page.dashed(axon, [far(turned(slats[i], 135 * tl[i][1], sign)) for i in range(n)], GREY, 1.6, 6, 5)
        if count > 1:
            page.curve(axon, helix, BLUE, 3.0)
        for q in reversed(now):
            page.g.polygon([plan(p) for p in q], fill=FILL)
            page.line([plan(p) for p in q] + [plan(q[0])], LINE, 0.6)
        if count > 1:
            page.line([plan(p) for p in helix], BLUE, 3.0)
        k = 0 if count == 1 else min(mark, count - 1)
        tip = far(now[k])
        page.faces(axon, [now[k]], ORANGE, None, lo=0.85)
        page.g.polygon([plan(p) for p in now[k]], fill=ORANGE)
        page.dot(axon(tip), 6, ORANGE)
        page.dot(plan(tip), 6, ORANGE)
        page.dot(plan(base), 5, INK)
        t = te[k][0]
        theta = angles[k]
        page.text(580, 470, "the orange slat", 21, ORANGE, True)
        page.text(580, 504, "t = %.2f" % t, 21, INK)
        page.text(580, 534, "z = %.2f m" % tip[2], 21, INK)
        page.text(580, 564, "θ = %d°" % round(theta), 21, INK)
        page.text(580, 594, "r = 0 … %.1f m" % r, 21, INK)
        if step >= 3:
            e = [p[1] for p in (te if curve_name == "graph (as built)" else tl)]
            src = te if curve_name == "graph (as built)" else tl
            page.graph((650, 660, 850, 800), src, "X: t", "curve e(t)", ytext="Y: e")
            page.dot(((650 + src[k][0] * 200) * S, (800 - e[k] * 140) * S), 6, ORANGE)
        page.text(24, 850, "point on a slat:   x = r cos θ     y = r sin θ", 22, INK)
        page.text(24, 886, "height:              z = %.2f × (1 − t)" % height, 22, ORANGE if step == 2 else INK, step == 2)
        angle_row = ["angle:               θ = 0", "angle:               θ = 0",
                     "angle:               θ = turn × t        → a true helicoid",
                     "angle:               θ = turn × e(t)    → an eased helicoid"][step - 1]
        page.text(24, 922, angle_row, 22, ORANGE if step >= 3 else INK, step >= 3)
        steps_y = 966
        page.text(24, steps_y, "blue: the helix drawn by the outer ends. The slats between it and the axis are the helicoid.",
                  19, GREY)
        if ghost:
            page.text(24, steps_y + 30, "dashed: the true helicoid. The Bézier curve starts straighter, then catches up.",
                      19, GREY)
        page.panel("Stair turn per frame (deg)", ["%d" % turn] * 9, 4, step == 3)
        page.valuelist("STAIR TURN curve", curve_name, step == 4)
        return page.done()

    frames, times = [], []

    def add(frame, ms):
        frames.append(frame)
        times.append(ms)

    zero = [0.0] * n
    add(page_of(1, 1, zero, 0, "LinearInOut"), 2200)
    for count in (6, 12, 19, 26, 33, 39, n):
        add(page_of(2, count, zero, 0, "LinearInOut"), 300)
    times[-1] = 1600
    for turn in (20, 45, 70, 90, 115, 135):
        add(page_of(3, n, [turn * p[0] for p in tl], turn, "LinearInOut"), 350)
    times[-1] = 2200
    for turn in (200, 270, 360):
        add(page_of(3, n, [turn * p[0] for p in tl], turn, "LinearInOut"), 450)
    times[-1] = 2400
    for turn in (270, 200):
        add(page_of(3, n, [turn * p[0] for p in tl], turn, "LinearInOut"), 250)
    add(page_of(3, n, [135 * p[0] for p in tl], 135, "LinearInOut"), 1400)
    for f in (0.5, 1.0):
        angles = [135 * (a[1] + (b[1] - a[1]) * f) for a, b in zip(tl, te)]
        add(page_of(4, n, angles, 135, "graph (as built)", True), 600)
    times[-1] = 3800
    save_gif(ROOT + "/gills/stair-helicoid.gif", frames, times)


# ------------------------------------------------------------------ what easing is, one curve for many parts
def easing():
    R = data("rowcurves")
    names = {"graph (as built)": "the Sine graph in the definition"}
    frames = []
    for st in R["states"]:
        t, e = R["t"], st["e"]
        k0 = next(i for i, v in enumerate(t) if v >= 0.5)        # the curve starts at Start height
        u = [(v - 0.5) / 0.5 for v in t[k0:]]
        curve = [(0.0, 0.0)] + [(a, b) for a, b in zip(u, e[k0:]) if a >= 0]

        def at(x):
            for (a, b), (c, d) in zip(curve, curve[1:]):
                if a <= x <= c:
                    return b if c == a else b + (d - b) * (x - a) / (c - a)
            return curve[-1][1]

        page = Page(1180)
        page.title("Easing: one curve sets the pace", names.get(st["value"], st["value"]))
        page.text(24, 106, "an easing function takes an even count, t from 0 to 1, and returns an uneven one, e", 20, INK)
        x0, y0, x1, y1 = 90, 160, 390, 420
        page.graph((x0, y0, x1, y1), curve, "X: t, the even count", "", ytext="Y: e, how much of the change")
        out = []
        for k in range(11):
            a = k / 10.0
            b = min(max(at(a), 0), 1)
            out.append(b)
            px, py = x0 + a * (x1 - x0), y1 - b * (y1 - y0)
            page.line([(px * S, y1 * S), (px * S, py * S)], (150, 160, 180), 1.0)
            page.line([(px * S, py * S), (x0 * S, py * S)], (220, 170, 130), 1.0)
            page.dot((px * S, py * S), 4, ORANGE)
        for x, label, values, color in ((520, "in: t", [k / 10.0 for k in range(11)], BLUE), (640, "out: e", out, ORANGE)):
            page.text(x, 130, label, 20, color, True, "ma")
            page.line([(x * S, y0 * S), (x * S, y1 * S)], PALE, 2)
            for v in values:
                y = y1 - v * (y1 - y0)
                page.line([((x - 24) * S, y * S), ((x + 24) * S, y * S)], color, 2.4)
        page.text(700, 200, "same start,", 20, INK)
        page.text(700, 228, "same end,", 20, INK)
        page.text(700, 256, "different pace", 20, INK)
        page.text(700, 284, "in between.", 20, INK)
        page.text(700, 340, "value =", 20, ORANGE, True)
        page.text(700, 368, "start + e × (end − start)", 16, ORANGE, True)

        page.line([(24 * S, 462 * S), (876 * S, 462 * S)], PALE, 1.4)
        page.text(24, 476, "one list in the file drives all 18 skin edges at once", 23, INK, True)
        for y, label, mods in ((520, "9 tall modules", range(9)), (770, "9 low modules", range(9, 18))):
            allp = [p for s in R["states"] for m in mods for p in s["turned"][m]] + [p for m in mods for p in R["fixed"][m]]
            view = View(90, 0).fit(allp, (20, y + 24, 880, y + 230), pad=4)
            page.text(24, y, label, 19, GREY)
            for m in mods:
                fixed, turned = R["fixed"][m], st["turned"][m]
                quads = [[fixed[i], fixed[i + 1], turned[i + 1], turned[i]] for i in range(len(turned) - 1)]
                page.faces(view, quads, (236, 220, 192), None, lo=0.62)
                page.curve(view, fixed, INK, 1.4)
                page.curve(view, turned, ORANGE, 2.4)
        page.text(24, 1030, "The curve sets the pace for every module. Each module keeps its own amount:", 20, INK)
        page.text(24, 1060, "Tall turn per module (how far it turns) and Share per module (how much it gets).", 20, INK)
        page.text(24, 1102, "The same idea drives the gill tilt, the short slats and the stair, each with its own curve.",
                  19, GREY)
        page.text(24, 1130, "Here t starts at Start height: above it nothing moves.", 19, GREY)
        page.valuelist("SKIN TURN + RADIUS curve", st["value"])
        frames.append(page.done())
    save_gif(ROOT + "/skins/easing-explained.gif", frames, 2600)


# ------------------------------------------------------------------ pleats, on the plain loft
def pleats():
    P = data("pleats_plain")["frames"]
    spiral = [f for f in data("pleats")["frames"] if abs(f["depth"] - 0.1) < 1e-6][0]
    pts = [p for f in P + [spiral] for q in f["faces"] for p in q]
    xmid = min(p[0] for p in pts) + 1.6

    def cut(faces):
        segs = []
        for q in faces:
            hit = []
            for a, b in zip(q, q[1:] + q[:1]):
                if (a[0] - xmid) * (b[0] - xmid) < 0:
                    f = (xmid - a[0]) / (b[0] - a[0])
                    hit.append([xmid, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f])
            if len(hit) == 2:
                segs.append(hit)
        return segs

    ZLO, ZHI = 9.4, 11.8
    inside = lambda s: ZLO <= s[0][2] <= ZHI and ZLO <= s[1][2] <= ZHI
    near = [p[1] for s in cut(P[0]["faces"]) for p in s if ZLO - 1 <= p[2] <= ZHI + 1]
    ymid = sum(near) / len(near)

    def page_of(f, value, note):
        page = Page(900)
        page.title("Pleats · how deep the folds are", value)
        axon = View(44, 17).fit(pts, (10, 130, 560, 860))
        page.text(24, 112, note, 19, GREY)
        page.faces(axon, f["faces"], (232, 210, 172), None, light=(-0.25, -0.75, 0.6), lo=0.42)
        segs = cut(f["faces"])
        side = View(0, 0).fit([[xmid, ymid - 0.75, ZLO], [xmid, ymid + 0.75, ZHI]], (600, 150, 880, 620))
        page.text(590, 112, "section at the orange line", 19, GREY)
        # clip each piece to the window, so long flat quads still show
        for a, b in segs:
            lo, hi = 0.0, 1.0
            dz = b[2] - a[2]
            if abs(dz) > 1e-9:
                u, v = sorted(((ZLO - a[2]) / dz, (ZHI - a[2]) / dz))
                lo, hi = max(lo, u), min(hi, v)
            elif not ZLO <= a[2] <= ZHI:
                continue
            if lo < hi:
                p = [a[i] + (b[i] - a[i]) * lo for i in range(3)]
                q = [a[i] + (b[i] - a[i]) * hi for i in range(3)]
                page.line([axon(p), axon(q)], ORANGE, 3.5)
                page.line([side(p), side(q)], ORANGE, 3.0)
        page.slider("Pleat depth (m)", f["depth"], 0.0, 0.5, "%.2f" % f["depth"])
        page.slider("Pleat level spacing (m)", 0.18, 0.05, 1.0, "0.18", False)
        return page.done()

    frames = [page_of(f, "%.2f m%s" % (f["depth"], "  (the design)" if abs(f["depth"] - 0.1) < 1e-6 else ""),
                      "the plain skin, before the spiral") for f in P]
    frames += frames[-2:1:-1]
    times = [650] * len(frames)
    frames.append(page_of(spiral, "0.10 m, the same rule on the spiral skin", "one skin with its spiral"))
    times.append(2800)
    save_gif(ROOT + "/setup-pleats-ties/pleats-depth.gif", frames, times)


for name, job in (("made", made), ("helicoid", helicoid), ("easing", easing), ("pleats", pleats)):
    if want(name):
        job()
