"""Small line-drawing kit: orthographic views, painter shading, graphs, GIF writing (2x supersampled)."""
import json
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersampling
W = 900                    # final width
INK, GREY, PALE = (38, 33, 28), (135, 130, 124), (222, 218, 212)
ORANGE, BLUE, FILL, LINE = (196, 96, 28), (62, 104, 150), (224, 204, 170), (92, 76, 60)
HERE = os.path.dirname(os.path.abspath(__file__))


def data(name, folder="frames2"):
    with open(os.path.join(HERE, folder, name + ".json"), encoding="utf-8") as f:
        return json.load(f)


def font(size, bold=False):
    return ImageFont.truetype(r"C:\Windows\Fonts\%s.ttf" % ("segoeuib" if bold else "segoeui"), size * S)


def sub(a, b):
    return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def unit(a):
    n = math.sqrt(dot(a, a)) or 1.0
    return [a[0] / n, a[1] / n, a[2] / n]


class View:
    """az/el = where the camera stands, in degrees. el=90 is a plan (north up)."""

    def __init__(self, az, el):
        if el >= 89.9:
            self.d, self.r, self.u = [0, 0, -1], [1, 0, 0], [0, 1, 0]
        else:
            a, e = math.radians(az), math.radians(el)
            self.d = [-math.cos(e) * math.cos(a), -math.cos(e) * math.sin(a), -math.sin(e)]
            self.r = unit(cross(self.d, [0, 0, 1]))
            self.u = cross(self.r, self.d)
        self.s, self.ox, self.oy = 1.0, 0.0, 0.0

    def fit(self, points, box, pad=10):
        x0, y0, x1, y1 = [v * S for v in box]
        us = [dot(p, self.r) for p in points]
        vs = [dot(p, self.u) for p in points]
        w, h = (max(us) - min(us)) or 1e-6, (max(vs) - min(vs)) or 1e-6
        self.s = min((x1 - x0 - 2 * pad * S) / w, (y1 - y0 - 2 * pad * S) / h)
        self.ox = (x0 + x1) / 2 - self.s * (max(us) + min(us)) / 2
        self.oy = (y0 + y1) / 2 + self.s * (max(vs) + min(vs)) / 2
        return self

    def __call__(self, p):
        return (self.ox + self.s * dot(p, self.r), self.oy - self.s * dot(p, self.u))

    def depth(self, p):
        return dot(p, self.d)


class Page:
    def __init__(self, height):
        self.h = height
        self.im = Image.new("RGB", (W * S, height * S), "white")
        self.g = ImageDraw.Draw(self.im)
        self.ctrl = []

    def text(self, x, y, s, size=22, color=INK, bold=False, anchor="la"):
        self.g.text((x * S, y * S), s, font=font(size, bold), fill=color, anchor=anchor)

    def width(self, s, size=22, bold=False):
        return font(size, bold).getlength(s) / S

    def title(self, what, value):
        self.text(24, 16, what, 32, INK, True)
        self.text(24, 62, value, 26, ORANGE)

    def line(self, pts, color=INK, width=1.6):
        if len(pts) > 1:
            self.g.line(pts, fill=color, width=max(1, int(round(width * S))), joint="curve")

    def curve(self, view, pts, color=INK, width=1.6):
        self.line([view(p) for p in pts], color, width)

    def dashed(self, view, pts, color=GREY, width=1.6, dash=9, gap=7):
        xy = [view(p) for p in pts]
        on, left = True, dash * S
        for a, b in zip(xy, xy[1:]):
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            t = 0.0
            while L - t > 1e-6:
                step = min(left, L - t)
                if on:
                    p = [a[k] + (b[k] - a[k]) * t / L for k in (0, 1)]
                    q = [a[k] + (b[k] - a[k]) * (t + step) / L for k in (0, 1)]
                    self.line([tuple(p), tuple(q)], color, width)
                t += step
                left -= step
                if left <= 1e-6:
                    on = not on
                    left = (dash if on else gap) * S

    def dot(self, xy, r=4, color=INK):
        x, y = xy
        self.g.ellipse([x - r * S, y - r * S, x + r * S, y + r * S], fill=color)

    def faces(self, view, polys, base=FILL, edge=None, width=0.8, light=(-0.35, -0.45, 0.82), lo=0.55):
        L = unit([light[0] * view.r[k] + light[1] * -view.u[k] + light[2] * -view.d[k] for k in range(3)])
        todo = []
        for poly in polys:
            n = unit(cross(sub(poly[1], poly[0]), sub(poly[-1], poly[0])))
            if dot(n, view.d) > 0:
                n = [-n[0], -n[1], -n[2]]
            k = lo + (1 - lo) * max(0.0, dot(n, L))
            col = tuple(min(255, int(c * k)) for c in base)
            todo.append((sum(view.depth(p) for p in poly) / len(poly), [view(p) for p in poly], col))
        todo.sort(key=lambda t: -t[0])
        for _, xy, col in todo:
            self.g.polygon(xy, fill=col)
            if edge:
                self.line(xy + [xy[0]], edge, width)
            else:
                self.g.line(xy + [xy[0]], fill=col, width=1)

    def vtext(self, x, cy, s, size=19, color=GREY):
        """Text reading upwards, centred on cy."""
        f = font(size)
        tile = Image.new("RGBA", (int(f.getlength(s)) + 4 * S, int(size * 1.5 * S)), (255, 255, 255, 0))
        ImageDraw.Draw(tile).text((2 * S, 0), s, font=f, fill=color + (255,))
        tile = tile.rotate(90, expand=True)
        self.im.paste(tile, (int(x * S), int(cy * S - tile.height / 2)), tile)

    def graph(self, box, pts, xlabel, ylabel, color=ORANGE, ytext=None):
        x0, y0, x1, y1 = box
        self.g.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], outline=PALE, width=2 * S)
        self.line([(x0 * S, y1 * S), (x1 * S, y0 * S)], PALE, 1.4)
        self.line([(x * S, y * S) for x, y in
                   ((x0 + min(max(t, 0), 1) * (x1 - x0), y1 - min(max(e, 0), 1) * (y1 - y0)) for t, e in pts)],
                  color, 3.2)
        self.text(x0, y1 + 8, xlabel, 19, GREY)
        self.text(x0, y0 - 30, ylabel, 19, GREY)
        if ytext:                                          # both axes named, 0 and 1 marked
            self.text(x0 - 6, y0 - 2, "1", 17, GREY, anchor="ra")
            self.text(x0 - 6, y1, "0", 17, GREY, anchor="rs")
            self.text(x1, y1 + 8, "1", 17, GREY, anchor="ra")
            self.vtext(x0 - 46, (y0 + y1) / 2, ytext)

    def box(self, x0, y0, x1, y1, fill, outline=None, r=6):
        self.g.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], r * S, fill=fill, outline=outline, width=S)

    # Grasshopper controls: the name is the one in the .gh file; orange = moving, grey = held
    def slider(self, name, value, lo, hi, text, moving=True):
        self.ctrl.append(("slider", name, moving, (value, lo, hi, text)))

    def valuelist(self, name, selected, moving=True):
        self.ctrl.append(("list", name, moving, selected))

    def panel(self, name, values, hot, moving=True):
        self.ctrl.append(("panel", name, moving, (values, hot)))

    def _controls(self, top):
        nw = max(self.width(c[1], 19, True) for c in self.ctrl) + 24
        for k, (kind, name, moving, v) in enumerate(self.ctrl):
            y = top + 4 + 46 * k
            self.box(24, y, 24 + nw, y + 36, (58, 58, 58) if moving else (168, 166, 162))
            self.text(36, y + 18, name, 19, "white", True, "lm")
            x = 24 + nw + 8
            strong = INK if moving else GREY
            if kind == "slider":
                value, lo, hi, text = v
                end = 780
                self.box(x, y, end, y + 36, (244, 243, 240), PALE)
                a, b = x + 16, end - 96
                self.line([(a * S, (y + 18) * S), (b * S, (y + 18) * S)], (170, 166, 160), 2)
                kx = a + (b - a) * min(max((value - lo) / float(hi - lo), 0), 1)
                self.g.polygon([(kx * S, (y + 7) * S), ((kx + 11) * S, (y + 18) * S), (kx * S, (y + 29) * S),
                                ((kx - 11) * S, (y + 18) * S)], fill=ORANGE if moving else (150, 146, 140))
                self.text(end - 14, y + 18, text, 21, strong, True, "rm")
            elif kind == "list":
                end = 780
                self.box(x, y, end, y + 36, (244, 243, 240), ORANGE if moving else PALE)
                self.text(x + 14, y + 18, v, 21, strong, moving, "lm")
                self.g.polygon([((end - 28) * S, (y + 14) * S), ((end - 12) * S, (y + 14) * S),
                                ((end - 20) * S, (y + 24) * S)], fill=strong)
            else:
                values, hot = v
                end = 780
                self.box(x, y, end, y + 36, (252, 240, 168) if moving else (240, 238, 226), (196, 182, 110))
                step = (end - x - 12) / float(len(values))
                for i, val in enumerate(values):
                    cx = x + 6 + step * (i + 0.5)
                    if i == hot:
                        self.box(cx - step / 2 + 1, y + 4, cx + step / 2 - 1, y + 32, ORANGE if moving else GREY, r=4)
                    self.text(cx, y + 18, val, 18, "white" if i == hot else strong, i == hot, "mm")
            self.text(792, y + 18, "moving" if moving else "held", 19, ORANGE if moving else GREY, moving, "lm")

    def done(self):
        if self.ctrl:
            band = 46 * len(self.ctrl) + 14
            out = Image.new("RGB", (W * S, (self.h + band) * S), "white")
            out.paste(self.im.crop((0, 0, W * S, 100 * S)), (0, 0))
            out.paste(self.im.crop((0, 100 * S, W * S, self.h * S)), (0, (100 + band) * S))
            self.im, self.g, self.h = out, ImageDraw.Draw(out), self.h + band
            self._controls(102)
            self.ctrl = []
        return self.im.resize((W, self.h), Image.LANCZOS)


def save_gif(path, frames, ms, hold=None, bounce=False):
    times = list(ms) if isinstance(ms, (list, tuple)) else [ms] * len(frames)
    if hold:
        times[-1] = hold
    frames = list(frames)
    if bounce:
        frames += frames[-2:0:-1]
        times += times[-2:0:-1]
    sheet = Image.new("RGB", (W, frames[0].height * 4))
    for k in range(4):
        sheet.paste(frames[k * (len(frames) - 1) // 3], (0, k * frames[0].height))
    keys = [INK, ORANGE, BLUE, (58, 128, 78), (132, 70, 150), (240, 180, 60)]
    g = ImageDraw.Draw(sheet)
    for k, c in enumerate(keys):
        g.rectangle([k * 150, sheet.height - 120, k * 150 + 149, sheet.height - 1], fill=c)
    pal = sheet.quantize(colors=128)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    q[0].save(path, save_all=True, append_images=q[1:], duration=times, loop=0, optimize=True)
    print(os.path.basename(path), frames[0].size, len(q), "frames %.2f MB" % (os.path.getsize(path) / 1e6))
