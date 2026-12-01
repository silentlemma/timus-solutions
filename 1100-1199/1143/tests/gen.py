"""A convex polygon with n vertices in counter-clockwise order and three
decimals: a seed, n and a mode. Mode 0 takes random points of a circle,
mode 1 of a long thin ellipse, mode 2 a regular polygon, mode 3 a few
points spread over a circle and the rest crowded on a short arc. Mode 4
takes random integer abscissas on the increasing parabola y = x*x/1000;
its minimum spanning tree is a path, which certifies the optimal length."""

import math
import random
import sys

RADIUS = 1000.0
THIN = 0.05
CROWD = 0.3
SCALE = 1000
MAX_BATCHES = 20


def convex_hull(points):
    # Work on the rounded integer lattice: float-turn signs near zero are unsafe.
    pts = sorted({(round(x * SCALE), round(y * SCALE)) for x, y in points})
    if len(pts) <= 1:
        return [(x / SCALE, y / SCALE) for x, y in pts]

    def cross(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    lower, upper = [], []
    for target, sequence in ((lower, pts), (upper, reversed(pts))):
        for p in sequence:
            while len(target) >= 2 and cross(target[-2], target[-1], p) <= 0:
                target.pop()
            target.append(p)
    return [(x / SCALE, y / SCALE) for x, y in lower[:-1] + upper[:-1]]


def sample_points(rng, n, mode):
    if mode == 2:
        angles = [2 * math.pi * k / n for k in range(n)]
    elif mode == 3:
        few = max(1, n // 10)
        angles = [rng.uniform(0, 2 * math.pi) for _ in range(few)]
        angles += [rng.uniform(0, CROWD) for _ in range(n - few)]
    else:
        angles = [rng.uniform(0, 2 * math.pi) for _ in range(n)]
    squash = THIN if mode == 1 else 1.0
    return [
        (round(RADIUS * math.cos(a), 3), round(RADIUS * squash * math.sin(a), 3)) for a in angles
    ]


def main():
    seed, n, mode = (int(x) for x in sys.argv[1:4])
    rng = random.Random(seed)
    if mode == 4:
        xs = sorted(rng.sample(range(1001), n))
        pts = [(x, x * x / 1000) for x in xs]
        shift = rng.randrange(n)
        pts = pts[shift:] + pts[:shift]
        lines = [str(n)] + ["%.3f %.3f" % p for p in pts]
        sys.stdout.write("\n".join(lines) + "\n")
        return
    # Rounding may turn nearby ellipse vertices inward. Keep only a strict
    # convex hull of rounded candidates, then take exactly n vertices in order.
    candidates = []
    for _ in range(MAX_BATCHES):
        candidates.extend(sample_points(rng, 2 * n, mode))
        hull = convex_hull(candidates)
        if len(hull) >= n:
            pts = [hull[k * len(hull) // n] for k in range(n)]
            break
    else:
        raise ValueError("not enough distinct convex vertices after rounding")
    shift = rng.randrange(len(pts))
    pts = pts[shift:] + pts[:shift]
    lines = [str(len(pts))] + ["%.3f %.3f" % p for p in pts]
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
