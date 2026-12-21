"""Check the integer wall length against the unrounded geometric optimum."""

import sys
from math import isqrt
from pathlib import Path


def chain(points):
    result = []
    for x, y in points:
        while len(result) > 1:
            (a, b), (c, d) = result[-2:]
            if (c - a) * (y - b) > (d - b) * (x - a):
                break
            result.pop()
        result.append((x, y))
    return result[:-1]


def atan_bounds(divisor, scale):
    """Bound scale * atan(1/divisor) using its alternating series."""
    low = high = 0
    power = divisor
    k = 0
    while True:
        term = scale // ((2 * k + 1) * power)
        if k % 2:
            low -= term + 1
            high -= term
        else:
            low += term
            high += term + 1
        # The entire remaining tail starting at this term lies between
        # zero and the term, already enclosed when its magnitude is < 1.
        if not term:
            return low, high
        power *= divisor * divisor
        k += 1


def accepts(data, output):
    words = output.split()
    if len(words) != 1:
        return False
    token = words[0].removeprefix(b"+")
    if not token.isdigit():
        return False
    digits = token.lstrip(b"0") or b"0"
    # The perimeter is at most that of the bounding square plus 2000 pi.
    if len(digits) > 5:
        return False
    answer = int(digits)
    _, gap, *coords = map(int, data.split())
    points = sorted(zip(coords[::2], coords[1::2]))
    hull = chain(points) + chain(reversed(points))
    squares = [(x - a) ** 2 + (y - b) ** 2 for (x, y), (a, b) in zip(hull, hull[1:] + hull[:1])]
    scale = 10**12
    while True:
        # Machin's identity bounds pi without rounding the reference output.
        a, b = atan_bounds(5, scale)
        c, d = atan_bounds(239, scale)
        perimeter = sum(isqrt(s * scale * scale) for s in squares)
        low = perimeter + 2 * gap * (16 * a - 4 * d)
        high = perimeter + len(squares) + 2 * gap * (16 * b - 4 * c)
        left = (3 * answer - 2) * scale
        right = (3 * answer + 2) * scale
        if left <= 3 * low and 3 * high <= right:
            return True
        if right < 3 * low or left > 3 * high:
            return False
        # Refine only when a bound straddles the eight-inch threshold.
        # The length contains a nonzero multiple of pi plus algebraic
        # edge lengths, so it cannot equal a rational threshold.
        scale *= scale


if __name__ == "__main__":
    source, _, candidate = sys.argv[1:4]
    if not accepts(Path(source).read_bytes(), Path(candidate).read_bytes()):
        print("expected one integer within eight inches of the shortest wall")
        sys.exit(1)
