import math
import sys
from fractions import Fraction


LIMB_DIGITS = 9
MILLISECONDS = 1000


def decimal_parts(token):
    mantissa, separator, power = token.lower().partition(b"e")
    negative = mantissa.startswith(b"-")
    mantissa = mantissa.lstrip(b"+-")
    whole, _, fraction = mantissa.partition(b".")
    exponent = (int(power) if separator else 0) - len(fraction)
    digits = (whole + fraction).lstrip(b"0")
    if not digits:
        return 0, 0
    trimmed = digits.rstrip(b"0")
    exponent += len(digits) - len(trimmed)
    value = 0
    for start in range(0, len(trimmed), LIMB_DIGITS):
        chunk = trimmed[start : start + LIMB_DIGITS]
        value = value * 10 ** len(chunk) + int(chunk)
    return (-value if negative else value), exponent


def fraction_token(token):
    coefficient, exponent = decimal_parts(token)
    return Fraction(coefficient * 10 ** max(exponent, 0), 10 ** max(-exponent, 0))


def compare_rational(root, numerator, denominator):
    """Sign of first root minus numerator/denominator, with denominator>0."""
    a, b, c = root
    if numerator < 0:
        return 1
    vertex = a * numerator + b * denominator
    if vertex >= 0:
        return 0 if vertex == 0 and b * b == a * c else -1
    value = (a * numerator + 2 * b * denominator) * numerator + c * denominator**2
    return (value > 0) - (value < 0)


def compare_roots(left, right):
    """Compare smaller roots exactly by eliminating the quadratic term."""
    a, b, c = left
    aa, bb, cc = right
    if compare_rational(right, -b, a) > 0:
        return -1
    slope = 2 * (b * aa - a * bb)
    intercept = c * aa - a * cc
    if slope == 0:
        return (intercept > 0) - (intercept < 0)
    if slope > 0:
        return compare_rational(right, -intercept, slope)
    return -compare_rational(right, intercept, -slope)


def floor_time(root, scale):
    a, b, c = root
    discriminant = b * b - a * c
    # Rounding sqrt downward can raise this quotient by at most one.
    value = (-b * scale - math.isqrt(discriminant * scale * scale)) // a
    return value - (compare_rational(root, value, scale) < 0)


def time_text(root):
    # Half-up rounding at a half millisecond, with no floating conversion.
    millis = (floor_time(root, 2 * MILLISECONDS) + 1) // 2
    whole, fraction = divmod(millis, MILLISECONDS)
    # Avoid Python's decimal int/string digit cap for a very large time.
    chunks = []
    while whole >= 10**9:
        whole, chunk = divmod(whole, 10**9)
        chunks.append(f"{chunk:09d}")
    return str(whole) + "".join(reversed(chunks)) + f".{fraction:03d}"


def read_objects():
    size, distance = sys.stdin.buffer.readline().split()
    distance = fraction_token(distance)
    rows = [
        tuple(map(fraction_token, sys.stdin.buffer.readline().split())) for _ in range(int(size))
    ]
    scale = distance.denominator
    for row in rows:
        scale = math.lcm(scale, *(value.denominator for value in row))

    def scaled(value):
        return value.numerator * (scale // value.denominator)

    return scaled(distance), [tuple(map(scaled, row)) for row in rows]


def main():
    distance, objects = read_objects()
    distance_squared = distance * distance
    best = None
    pair = None

    for i, (x, y, z, u, v, w) in enumerate(objects):
        for j in range(i + 1, len(objects)):
            xx, yy, zz, uu, vv, ww = objects[j]
            px, py, pz = xx - x, yy - y, zz - z
            vx, vy, vz = uu - u, vv - v, ww - w
            projection = px * vx + py * vy + pz * vz
            if projection >= 0:
                continue
            speed_squared = vx * vx + vy * vy + vz * vz
            offset = px * px + py * py + pz * pz - distance_squared
            discriminant = projection * projection - speed_squared * offset
            if discriminant < 0:
                continue

            # Keep the normalized quadratic exact: a large time must not become a float.
            candidate = (speed_squared, projection, offset)
            if best is None or compare_roots(candidate, best) < 0:
                best, pair = candidate, (i + 1, j + 1)

    if pair is None:
        print("OK")
    else:
        print(f"ALARM!\n{time_text(best)} {pair[0]} {pair[1]}")


if __name__ == "__main__":
    main()
