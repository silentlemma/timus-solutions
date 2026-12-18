import math
import sys
import os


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


def main():
    size, distance = sys.stdin.buffer.readline().split()
    count = int(size)
    radius = decimal_parts(distance)
    # Exact normalization also preserves arbitrarily tiny relative velocities.
    values, powers = [], bytearray()
    large_powers = {}
    exponent = radius[1]
    for _ in range(count):
        for value, power in map(decimal_parts, sys.stdin.buffer.readline().split()):
            values.append(value)
            if -127 <= power <= 127:
                powers.append(power + 128)
            else:
                # Preserve unbounded decimal exponents outside the compact range.
                large_powers[len(powers)] = power
                powers.append(0)
            if value and power < exponent:
                exponent = power
    limit = (radius[0] * 10 ** (radius[1] - exponent)) ** 2
    for index, value in enumerate(values):
        if value:
            power = powers[index] - 128 if powers[index] else large_powers[index]
            values[index] = value * 10 ** (power - exponent)
    del powers, large_powers
    # Release the flat input as rows are grouped, keeping only one integer matrix.
    objects = []
    for first in range(len(values) - 6, -1, -6):
        objects.append(tuple(values[first : first + 6]))
        del values[first:]
    objects.reverse()
    del values
    best = None
    deadline = None
    pair = None
    for i, (x, y, z, u, v, w) in enumerate(objects, 1):
        for j, (xx, yy, zz, uu, vv, ww) in enumerate(objects[i:], i + 1):
            px, py, pz = xx - x, yy - y, zz - z
            vx, vy, vz = uu - u, vv - v, ww - w
            projection = px * vx + py * vy + pz * vz
            if projection >= 0:
                continue
            speed = vx * vx + vy * vy + vz * vz
            gap = px * px + py * py + pz * pz - limit
            if projection * projection < speed * gap:
                continue
            if deadline is not None:
                derivative = projection * MILLISECONDS + speed * deadline
                # The exact upper bound is still before this pair's first entry.
                if (
                    derivative < 0
                    and gap * MILLISECONDS**2
                    + deadline * (2 * projection * MILLISECONDS + speed * deadline)
                    > 0
                ):
                    continue
            # Every surviving candidate uses exact ordering and integer rounding.
            candidate = speed, projection, gap
            if best is None or compare_roots(candidate, best) < 0:
                best, pair = candidate, (i, j)
                deadline = floor_time(best, MILLISECONDS) + 1
    if pair is None:
        print("OK")
    else:
        print(f"ALARM!\n{time_text(best)} {pair[0]} {pair[1]}")


if __name__ == "__main__":
    main()

if __name__ == "__main__":
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(0)
