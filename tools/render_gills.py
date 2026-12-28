"""Gill and stair GIFs. Usage: render_gills.py <lessons folder>"""
import sys

import math
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from draw import *

ROOT = sys.argv[1]
G = data("gills")
ST = data("stair")

NAMES = {"graph (as built)": "the graph in the definition (the design)", "LinearInOut": "straight line (no easing)",
         "SineEaseInOut": "SineEaseInOut", "QuadEaseIn": "QuadEaseIn (starts slowly)",
         "QuadEaseOut": "QuadEaseOut (starts fast)", "CubicEaseInOut": "CubicEaseInOut",
         "CircularEaseIn": "CircularEaseIn", "ExponentialEaseInOut": "ExponentialEaseInOut"}


def all_points(states, arch):
    return arch + [p for s in states for q in s["strips"] for p in q]


def gill_page(states, st, title, value, left, graph=None, note="", ctrl=None):
    """left = 'side' (looking along the hall) or 'front' (looking at the wall from inside)."""
    page = Page(1000 if graph else 800)
    page.title(title, value)
    arch = G["arch"]
    pts = all_points(states, arch)
    if left == "elev":
        split = 540
        axon = View(128, 18).fit(pts, (split, 130, 895, 700))
        front = View(90, 0).fit(pts, (60, 140, 480, 700))
        page.text(24, 112, "front view (from inside the hall): gaps are where it is open", 19, GREY)
        for q in st["strips"]:
            xy = [front(p) for p in q]
            page.g.polygon(xy, fill=FILL)
            page.line(xy + [xy[0]], LINE, 1.0)
        split = 530
    elif left == "side":
        split = 540
        axon = View(128, 18).fit(pts, (split, 130, 895, 700))
        side = View(0, 0).fit(pts, (10, 130, split, 700))
        page.text(24, 112, "side view (looking along the hall)", 19, GREY)
        page.curve(side, arch, ORANGE, 1.6)
        for q in st["strips"]:
            page.line([side(q[0]), side(q[3])], INK, 2.4)
    else:
        split = 470
        axon = View(128, 18).fit(pts, (split, 130, 895, 700))
        page.text(24, 112, "unrolled: the arch laid flat, crown at top", 19, GREY)
        rows = sorted(st["strips"], key=lambda q: -q[0][2])
        longest = max(math.dist(q[0], q[1]) for s2 in states for q in s2["strips"])
        thick = max(1.6, min(3.6, 440.0 / max(len(s2["strips"]) for s2 in states)))
        step = 560.0 / len(rows)
        for i, q in enumerate(rows):
            y = 142 + i * step
            x1 = 40 + 400 * math.dist(q[0], q[1]) / longest
            page.g.rectangle([40 * S, y * S, x1 * S, (y + min(thick, step * 0.6)) * S], fill=LINE)
    page.text(split + 14, 112, "axon", 19, GREY)
    page.curve(axon, arch, ORANGE, 1.6)
    page.faces(axon, st["strips"], FILL, LINE, 0.7)
    if graph:
        page.graph((90, 790, 330, 960), st["curve"], graph[0], graph[1], ytext=graph[3])
        y = 790
        for row in graph[2]:
            page.text(380, y, row, 21, INK)
            y += 34
    if note:
        page.text(24, 714, note, 19, GREY)
    ctrl(page)
    return page.done()


# 1 how many
frames = [gill_page(G["spacing"], s, "1 · How many slats",
                    "one slat every %.2f m  -  %d on this arch" % (s["value"], len(s["strips"])), "front",
                    ctrl=lambda p, v=s["value"]: p.slider("Gill spacing (m)", v, 0.1, 1.0, "%.2f" % v))
          for s in G["spacing"]]
save_gif(ROOT + "/gills/gills-spacing.gif", frames, 450, 2200, bounce=True)

# 2 which are full length
frames = [gill_page(G["rhythm"], s, "2 · Which slats are full length",
                    "every slat" if s["value"] == 1 else "every %s slat" % {2: "2nd", 3: "3rd", 4: "4th", 6: "6th",
                                                                           8: "8th"}[s["value"]],
                    "front", note="the others are 25 to 75 % of the full length",
                    ctrl=lambda p, v=s["value"]: (p.panel("Gill N per bay", [str(v)] * 9, 7),
                                                  p.slider("Gill spacing (m)", 0.18, 0.1, 1.0, "0.18", False)))
          for s in G["rhythm"]]
save_gif(ROOT + "/gills/gills-long-short.gif", frames, 1200, 2400)

# 3 how the short ones grow
frames = [gill_page(G["fade"], s, "3 · Curve for the short slats",
                    NAMES[s["value"]], "front",
                    graph=("X: t, crown → foot",
                           "SEAM FADE EASE (graph)" if s["value"] == "graph (as built)" else s["value"],
                           ["Near the seam the short slats",
                            "grow to full length.",
                            "The curve sets where",
                            "that growth happens."], "Y: e, short → full"),
                    note="spacing opened to 0.30 m so single slats can be read",
                    ctrl=lambda p, v=s["value"]: (p.valuelist("SHORT GILL FADE curve", v),
                                                  p.slider("Gill spacing (m)", 0.3, 0.1, 1.0, "0.30", False)))
          for s in G["fade"]]
save_gif(ROOT + "/gills/gills-fade-curve.gif", frames, 1600)

# 4 tilt
frames = [gill_page(G["tilt"], s, "4 · Curve for the tilt",
                    NAMES[s["value"]], "elev",
                    graph=("X: t, crown → foot",
                           "TILT EASE (graph)" if s["value"] == "graph (as built)" else s["value"],
                           ["0: the slat lies flat on the arch",
                            "     (closed)",
                            "1: the slat is horizontal and",
                            "     pushed into the hall (open)"], "Y: e, closed → open"),
                    note="spacing opened to 0.50 m so single slats can be read",
                    ctrl=lambda p, v=s["value"]: (p.valuelist("GILL TILT curve", v),
                                                  p.slider("Gill spacing (m)", 0.5, 0.1, 1.0, "0.50", False)))
          for s in G["tilt"]]
save_gif(ROOT + "/gills/gills-tilt-curve.gif", frames, 1600)


# ------------------------------------------------------------------ stair
def mix(a, b, f):
    return tuple(int(x + (y - x) * f) for x, y in zip(a, b))


B = data("build")
GREEN = (58, 128, 78)


def stair_page(states, st, title, value, ctrl, turn):
    page = Page(1100)
    page.title(title, value)
    arch = ST["arch"]
    low = [p for s in states for q in s["strips"] for p in q]
    axon = View(52, 16).fit(arch + low + [p for q in B["above_stair"] for p in q], (500, 130, 895, 730))
    plan = View(0, 90).fit(low, (20, 140, 450, 560), pad=14)
    strips = sorted(st["strips"], key=lambda q: -q[0][2])          # top first
    n = len(strips)
    curve = st["curve"]
    pole = st["pole"]
    base = pole[0]
    page.text(24, 112, "plan (looking down), light: top, dark: foot", 19, GREY)
    for i, q in enumerate(reversed(strips)):                        # foot first, top drawn last
        f = 1 - i / float(n - 1)
        xy = [plan(p) for p in q]
        page.g.polygon(xy, fill=mix((120, 78, 44), (238, 222, 192), 1 - f))
        page.line(xy + [xy[0]], LINE, 0.8)

    def far(q):
        return max(q[:2], key=lambda p: math.hypot(p[0] - base[0], p[1] - base[1]))

    u0 = sub(far(strips[0]), base)
    a0 = math.atan2(u0[1], u0[0])
    probe = far(strips[n // 2])
    d = math.atan2(probe[1] - base[1], probe[0] - base[0]) - a0
    sign = 1.0 if (d + math.pi) % (2 * math.pi) - math.pi >= 0 else -1.0
    picks = [(int(round(q * (n - 1))), c) for q, c in ((0.25, BLUE), (0.5, ORANGE), (0.75, (132, 70, 150)))]
    marks = []
    for k, color in picks:
        t, e = curve[k + 1]                                         # curve value 0 is the top edge, above slat one
        end = far(strips[k])
        r = math.hypot(end[0] - base[0], end[1] - base[1])
        ang = a0 + sign * math.radians(turn * (t - curve[1][1]))                  # where a true helicoid would put it
        ghost = [base[0] + r * math.cos(ang), base[1] + r * math.sin(ang), end[2]]
        page.dashed(plan, [base, ghost], color, 1.8, 6, 5)
        page.line([plan([base[0], base[1], end[2]]), plan(end)], color, 3.6)
        marks.append((t, e, color))
    page.dot(plan(base), 6, INK)

    page.text(500, 112, "axon", 19, GREY)
    page.faces(axon, B["above_stair"], (206, 198, 188), None)
    page.curve(axon, arch, ORANGE, 1.6)
    page.curve(axon, pole, ORANGE, 1.6)
    page.faces(axon, strips, FILL, LINE, 0.7)
    for k, color in picks:
        page.faces(axon, [strips[k]], color, None, lo=0.9)
    top = max(pole, key=lambda p: p[2])
    y = axon(top)[1] / S
    for x in range(500, 884, 14):
        page.line([(x * S, y * S), ((x + 7) * S, y * S)], GREY, 1.4)
    page.text(892, y - 26, "top gills (grey)", 17, GREY, anchor="ra")
    page.text(892, y + 6, "stair starts, 8.12 m", 17, INK, anchor="ra")

    y = 574
    page.text(24, y, "colour: this design    dashed: true helicoid", 19, INK)
    for j, (t, e, color) in enumerate(marks):
        yy = y + 30 + 28 * j
        page.line([(24 * S, (yy + 13) * S), (52 * S, (yy + 13) * S)], color, 4)
        page.text(62, yy, "t = %.2f:  e = %.2f,  θ = %d°   (helicoid %d°)"
                  % (t, e, round(turn * e), round(turn * t)), 19, color)

    v = st.get("value")
    named = v if isinstance(v, str) and v != "graph (as built)" else "STAIR EASE (Bezier)"
    page.graph((90, 790, 330, 960), curve, "X: t, top → floor", named, ytext="Y: e, share of turn")
    for t, e, color in marks:
        page.dot(((90 + t * 240) * S, (960 - min(max(e, 0), 1) * 170) * S), 6, color)
    early = min(curve, key=lambda p: abs(p[0] - 0.25))[1]
    worst = max(abs(e - t) for t, e in curve)
    if worst < 0.001:
        says = ["e = t: the turn is even all the way down.", "This is a true helicoid."]
    elif early < 0.25:
        says = ["Under the diagonal at the top: it starts", "straighter and eases into the helicoid."]
    else:
        says = ["Over the diagonal at the top: it twists", "fast first, then settles."]
    page.text(380, 776, "helicoid with an easing curve", 21, INK, True)
    page.text(380, 810, "θ = %d° × e" % round(turn), 23, ORANGE, True)
    page.text(380, 844, "x = r cos θ     y = r sin θ", 21, INK)
    page.text(380, 874, "z = 8.12 × (1 − t)", 21, INK)
    for k, row in enumerate(says):
        page.text(380, 920 + 30 * k, row, 21, INK)
    page.text(24, 1014, "r runs along each slat, out from the pole.", 19, GREY)
    ctrl(page)
    return page.done()


frames = [stair_page(ST["turn"], s, "5 · Stair: how far it turns", "%d degrees from top to foot" % s["value"],
                     lambda p, v=s["value"]: (p.panel("Stair turn per frame (deg)", [str(v)] * 9, 4),
                                              p.valuelist("STAIR TURN curve", "graph (as built)", False)), s["value"])
          for s in ST["turn"]]
save_gif(ROOT + "/gills/stair-turn.gif", frames, 420, 2200, bounce=True)
frames = [stair_page(ST["ease"], s, "6 · Stair: the curve", NAMES[s["value"]],
                     lambda p, v=s["value"]: (p.valuelist("STAIR TURN curve", v),
                                              p.panel("Stair turn per frame (deg)", ["135"] * 9, 4, False)), 135)
          for s in ST["ease"]]
save_gif(ROOT + "/gills/stair-easing.gif", frames, 1600)

