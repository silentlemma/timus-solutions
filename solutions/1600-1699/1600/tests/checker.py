"""Check stored earliest time and any attaining pair using exact decimal bounds.

An absolute tolerance of 0.0011 allows two independently rounded timestamps.
No NaN/infinity or negative proposal is valid. Pair geometry is exact rational
arithmetic, so huge times and almost tangent misses do not become float ties.
"""

from decimal import Decimal, InvalidOperation
from fractions import Fraction
from pathlib import Path
import sys


TOLERANCE = Fraction(Decimal("0.0011"))
DIMENSIONS = 3
COORDS = 2 * DIMENSIONS


def fail(reason):
    print(reason)
    sys.exit(1)


def exact(token):
    return Fraction(Decimal(token))


def pair_matches(first, second, distance, proposed):
    """Enclose the exact first root between proposed ± tolerance, without sqrt."""
    p = [second[k] - first[k] for k in range(DIMENSIONS)]
    v = [second[k + DIMENSIONS] - first[k + DIMENSIONS] for k in range(DIMENSIONS)]
    a = sum(value * value for value in v)
    b = sum(x * u for x, u in zip(p, v))
    c = sum(value * value for value in p) - distance * distance
    discriminant = b * b - a * c
    if b >= 0 or discriminant < 0:
        return False

    def entered_by(time):
        if time < 0:
            return False
        if a * time >= -b:
            return True
        return (a * time + 2 * b) * time + c <= 0

    lower = proposed - TOLERANCE
    if lower >= 0:
        vertex_order = a * lower + b
        # Before the vertex, a negative polynomial means entry was strictly earlier.
        if vertex_order > 0 or (vertex_order == 0 and discriminant > 0):
            return False
        if vertex_order < 0 and (a * lower + 2 * b) * lower + c < 0:
            return False
    return entered_by(proposed + TOLERANCE)


def main():
    source, expected, output = map(Path, sys.argv[1:4])
    data = source.read_text().split()
    n = int(data[0])
    want = expected.read_text().split()
    got = output.read_text().split()
    if want == ["OK"] or got == ["OK"]:
        if got != want:
            fail("expected %s" % want[0])
        return
    if len(got) != 4 or got[0] != "ALARM!":
        fail("expected ALARM! and a time with a pair")
    try:
        time = Decimal(got[1])
        first, second = int(got[2]), int(got[3])
    except (ValueError, InvalidOperation):
        fail("invalid numeric time or pair")
    if not time.is_finite() or time < 0:
        fail("time must be finite and nonnegative")
    proposed = Fraction(time)
    if abs(proposed - exact(want[1])) > TOLERANCE:
        fail("time differs from the stored earliest time")
    if not (1 <= first <= n and 1 <= second <= n and first != second):
        fail("bad pair")
    objects = [
        [exact(token) for token in data[2 + COORDS * (i - 1) : 2 + COORDS * i]]
        for i in (first, second)
    ]
    if not pair_matches(*objects, exact(data[1]), proposed):
        fail("selected pair does not first meet at that time")


if __name__ == "__main__":
    main()
