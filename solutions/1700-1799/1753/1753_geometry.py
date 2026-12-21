import math


def main():
    rim, book, _ = (int(v) for v in input().split())
    # With the foot x from the rim, let r = hypot(x, rim). The midpoint shifts left
    # by x * (book / (2*r) - 1), maximal at r^3 = book * rim^2 / 2 if book > 2 * rim.
    # Otherwise the maximum shift is zero at x = 0.
    r = math.cbrt(book * rim * rim / 2)
    shift = 0.0
    if r > rim:
        x = math.sqrt(r * r - rim * rim)
        shift = x * (book / (2 * r) - 1)
    print("%.6f" % shift)


main()
