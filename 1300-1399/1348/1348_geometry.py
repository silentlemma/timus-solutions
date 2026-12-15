import math
import sys

COORDINATES = 6
RADIUS_BOUND = 30000
SQUARED_SCALE = 40000


def main():
    tokens = sys.stdin.read().split()
    ax, ay, bx, by, cx, cy = map(int, tokens[:COORDINATES])
    # an unbounded rope may become infinity; then both extensions are zero.
    rope = int(min(RADIUS_BOUND, float(tokens[COORDINATES])))
    dx, dy = bx - ax, by - ay
    # the nearest point of the bed: C projected onto AB, kept inside it
    length = dx * dx + dy * dy

    u, v = cx - ax, cy - ay
    dot = dx * u + dy * v
    a = u * u + v * v
    b = (cx - bx) ** 2 + (cy - by) ** 2

    def cents(num, den=1):
        # Count odd thresholds at or below 200 times the exact distance.
        return (math.isqrt(SQUARED_SCALE * num // den) + 1) // 2

    if 0 < dot < length:
        nearest = cents((dx * v - dy * u) ** 2, length)
    else:
        nearest = cents(min(a, b))
    for amount in (nearest, cents(max(a, b))):
        extra = max(0, amount - 100 * rope)
        print(f"{extra // 100}.{extra % 100:02d}")


main()
