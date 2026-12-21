"""A castle given clockwise: a seed, N, L and a mode. Mode 0 sorts random
points by angle around the middle of the field, which gives a star-shaped
simple polygon, mode 1 puts the points on a circle, mode 2 puts them on
the sides of a rectangle, many of them in a line."""

import math
import random
import sys

LIMIT = 10000


def main():
    seed, n, gap, mode = (int(x) for x in sys.argv[1:5])
    rng = random.Random(seed)
    while True:
        pts = set()
        while len(pts) < n:
            if mode == 1:
                a = rng.uniform(0, 2 * math.pi)
                p = (round(LIMIT * math.cos(a)), round(LIMIT * math.sin(a)))
            elif mode == 2:
                t = rng.randint(-LIMIT, LIMIT)
                p = rng.choice(
                    [(t, -LIMIT // 2), (t, LIMIT // 2), (-LIMIT, t // 2), (LIMIT, t // 2)]
                )
            else:
                p = (rng.randint(-LIMIT, LIMIT), rng.randint(-LIMIT, LIMIT))
            if p != (0, 0):
                pts.add(p)
        order = sorted(pts, key=lambda p: -math.atan2(p[1], p[0]))
        # Every angular gap, including the closing one, must be strictly
        # between zero and pi. Then edges lie in disjoint open sectors
        # except at their shared endpoints.
        if all(order[i - 1][0] * y < order[i - 1][1] * x for i, (x, y) in enumerate(order)):
            break
    lines = ["%d %d" % (n, gap)] + ["%d %d" % p for p in order]
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
