"""Spiral, setup, pleats, ties and sun GIFs. Usage: render_rest.py <lessons folder> [which ...]"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw import *

ROOT = sys.argv[1]
ONLY = sys.argv[2:]
CURVE_NAMES = {"graph (as built)": "the sine graph in the definition (the design)",
               "LinearInOut": "straight line (no easing)"}


def want(name):
    return not ONLY or name in ONLY


def tint(c, f):
    return tuple(int(v + (255 - v) * f) for v in c)


def norm(v):
    return math.sqrt(dot(v, v))


# ------------------------------------------------------------------ spirals
def spiral_stuff():
    K = data("skins")
    fixed, free, spine, design = K["fixed"], K["free"], K["spine"], K["design"]
    n = len(free)
    k = int(round(0.8 * (n - 1)))                       # the height drawn in the formula
    states = K["turn"] + K["radius"] + K["ease"] + K["share"]
    pts = fixed + free + spine + [p for s in states for p in s["turned"]]

    probe = K["turn"][1]["turned"][k]
    a, b = sub(free[k], spine[k]), sub(probe, spine[k])
    SIGN = 1.0 if a[0] * b[1] - a[1] * b[0] > 0 else -1.0

    def surface(page, view, st):
        T = st["turned"]
        quads = [[fixed[i], fixed[i + 1], T[i + 1], T[i]] for i in range(n - 1)]
        page.faces(view, quads, (236, 220, 192), None, lo=0.62)
        for i in range(0, n, 3):
            page.line([view(fixed[i]), view(T[i])], LINE, 0.7)

    def edges(page, view, st):
        page.dashed(view, spine, BLUE, 1.6, 4, 5)
        page.dashed(view, free, GREY, 1.6)
        page.curve(view, fixed, INK, 1.8)
        page.curve(view, st["turned"], ORANGE, 2.6)

    def measure(st):
        a, b = sub(free[k], spine[k]), sub(st["turned"][k], spine[k])
        e = st["e"][k]
        return e, norm(b) / norm(a)

    def plan_panel(page, st, turn, foot, box):
        plan = View(0, 90).fit(pts, box, pad=18)
        edges(page, plan, st)
        e, r = measure(st)
        theta = e * turn
        c = plan(spine[k])
        a0 = math.atan2(free[k][1] - spine[k][1], free[k][0] - spine[k][0])
        page.line([c, plan(free[k])], GREY, 2.0)
        page.line([c, plan(st["turned"][k])], ORANGE, 2.6)
        rad = 46 * S
        arc = []
        for j in range(41):
            ang = a0 + SIGN * math.radians(theta) * j / 40.0
            arc.append((c[0] + rad * math.cos(ang), c[1] - rad * math.sin(ang)))
        page.line(arc, ORANGE, 2.0)
        page.dot(c, 5, BLUE)
        page.dot(plan(free[k]), 4, GREY)
        page.dot(plan(st["turned"][k]), 5, ORANGE)
        return e, theta, r

    def formula(page, y, hot, e, theta, r, turn, foot, share=None):
        rows = [("e", "e = curve(t past Start height)     here: e = %.2f" % e),
                ("turn", "angle θ = e × turn = %.2f × %g° = %d°" % (e, turn, round(theta))),
                ("radius", "radius r = 1 − e × (1 − %.2f) = %.2f" % (foot, r)),
                ("point", "new point = spine + rotate(free − spine, θ) × r")]
        if share is not None:
            rows.append(("share", "edge = free + %d %% × (new point − free)" % round(share * 100)))
        for i, (key, row) in enumerate(rows):
            on = key == hot
            page.text(400, y + 36 * i, row, 21, ORANGE if on else INK, on)

    def legend(page, y):
        x = 24
        for color, label in ((INK, "fixed edge"), (GREY, "free edge before"), (ORANGE, "free edge after"),
                             (BLUE, "spine (turning axis)")):
            page.line([(x * S, (y + 13) * S), ((x + 26) * S, (y + 13) * S)], color, 3)
            page.text(x + 34, y, label, 19, GREY)
            x += 50 + page.width(label, 19)

    def page_of(st, title, value, hot, turn, foot, ctrl):
        page = Page(1060)
        page.title(title, value)
        axon = View(62, 24).fit(pts, (450, 140, 895, 740))
        page.text(24, 112, "plan (looking down)", 19, GREY)
        page.text(474, 112, "axon", 19, GREY)
        surface(page, axon, st)
        edges(page, axon, st)
        e, theta, r = plan_panel(page, st, turn, foot, (10, 140, 440, 740))
        page.line([axon(spine[k]), axon(st["turned"][k])], ORANGE, 2.0)
        page.dot(axon(st["turned"][k]), 5, ORANGE)
        legend(page, 760)
        page.graph((90, 850, 330, 1020), list(zip(st["t"], st["e"])), "X: t, top → foot",
                   st["value"] if hot == "e" and st["value"] != "graph (as built)" else "EASE (Sine) graph",
                   ytext="Y: e, share of turn")
        page.dot(((90 + st["t"][k] * 240) * S, (1020 - st["e"][k] * 170) * S), 5, ORANGE)
        x0 = 90 + design["start"] * 240                  # flat until here
        for y in range(850, 1020, 12):
            page.line([(x0 * S, y * S), (x0 * S, (y + 6) * S)], GREY, 1.4)
        page.text(x0 - 8, 858, "Start height", 17, GREY, anchor="ra")
        page.text(x0 - 8, 880, "%g" % design["start"], 17, GREY, anchor="ra")
        formula(page, 848, hot, e, theta, r, turn, foot)
        ctrl(page)
        return page.done()

    TURN, RAD, LIST = "Tall turn per module (deg)", "Tall radius at the foot", "SKIN TURN + RADIUS curve"
    MODS = "157.5 112.5 90 101.3 123.8 146.3 168.8 180 180".split()

    def turns(v, moving):
        vals = [str(v)] * 9 if moving else MODS
        return lambda p: p.panel(TURN, vals, 6, moving)

    def both(*fs):
        return lambda p: [f(p) for f in fs]

    def rad(v, moving):
        return lambda p: p.slider(RAD, v, 0.01, 1.0, "%.2f" % v, moving)

    def lst(v, moving):
        return lambda p: p.valuelist(LIST, v, moving)

    if want("turn"):
        frames = [page_of(s, "1 · The turn", "%d degrees at the foot  (radius held at 1)" % s["turn"], "turn",
                          s["turn"], 1.0, both(turns(s["turn"], True), rad(1.0, False))) for s in K["turn"]]
        save_gif(ROOT + "/skins/spiral-turn.gif", frames, 600, 2200, bounce=True)
    if want("radius"):
        frames = [page_of(s, "2 · The radius", "radius at the foot: %.2f  (turn held at %g°)" % (s["radius"],
                          design["turn"]), "radius", design["turn"], s["radius"],
                          both(rad(s["radius"], True), turns(None, False))) for s in K["radius"]]
        save_gif(ROOT + "/skins/spiral-radius.gif", frames, 800, 2200, bounce=True)
    if want("ease"):
        frames = [page_of(s, "3 · The curve", CURVE_NAMES.get(s["value"], s["value"]), "e", design["turn"],
                          design["radius"], both(lst(s["value"], True), turns(None, False),
                                                 rad(design["radius"], False))) for s in K["ease"]]
        save_gif(ROOT + "/skins/spiral-easing.gif", frames, 1800)
    if want("share"):
        row = data("row")
        full = K["share"][-1]["turned"]

        def skin(page, view, mfixed, mturned, col=(236, 220, 192)):
            quads = [[mfixed[i], mfixed[i + 1], mturned[i + 1], mturned[i]] for i in range(len(mturned) - 1)]
            page.faces(view, quads, col, None, lo=0.62)
            page.curve(view, mfixed, INK, 1.6)
            page.curve(view, mturned, ORANGE, 2.4)

        def rows(page):
            for y, label, mods in ((610, "9 tall modules", row[:9]), (830, "9 low modules", row[9:])):
                view = View(90, 0).fit([p for m in mods for key in ("fixed", "turned") for p in m[key]],
                                       (20, y + 30, 880, y + 180), pad=4)
                page.text(24, y, label, 19, GREY)
                for m in mods:
                    skin(page, view, m["fixed"], m["turned"])
                    xs = [view(p)[0] for p in m["fixed"] + m["free"]]
                    page.text((min(xs) + max(xs)) / 2 / S, y + 184, "%g" % m["share"], 19, ORANGE, True, "ma")

        frames = []
        for s in K["share"]:
            v = s["value"]
            page = Page(1060)
            page.title("4 · How much spiral each module gets",
                       "share %g  =  %s" % (v, "the plain arch, no spiral" if v == 0 else
                                            "the full spiral" if v == 1 else "%d %% of the way there" % round(v * 100)))
            front = View(90, 0).fit(pts, (10, 130, 300, 500))
            axon = View(62, 24).fit(pts, (320, 130, 890, 500))
            page.text(24, 112, "one module, front", 19, GREY)
            page.text(320, 112, "axon", 19, GREY)
            for view in (front, axon):
                surface(page, view, s)
                page.dashed(view, free, GREY, 1.6)
                page.dashed(view, full, (132, 70, 150), 1.6, 6, 5)
                page.curve(view, fixed, INK, 1.8)
                page.curve(view, s["turned"], ORANGE, 2.8)
            x = 24
            for color, label in ((GREY, "share 0: plain arch"), ((132, 70, 150), "share 1: full spiral"),
                                 (ORANGE, "the edge now")):
                page.line([(x * S, 523 * S), ((x + 26) * S, 523 * S)], color, 3)
                page.text(x + 34, 510, label, 19, GREY)
                x += 60 + page.width(label, 19)
            page.text(24, 548, "edge = plain arch + share × (full spiral − plain arch)", 23, ORANGE, True)
            page.line([(24 * S, 594 * S), (876 * S, 594 * S)], PALE, 1.4)
            rows(page)
            page.text(24, 1036, "In the design: one number under each module. Low row: 0 is closed, 1 fully open.",
                      18, GREY)
            page.panel("Share per module, 9 tall + 9 low", ["%g" % v] * 9, 6)
            turns(None, False)(page)
            frames.append(page.done())
        save_gif(ROOT + "/skins/spiral-share.gif", frames, 1100, 2600, bounce=True)


# ------------------------------------------------------------------ setup
def setup_stuff():
    P = data("setup")["frames"]
    everything = [p for f in P for key in ("fixed", "free", "spines") for c in f[key] for p in c]
    last = P[-1]
    nl = last["value"] - 1
    one = [last["fixed"][0], last["fixed"][nl]]             # the two arches of one frame
    TALL, LOW = INK, BLUE
    STEPS = ["1 · one steel frame carries a tall arch and a low arch",
             "2 · the frame is copied along the hall",
             "3 · two neighbouring arches make one module"]

    def page_of(f, step, module):
        n = f["value"] - 1
        m = (n - 1) // 2
        page = Page(940)
        page.title("Setup · from two arches to the modules", STEPS[step - 1])
        inset = View(0, 0).fit([p for c in one for p in c], (10, 140, 250, 420))
        page.text(24, 112, "one frame, seen along the hall", 19, GREY)
        page.curve(inset, one[0], TALL, 2.6)
        page.curve(inset, one[1], LOW, 2.6)
        for c, label, color in ((one[0], "tall", TALL), (one[1], "low", LOW)):
            top = max(c, key=lambda p: p[2])
            x, y = inset(top)
            page.text(x / S, y / S + 8, label, 19, color, True, "ma")
        axon = View(34, 30).fit(everything, (255, 120, 895, 600))
        plan = View(0, 90).fit(everything, (10, 640, 890, 760), pad=10)
        page.text(330, 112, "axon", 19, GREY)
        page.text(24, 612, "plan", 19, GREY)
        arches = [(f["fixed"][r_ * n:(r_ + 1) * n] + [f["free"][r_ * n + n - 1]]) for r_ in (0, 1)]
        for view in (axon, plan):
            if module:
                for r_, fill in ((0, (232, 206, 170)), (1, (188, 208, 230))):
                    a_, b_ = f["fixed"][r_ * n + m], f["free"][r_ * n + m]
                    page.faces(view, [[a_[i], a_[i + 1], b_[i + 1], b_[i]] for i in range(len(a_) - 1)], fill, None, lo=0.8)
            for r_, color in ((0, TALL), (1, LOW)):
                for c in arches[r_]:
                    page.curve(view, c, color, 1.8)
                for end in (0, -1):                         # rails: join the feet along the hall
                    page.line([view(arches[r_][0][end]), view(arches[r_][-1][end])], PALE, 1.4)
            if module:
                page.curve(view, f["fixed"][m], INK, 3.6)
                page.curve(view, f["free"][m], ORANGE, 3.6)
                page.dashed(view, f["spines"][m], GREY, 1.8, 5, 4)
        if module:
            x = 24
            for color, label in ((INK, "fixed edge"), (ORANGE, "free edge (next frame's arch)"),
                                 (GREY, "spine (halfway)")):
                page.line([(x * S, 789 * S), ((x + 26) * S, 789 * S)], color, 3)
                page.text(x + 34, 776, label, 19, GREY)
                x += 60 + page.width(label, 19)
        for k, row in enumerate(STEPS):
            page.text(24, 820 + 34 * k, row, 21, ORANGE if k == step - 1 else GREY, k == step - 1)
        page.slider("Frames", f["value"], 2, 10, "%d" % f["value"], step == 2)
        page.slider("Frame spacing (m)", 7.8336, 5, 10, "7.83", False)
        return page.done()

    frames = [page_of(P[0], 1, False)] + [page_of(f, 2, False) for f in P] + [page_of(P[-1], 3, True)]
    times = [2600] + [450] * (len(P) - 1) + [1600, 3600]
    save_gif(ROOT + "/setup-pleats-ties/setup-frames.gif", frames, times)


# ------------------------------------------------------------------ pleats
def pleat_stuff():
    P = data("pleats")["frames"]
    pts = [p for f in P for q in f["faces"] for p in q]
    xs = [p[0] for p in pts]
    xmid = min(xs) + 1.6                               # near the fixed edge, where the wall is full height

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
    near = [p[1] for s in cut(P[0]["faces"]) for p in s if ZLO <= p[2] <= ZHI]
    ymid = sum(near) / len(near)
    frames = []
    for f in P:
        page = Page(900)
        page.title("Pleats · how deep the folds are", "%.2f m%s" % (f["depth"], "  (the design)"
                                                                   if abs(f["depth"] - 0.1) < 1e-6 else ""))
        axon = View(44, 17).fit(pts, (10, 130, 560, 860))
        page.text(24, 112, "one skin, one module", 19, GREY)
        page.faces(axon, f["faces"], (232, 210, 172), None, light=(-0.25, -0.75, 0.6), lo=0.42)
        segs = cut(f["faces"])
        for s in segs:
            if ZLO <= s[0][2] <= ZHI:
                page.line([axon(s[0]), axon(s[1])], ORANGE, 3.5)
        side = View(0, 0).fit([[xmid, ymid - 0.75, ZLO], [xmid, ymid + 0.75, ZHI]], (600, 150, 880, 620))
        page.text(590, 112, "section at the orange line", 19, GREY)
        for s in segs:
            if ZLO <= s[0][2] <= ZHI and ZLO <= s[1][2] <= ZHI:
                page.line([side(s[0]), side(s[1])], ORANGE, 3.0)
        page.slider("Pleat depth (m)", f["depth"], 0.0, 0.5, "%.2f" % f["depth"])
        page.slider("Pleat level spacing (m)", 0.18, 0.05, 1.0, "0.18", False)
        frames.append(page.done())
    save_gif(ROOT + "/setup-pleats-ties/pleats-depth.gif", frames, 650, 2200, bounce=True)


# ------------------------------------------------------------------ ties
def tie_stuff():
    T = data("ties")
    K = data("skins")
    guide = K["free"]
    pts = T["rib"] + T["fixed"] + T["turned"] + guide
    by_n = dict((f["value"], f["lines"]) for f in T["frames"])
    STEPS = ["1 · start from the guide: the next frame's arch",
             "2 · the spiral bends that guide into the free edge",
             "3 · divide the rib and the edge into the same number of points",
             "4 · join point 1 to point 1, 2 to 2, and so on",
             "5 · more points, a denser net"]
    PURPLE = (132, 70, 150)

    def page_of(step, edge, share, n, shown, dots):
        page = Page(1000)
        page.title("Ties · tie the free edge back to the rib", STEPS[step - 1])
        front = View(90, 0).fit(pts, (10, 140, 440, 740))
        axon = View(40, 22).fit(pts, (450, 140, 895, 740))
        page.text(24, 112, "front view (from inside the hall)", 19, GREY)
        page.text(474, 112, "axon", 19, GREY)
        for view in (front, axon):
            page.dashed(view, guide, GREY, 1.8, 7, 5)
            lines = by_n[n]
            for l in lines[:shown]:
                page.line([view(l[0]), view(l[1])], LINE, 0.9)
            page.curve(view, T["rib"], INK, 2.4)
            if edge:
                page.curve(view, edge, ORANGE, 2.6)
            if dots:
                for l in lines[:: 1 if n <= 35 else 2]:
                    page.dot(view(l[0]), 2.6, INK)
                    page.dot(view(l[1]), 2.6, PURPLE)
        x = 24
        for color, label in ((INK, "rib (steel arch)"), (GREY, "guide arch, before"), (ORANGE, "free edge, after"),
                             (LINE, "ties")):
            page.line([(x * S, 763 * S), ((x + 26) * S, 763 * S)], color, 3)
            page.text(x + 34, 750, label, 19, GREY)
            x += 60 + page.width(label, 19)
        for k, row in enumerate(STEPS):
            page.text(24, 800 + 34 * k, row, 21, ORANGE if k == step - 1 else GREY, k == step - 1)
        page.panel("Share per module, 9 tall + 9 low", ["%g" % share] * 9, 6, step == 2)
        page.slider("Tall ties per edge", n, 10, 140, "%d" % n, step in (3, 5))
        return page.done()

    final = T["turned"]
    frames = [page_of(1, None, 0, 35, 0, False)]
    times = [2400]
    for s in K["share"]:
        frames.append(page_of(2, s["turned"], s["value"], 35, 0, False))
        times.append(600)
    times[-1] = 1600
    frames.append(page_of(3, final, 1, 35, 0, True))
    times.append(2600)
    total = len(by_n[35])
    for k in range(1, 8):
        frames.append(page_of(4, final, 1, 35, int(round(total * k / 7.0)), True))
        times.append(350)
    times[-1] = 1500
    for n in (50, 70):
        frames.append(page_of(5, final, 1, n, len(by_n[n]), False))
        times.append(1200)
    times[-1] = 3200
    save_gif(ROOT + "/setup-pleats-ties/ties-count.gif", frames, times)


# ------------------------------------------------------------------ sun
def sun_stuff():
    U = data("sun")
    M = data("sun", "frames")          # every floor point and whether it was blocked, per hour
    V, F = U["verts"], U["faces"]
    pts2 = M["pts"]
    xs, ys = sorted(set(p[0] for p in pts2)), sorted(set(p[1] for p in pts2))
    dx, dy = (xs[-1] - xs[0]) / (len(xs) - 1), (ys[-1] - ys[0]) / (len(ys) - 1)
    z0 = U["hours"][0]["rays"][0]["from"][2]
    zmax = max(v[2] for v in V)
    corners = [[x, y, z0] for x in (xs[0], xs[-1]) for y in (ys[0], ys[-1])]
    view = View(-38, 30).fit(V + corners + [[p[0], p[1], zmax + 3] for p in corners], (10, 116, 890, 590), pad=14)
    SUN, SHADE, RAY, DARK = (240, 180, 60), (96, 88, 80), (226, 122, 20), (60, 52, 46)
    centre = [(xs[0] + xs[-1]) / 2, (ys[0] + ys[-1]) / 2]

    cover = Image.new("RGBA", (W * S, 1270 * S), (0, 0, 0, 0))
    cg = ImageDraw.Draw(cover)
    L = unit([0.2, -0.3, 0.9])
    order = sorted(range(len(F)), key=lambda i: -sum(view.depth(V[j]) for j in F[i]) / len(F[i]))
    for i in order:
        q = [V[j] for j in F[i]]
        nrm = unit(cross(sub(q[1], q[0]), sub(q[-1], q[0])))
        k = 0.7 + 0.3 * abs(dot(nrm, L))
        cg.polygon([view(p) for p in q], fill=(int(214 * k), int(196 * k), int(170 * k), 255))
    cover.putalpha(cover.getchannel("A").point(lambda a: int(a * 0.46)))

    def tiles(page, project, blocked):
        for (x, y), b in zip(pts2, blocked):
            quad = [project([x + sx * dx / 2, y + sy * dy / 2, z0]) for sx, sy in
                    ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            page.g.polygon(quad, fill=SHADE if b else SUN)

    lits = [h["lit"] for h in U["hours"]]
    mean = sum(lits) / 4
    frames = []
    for n, (hour, blocked) in enumerate(zip(U["hours"], M["hours"])):
        page = Page(1000)
        page.title("Sun study · one ray toward the sun from each point",
                   "%s, 21 December: %d %% of the floor in direct sun" % (hour["hour"], round(hour["lit"])))
        page.text(24, 106, "axon: rays from a sample of floor points", 19, GREY)
        tiles(page, view, blocked)
        d = unit(hour["dir"])
        for ray in hour["rays"]:
            if ray["hit"]:
                page.line([view(ray["from"]), view(ray["hit"])], (48, 40, 36), 2.2)
        page.im.paste(cover, (0, 0), cover)
        page.g = ImageDraw.Draw(page.im)
        for ray in hour["rays"]:
            if ray["hit"]:
                page.dot(view(ray["hit"]), 3, DARK)
            else:
                reach = (zmax + 3 - ray["from"][2]) / d[2]
                end = [ray["from"][i] + d[i] * reach for i in range(3)]
                page.line([view(ray["from"]), view(end)], RAY, 2.0)
                page.dot(view(ray["from"]), 3, RAY)
        page.g.rectangle([0, 592 * S, W * S, 668 * S], fill="white")
        page.line([(24 * S, 610 * S), (60 * S, 610 * S)], RAY, 3)
        page.text(70, 596, "ray reaches the sun: that point is lit", 20, INK)
        page.line([(470 * S, 610 * S), (506 * S, 610 * S)], DARK, 3)
        page.text(516, 596, "ray hits the cover: shade", 20, INK)

        alt = math.degrees(math.asin(d[2]))
        page.text(24, 660, "plan: all %d points" % len(pts2), 19, GREY)
        plan = View(0, 90).fit([[xs[0] - dx, ys[0] - dy, z0], [xs[-1] + dx, ys[-1] + dy, z0]], (80, 688, 520, 960))
        tiles(page, plan, blocked)
        ang = math.atan2(-d[1], d[0])                       # on screen, toward the sun
        cx, cy = 45 * S, 824 * S
        tail = (cx - 32 * S * math.cos(ang), cy - 32 * S * math.sin(ang))
        head = (cx + 32 * S * math.cos(ang), cy + 32 * S * math.sin(ang))
        page.line([tail, head], RAY, 3.5)
        page.g.polygon([head] + [(head[0] - 14 * S * math.cos(ang + s2), head[1] - 14 * S * math.sin(ang + s2))
                                 for s2 in (0.45, -0.45)], fill=RAY)
        page.text(45, 866, "sun", 19, RAY, True, "ma")
        page.text(45, 890, "%d° up" % round(alt), 17, GREY, anchor="ma")

        page.text(600, 660, "floor in direct sun", 19, GREY)
        base, hgt = 920, 190.0
        for k, h in enumerate(U["hours"]):
            x = 600 + 72 * k
            page.g.rectangle([x * S, (base - hgt * h["lit"] / 60) * S, (x + 46) * S, base * S],
                             fill=RAY if k == n else LINE if k < n else PALE)
            page.text(x + 23, base - hgt * h["lit"] / 60 - 6, "%d%%" % round(h["lit"]), 19, INK if k == n else GREY,
                      k == n, "mb")
            page.text(x + 23, base + 8, h["hour"], 18, INK if k == n else GREY, k == n, "ma")
        page.text(600, 962, "average of the 4 hours: %.1f %%" % mean, 19, INK)

        hours = [h["hour"] for h in U["hours"]]
        for axis, name in enumerate(("sun x (toward the sun)", "sun y", "sun z")):
            page.panel(name, ["%.3f" % h["dir"][axis] for h in U["hours"]], n)
        frames.append(page.done())
    save_gif(ROOT + "/sun/sun-hours.gif", frames, 2600)


if any(want(w) for w in ("turn", "radius", "ease", "share", "spirals")):
    if ONLY and "spirals" in ONLY:
        ONLY = ONLY + ["turn", "radius", "ease", "share"]
    spiral_stuff()
if want("setup"):
    setup_stuff()
if want("ties"):
    tie_stuff()
if want("sun"):
    sun_stuff()
