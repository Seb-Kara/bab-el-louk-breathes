import json, math
def load(n): return json.load(open("frames2/%s.json" % n))
pi = math.pi
F = {
 "LinearInOut": lambda t: t,
 "SineEaseInOut": lambda t: (1 - math.cos(pi * t)) / 2,
 "QuadEaseIn": lambda t: t * t,
 "QuadEaseOut": lambda t: t * (2 - t),
 "CubicEaseInOut": lambda t: 4 * t ** 3 if t < .5 else 1 - (2 - 2 * t) ** 3 / 2,
 "CircularEaseIn": lambda t: 1 - math.sqrt(max(0, 1 - t * t)),
 "ExponentialEaseInOut": lambda t: t if t in (0, 1) else (2 ** (20 * t - 10) / 2 if t < .5 else 1 - 2 ** (10 - 20 * t) / 2),
 "smoothstep": lambda t: t * t * (3 - 2 * t),
}
