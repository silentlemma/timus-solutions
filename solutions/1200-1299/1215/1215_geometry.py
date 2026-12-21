import sys
from math import isqrt

THOUSANDTHS = 1000


def scaled_square(px, py, ax, ay, bx, by):
    dx, dy = bx - ax, by - ay
    t = (px - ax) * dx + (py - ay) * dy
    length2 = dx * dx + dy * dy
    scale = (4 * THOUSANDTHS) ** 2  # Each unit is half a thousandth of the diameter.
    if t <= 0:
        return scale * ((px - ax) ** 2 + (py - ay) ** 2)
    if t >= length2:
        return scale * ((px - bx) ** 2 + (py - by) ** 2)
    cross = (px - ax) * dy - (py - ay) * dx
    return scale * cross**2 // length2


def main():
    it = iter(sys.stdin.read().split())
    px, py, n = int(next(it)), int(next(it)), int(next(it))
    pts = [(int(next(it)), int(next(it))) for _ in range(n)]
    edges = [(pts[i], pts[(i + 1) % n]) for i in range(n)]
    # inside a counterclockwise polygon the point is left of every edge
    if all((bx - ax) * (py - ay) - (by - ay) * (px - ax) >= 0 for (ax, ay), (bx, by) in edges):
        print("0.000")
        return
    best = min(scaled_square(px, py, ax, ay, bx, by) for (ax, ay), (bx, by) in edges)
    # The low bit of the integer root decides whether to round up.
    answer = (isqrt(best) + 1) // 2
    print(f"{answer // THOUSANDTHS}.{answer % THOUSANDTHS:03d}")


main()
