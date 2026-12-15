"""Checker: a centre on no demon, a radius up to 10000, every demon inside
or on the circle and at least one on it, within 1e-9."""

import re
import sys
from decimal import Decimal, InvalidOperation, localcontext
from pathlib import Path

EPS = Decimal("1e-9")
MOST = 10000


def fail(reason):
    raise ValueError(reason)


def check(data, output):
    data = data.split()
    n = int(data[0])
    demons = [(int(data[1 + 2 * i]), int(data[2 + 2 * i])) for i in range(n)]
    got = output.split()
    if len(got) != 3:
        fail("expected three numbers")
    if not all(
        re.fullmatch(rb"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?", v) for v in got
    ):
        fail("expected decimal coordinates and radius")
    try:
        x, y, r = (Decimal(w.decode("ascii")) for w in got)
    except InvalidOperation:
        fail("not a number")
    if not all(v.is_finite() for v in (x, y, r)):
        fail("not a finite number")
    if r > MOST + EPS or r < 0:
        fail("radius out of range")
    if any((x, y) == (dx, dy) for dx, dy in demons):
        fail("the centre is on a demon")
    # No feasible centre is farther than the radius from every input point.
    if max(x.copy_abs(), y.copy_abs()) > 12000:
        fail("centre outside feasible region")
    with localcontext() as context:
        context.prec = 60
        dists = [((x - dx) ** 2 + (y - dy) ** 2).sqrt() for dx, dy in demons]
        if max(dists) > r + EPS:
            fail("a demon stays outside the ring")
        if min(abs(d - r) for d in dists) > EPS:
            fail("no demon is hit by the ring")


if __name__ == "__main__":
    try:
        check(Path(sys.argv[1]).read_bytes(), Path(sys.argv[3]).read_bytes())
    except ValueError as error:
        print(error)
        sys.exit(1)
    print("All points covered with boundary contact")
