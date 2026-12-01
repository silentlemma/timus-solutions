"""Checker: YES exactly when expected; otherwise NO and a triangle A2 B2
C2 with |A2B2| = |A1B1|, |B2C2| = |B1C1| and the same angle at A, not
congruent to the given one, not degenerate, coordinates within 1000."""

import math
import sys
import tempfile
from pathlib import Path

EPS = 1e-6
LIMIT = 1000
POINTS = 3


class Bad(Exception):
    pass


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def angle(a, b, c):
    u = (b[0] - a[0], b[1] - a[1])
    v = (c[0] - a[0], c[1] - a[1])
    return math.atan2(abs(u[0] * v[1] - u[1] * v[0]), u[0] * v[0] + u[1] * v[1])


def check(source, expected, output):
    w = [int(x) for x in open(source).read().split()]
    a1, b1, c1 = (w[0], w[1]), (w[2], w[3]), (w[4], w[5])
    want = open(expected).read().split()[0]
    got = open(output).read().split()
    if not got or got[0] != want:
        raise Bad("expected %s" % want)
    if want == "YES":
        if len(got) != 1:
            raise Bad("extra output after YES")
        return
    if len(got) != 1 + 2 * POINTS:
        raise Bad("expected three points after NO")
    v = [float(x) for x in got[1:]]
    if not all(math.isfinite(x) for x in v):
        raise Bad("coordinates must be finite")
    if any(abs(x) > LIMIT + EPS for x in v):
        raise Bad("a coordinate is beyond 1000")
    a2, b2, c2 = (v[0], v[1]), (v[2], v[3]), (v[4], v[5])
    if abs(dist(a2, b2) - dist(a1, b1)) > EPS or abs(dist(b2, c2) - dist(b1, c1)) > EPS:
        raise Bad("the sides differ")
    if abs(angle(a2, b2, c2) - angle(a1, b1, c1)) > EPS:
        raise Bad("the angles at A differ")
    area = abs((b2[0] - a2[0]) * (c2[1] - a2[1]) - (b2[1] - a2[1]) * (c2[0] - a2[0]))
    if area < EPS:
        raise Bad("the triangle is degenerate")
    if abs(dist(a2, c2) - dist(a1, c1)) < EPS:
        raise Bad("the triangle is congruent to the given one")


def self_test():
    """Reject non-finite coordinates before any geometric comparison."""
    good = "NO 0 0 3 4 2 0"
    values = good.split()[1:]
    cases = [(good, True), ("NO 0 0 -4 3 0 2", True)]
    for index in range(2 * POINTS):
        changed = values.copy()
        changed[index] = "nan"
        cases.append(("NO " + " ".join(changed), False))
    for invalid in ("nan", "NaN", "inf", "-inf", "Infinity", "-Infinity", "1e309"):
        cases.append(("NO " + " ".join([invalid] * (2 * POINTS)), False))
    cases.extend(
        [
            ("NO 0 0 3 4 4 0", False),
            ("NO 0 0 3 4 0 0", False),
            ("NO 0 0 3 4 1001 0", False),
            (good + " 0", False),
            ("YES", False),
        ]
    )
    groups = [
        ("0 0\n3 4\n4 0\n", "NO\n", cases),
        (
            "0 0\n-3 2\n5 0\n",
            "YES\n",
            [("YES", True), ("  YES \n\n", True), ("YES nan", False), (good, False)],
        ),
    ]
    checked = 0
    with tempfile.TemporaryDirectory() as directory:
        paths = [Path(directory) / name for name in ("input", "expected", "output")]
        for source, expected, outputs in groups:
            paths[0].write_text(source, encoding="utf-8")
            paths[1].write_text(expected, encoding="utf-8")
            for output, accepted in outputs:
                paths[2].write_text(output, encoding="utf-8")
                try:
                    check(*map(str, paths))
                    actual = True
                except (Bad, ValueError):
                    actual = False
                assert actual == accepted, repr(output)
                checked += 1
    print("%d checker regression cases passed" % checked)


def main():
    if sys.argv[1:] == ["--self-test"]:
        self_test()
        return
    try:
        check(*sys.argv[1:4])
    except Bad as e:
        print(e)
        sys.exit(1)


main()
