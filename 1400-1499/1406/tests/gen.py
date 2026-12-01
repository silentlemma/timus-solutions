"""Bounded numeric inputs, often padded to 2000 digits. Mode 1 is random,
mode 2 a long run of nines, mode 3 a 1000-digit number maximal for its
digit sum, mode 4 a single 1 near the end, mode 5 the numeric upper
bound 10**1000 padded to 2000 digits."""

import random
import sys

K = 2000
MAX_VALUE_DIGITS = 1000


def main():
    seed, mode = (int(x) for x in sys.argv[1:3])
    rng = random.Random(seed)
    if mode == 1:
        digits = [0] * (K - MAX_VALUE_DIGITS) + [rng.randint(0, 9) for _ in range(MAX_VALUE_DIGITS)]
    elif mode == 2:
        digits = [0] * (K - MAX_VALUE_DIGITS) + [0, 3] + [9] * (MAX_VALUE_DIGITS - 5) + [0, 0, 0]
    elif mode == 3:
        total = rng.randint(1, 9 * MAX_VALUE_DIGITS)
        digits = []
        for _ in range(MAX_VALUE_DIGITS):
            digits.append(min(9, total))
            total -= digits[-1]
    elif mode == 4:
        digits = [0] * K
        digits[K - 5] = 1
    else:
        digits = [0] * (K - MAX_VALUE_DIGITS - 1) + [1] + [0] * MAX_VALUE_DIGITS
    print("".join(map(str, digits)))


main()
