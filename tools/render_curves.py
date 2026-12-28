"""One sheet with every curve used or offered, plotted from the values the files computed."""
import sys
from draw import *
from formulas_lib import F, load

G, S, K = load("gills"), load("stair"), load("skins")
start = K["design"]["start"]


def states(lst, name):
    return [s for s in lst if s["value"] == name][0]


built = "graph (as built)"
cells = [
    ("smoothstep", ["e = t² (3 − 2t)"], states(G["tilt"], built)["curve"], "design: gill tilt, short slats"),
    ("Sine", ["e = (1 − cos πt) / 2"], sorted((max(0, (t - start) / (1 - start)), e) for t, e in
                                              zip(states(K["ease"], built)["t"], states(K["ease"], built)["e"])),
     "design: spiral"),
    ("Bézier", ["drawn in the Graph Mapper,", "no short formula"], states(S["ease"], built)["curve"],
     "design: stair"),
]
for name, text in (("LinearInOut", ["e = t"]), ("QuadEaseIn", ["e = t²"]), ("QuadEaseOut", ["e = t (2 − t)"]),
                   ("CubicEaseInOut", ["t < ½:  e = 4t³", "else:  e = 1 − (2 − 2t)³ / 2"]),
                   ("CircularEaseIn", ["e = 1 − √(1 − t²)"]),
                   ("ExponentialEaseInOut", ["t < ½:  e = 2^(20t − 10) / 2", "else:  e = 1 − 2^(10 − 20t) / 2",
                                             "(0 and 1 at the ends)"])):
    pts = [(i / 100.0, F[name](i / 100.0)) for i in range(101)]
    cells.append((name, text, pts, "in the curve lists"))

page = Page(1110)
page.text(24, 16, "The curves", 32, INK, True)
page.text(24, 64, "t: position along the part, 0 to 1     e: how much of the change happens there", 22, ORANGE)
for i, (name, text, pts, use) in enumerate(cells):
    x, y = 30 + 290 * (i % 3), 108 + 334 * (i // 3)
    design = use.startswith("design")
    page.text(x, y, name, 22, INK, True)
    page.text(x, y + 30, use, 17, ORANGE if design else GREY, design)
    page.graph((x, y + 84, x + 240, y + 244), pts, "", "")
    page.text(x, y + 60, "e", 17, GREY)
    page.text(x + 240, y + 246, "t", 17, GREY, anchor="ra")
    for k, row in enumerate(text):
        page.text(x, y + 262 + 21 * k, row, 17, INK)
page.done().save(sys.argv[1])
