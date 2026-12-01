"""Checker: N points with coordinates within 1000 in absolute value, every
two farther apart than 1, and the wires of the tree drawn as segments
that meet only at a shared end."""

import re
import sys
from fractions import Fraction

LIMIT = 1000
DECIMAL = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?\Z")


def fail(reason):
    print(reason)
    sys.exit(1)


def coordinate(token):
    """Keep finite decimal coordinates exact; integral values use fast integer arithmetic."""
    if DECIMAL.fullmatch(token) is None:
        fail("not a finite decimal coordinate")
    value = Fraction(token)
    return value.numerator if value.denominator == 1 else value


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def on_segment(p, a, b):
    return (
        cross(a, b, p) == 0
        and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
        and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
    )


def meet(a, b, c, d):
    """True if segments ab and cd have a common point."""
    d1, d2 = cross(c, d, a), cross(c, d, b)
    d3, d4 = cross(a, b, c), cross(a, b, d)
    if ((d1 > 0 and d2 < 0) or (d1 < 0 and d2 > 0)) and (
        (d3 > 0 and d4 < 0) or (d3 < 0 and d4 > 0)
    ):
        return True
    return on_segment(a, c, d) or on_segment(b, c, d) or on_segment(c, a, b) or on_segment(d, a, b)


def main():
    inp, _, output = sys.argv[1:4]
    words = open(inp).read().split()
    n = int(words[0])
    edges = [(int(words[1 + 2 * i]) - 1, int(words[2 + 2 * i]) - 1) for i in range(n - 1)]
    got = open(output).read().split()
    if len(got) != 2 * n:
        fail("expected %d numbers, got %d" % (2 * n, len(got)))
    try:
        pts = [(coordinate(got[2 * i]), coordinate(got[2 * i + 1])) for i in range(n)]
    except ValueError:
        fail("not a number")
    for i, (x, y) in enumerate(pts):
        if abs(x) > LIMIT or abs(y) > LIMIT:
            fail("point %d is out of bounds" % (i + 1))
    for i in range(n):
        xi, yi = pts[i]
        for j in range(i + 1, n):
            dx, dy = xi - pts[j][0], yi - pts[j][1]
            if dx * dx + dy * dy <= 1:
                fail("points %d and %d are too close" % (i + 1, j + 1))
    for i in range(len(edges)):
        a, b = edges[i]
        for j in range(i + 1, len(edges)):
            c, d = edges[j]
            shared = {a, b} & {c, d}
            if shared:
                # the other ends must not lie on the other wire
                s = shared.pop()
                p = b if a == s else a
                q = d if c == s else c
                if on_segment(pts[p], pts[s], pts[q]) or on_segment(pts[q], pts[s], pts[p]):
                    fail("wires %d and %d overlap" % (i + 1, j + 1))
            elif meet(pts[a], pts[b], pts[c], pts[d]):
                fail("wires %d and %d cross" % (i + 1, j + 1))


def self_test():
    """Run boundary and geometry regressions without adding files outside the test manifest."""
    import subprocess
    import tempfile
    from pathlib import Path

    cases = [
        ("single-origin", "1\n", "0 0\n", True),
        ("nan-x", "1\n", "nan 0\n", False),
        ("nan-y", "1\n", "0 NaN\n", False),
        ("positive-infinity", "1\n", "inf 0\n", False),
        ("negative-infinity", "1\n", "0 -Infinity\n", False),
        ("at-bound", "1\n", "-1000 +1000\n", True),
        ("beyond-bound", "1\n", "1000.000000000000000000001 0\n", False),
        ("negative-beyond-bound", "1\n", "0 -1000.000000000000000000001\n", False),
        ("strict-distance", "2\n1 2\n", "0 0\n1.0000000001 0\n", True),
        ("sub-float-distance", "2\n1 2\n", "0 0\n1.000000000000000000000001 0\n", True),
        ("exact-unit-distance", "2\n1 2\n", "0 0\n1 0\n", False),
        ("below-unit-distance", "2\n1 2\n", "0 0\n.999999999999999999999999 0\n", False),
        ("coincident-points", "2\n1 2\n", "0 0\n0 0\n", False),
        ("scientific-coordinate", "2\n1 2\n", "0 0\n+1.0000000001e0 -0e10\n", True),
        ("shared-endpoint", "3\n1 2\n1 3\n", "0 0\n2 0\n0 2\n", True),
        ("shared-endpoint-overlap", "3\n1 2\n1 3\n", "0 0\n2 0\n4 0\n", False),
        ("shared-endpoint-opposite", "3\n1 2\n1 3\n", "0 0\n-2 0\n2 0\n", True),
        ("crossing", "4\n1 2\n2 3\n3 4\n", "-2 -2\n2 2\n-2 2\n2 -2\n", False),
        (
            "close-parallel",
            "4\n1 2\n2 4\n3 4\n",
            "0 0\n6 0\n2 .00000000000000000001\n8 .00000000000000000001\n",
            True,
        ),
        ("non-decimal-fraction", "1\n", "1/2 0\n", False),
        ("missing-coordinate", "1\n", "0\n", False),
        ("extra-coordinate", "1\n", "0 0 0\n", False),
    ]
    checker = Path(__file__).resolve()
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        input_path, output_path = root / "input.txt", root / "output.txt"
        for name, input_text, output_text, accepted in cases:
            input_path.write_text(input_text, encoding="utf-8")
            output_path.write_text(output_text, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(checker), str(input_path), str(output_path), str(output_path)],
                capture_output=True,
                text=True,
                check=False,
            )
            if result.returncode != (0 if accepted else 1):
                raise AssertionError(name + ": " + result.stdout + result.stderr)
    print("%d checker regressions passed" % len(cases))


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    else:
        main()
