import math
import sys


BASE = 10
X_VELOCITY = 3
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


def read_objects():
    reader = sys.stdin.buffer
    count, distance = reader.readline().split()
    parts = [decimal_parts(distance)]
    for _ in range(int(count)):
        parts.extend(map(decimal_parts, reader.readline().split()))
    smallest_scale = min(exponent for _, exponent in parts)
    exponents = {exponent for _, exponent in parts}
    powers = {exponent: BASE ** (exponent - smallest_scale) for exponent in exponents}
    values = (number * powers[exponent] for number, exponent in parts)
    radius = next(values)
    return radius, list(zip(values, values, values, values, values, values, strict=True))


def main():
    radius, objects = read_objects()
    radius_squared = radius * radius
    best = None
    pair = None
    if not objects:
        print("OK")
        return
    ordered = sorted(
        (x, y, z, u, v, w, number) for number, (x, y, z, u, v, w) in enumerate(objects, 1)
    )
    slowest = min(row[X_VELOCITY] for row in ordered)
    # Once a collision is found, limit the sweep by its certified time bound.
    deadline = None
    for i, (x, y, z, u, v, w, number) in enumerate(ordered):
        extent = x + radius + deadline * (u - slowest) if deadline is not None else math.inf
        for xx, yy, zz, uu, vv, ww, other in ordered[i + 1 :]:
            if xx > extent:
                break
            px, vx = xx - x, uu - u
            # A pair already too far apart on x cannot meet while moving farther apart.
            if px > radius and vx >= 0:
                continue
            vy, vz = vv - v, ww - w
            if not (vx or vy or vz):
                continue
            py, pz = yy - y, zz - z
            projection = px * vx + py * vy + pz * vz
            if projection >= 0:
                continue
            offset = px * px + py * py + pz * pz - radius_squared
            speed = vx * vx + vy * vy + vz * vz
            approach = -projection
            square = approach * approach
            discriminant = square - speed * offset
            if discriminant >= 0:
                # The smaller-root calculation remains exact, avoiding cancellation.
                candidate = (speed, projection, offset)
                if best is None or compare_roots(candidate, best) < 0:
                    best, pair = candidate, (min(number, other), max(number, other))
                    # This integer is strictly beyond entry, even when entry is integral.
                    bound = floor_time(best, 1) + 1
                    deadline = min(deadline, bound) if deadline is not None else bound
                    extent = x + radius + deadline * (u - slowest)

    if pair is None:
        print("OK")
    else:
        print(f"ALARM!\n{time_text(best)} {pair[0]} {pair[1]}")


if __name__ == "__main__":
    main()
