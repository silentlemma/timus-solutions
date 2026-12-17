"""Checker: the printed time must match the time of the printed route,
walking from A to the first station, riding between linked stations,
walking between unlinked ones and walking from the last station to B;
and it must equal the reference's time. Both comparisons allow 1e-6 times max(1, reference time)."""

import sys
from fractions import Fraction
from math import hypot, isfinite

TOL = 1e-6
# Even the full diagonal at speed 0.5 fits when time is measured in units of eight.
SCALE = 8


def fail(reason):
    print(reason)
    sys.exit(1)


def read_input(path):
    data = open(path).read().split()
    walk, metro, n = Fraction(data[0]), Fraction(data[1]), int(data[2])
    # Subtract exact decimal coordinates before rounding the small displacements for hypot.
    pts = [(Fraction(data[3 + 2 * i]), Fraction(data[4 + 2 * i])) for i in range(n)]
    pos = 3 + 2 * n
    linked = set()
    while True:
        a, b = int(data[pos]), int(data[pos + 1])
        pos += 2
        if a == 0 and b == 0:
            break
        linked |= {(a, b), (b, a)}
    a = (Fraction(data[pos]), Fraction(data[pos + 1]))
    b = (Fraction(data[pos + 2]), Fraction(data[pos + 3]))
    return walk, metro, pts, linked, a, b


def read_answer(path, n):
    try:
        tokens = open(path).read().split()
        time = float(tokens[0])
        count = int(tokens[1])
        route = [int(t) for t in tokens[2:]]
    except (ValueError, IndexError):
        fail("expected a time, a count and station numbers")
    if not isfinite(time):
        fail("the printed time must be finite")
    if count != len(route) or any(not 1 <= s <= n for s in route):
        fail("the route does not match its count or names a missing station")
    return time, route


def main():
    inp, ans, output = sys.argv[1:4]
    walk, metro, pts, linked, a, b = read_input(inp)
    best, _ = read_answer(ans, len(pts))
    time, route = read_answer(output, len(pts))
    places = [a] + [pts[s - 1] for s in route] + [b]
    stops = [0] + route + [0]
    total = 0.0
    for i in range(len(places) - 1):
        (x1, y1), (x2, y2) = places[i], places[i + 1]
        speed = metro if (stops[i], stops[i + 1]) in linked else walk
        try:
            total += hypot((x2 - x1) / (speed * SCALE), (y2 - y1) / (speed * SCALE))
        except OverflowError:
            fail("the route time exceeds the finite range")
    slack = TOL * max(1.0, best)
    if not isfinite(total) or abs(total - time / SCALE) > slack / SCALE:
        fail("the printed time does not match the route")
    if abs(time - best) > slack:
        fail("time %.9f, expected %.9f" % (time, best))


if __name__ == "__main__":
    main()
