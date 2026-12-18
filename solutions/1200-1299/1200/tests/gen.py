"""Prices and a quota: a seed, the largest K and a mode. Mode 1 draws any
prices, mode 2 equal odd prices with tied optima, mode 3 prices of either
sign near zero and mode 4 prices at the ends of the range."""

import random
import sys

TOP = 1000000


def main():
    seed, kmax, mode = (int(x) for x in sys.argv[1:4])
    rng = random.Random(seed)
    k = rng.randint(1, kmax)
    if mode == 1:
        a, b = rng.randint(-TOP, TOP), rng.randint(-TOP, TOP)
    elif mode == 2:
        # At price 2r+1 the counts r and r+1 tie. Both (r,r) and (r,r+1) fit.
        r = rng.randint(0, (min(k, TOP // 100) - 1) // 2)
        a = b = 100 * (2 * r + 1)
    elif mode == 3:
        a, b = rng.randint(-300, 300), rng.randint(-300, 300)
    else:
        a, b = rng.choice([TOP, -TOP]), rng.choice([TOP, -TOP])
    sys.stdout.write("%.2f %.2f\n%d\n" % (a / 100, b / 100, k))


if __name__ == "__main__":
    main()
