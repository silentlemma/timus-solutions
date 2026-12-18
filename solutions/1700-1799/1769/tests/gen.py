"""One test from a seed and a mode: mode 1 up to 30 random digits, mode 2
100 000 random digits, mode 3 the numbers from a random start written
one after another up to 100 000 digits, mode 4 100 000 copies of one
digit; mode 5 a rotated decimal de Bruijn cycle of order 5."""

import random
import sys

FEW = 30
MOST = 100000
START = 50000


def main():
    seed, mode = (int(v) for v in sys.argv[1:3])
    rng = random.Random(seed)
    if mode == 1:
        s = "".join(rng.choice("0123456789") for _ in range(rng.randint(1, FEW)))
    elif mode == 2:
        s = "".join(rng.choice("0123456789") for _ in range(MOST))
    elif mode == 3:
        parts, total, x = [], 0, rng.randint(1, START)
        while total < MOST:
            parts.append(str(x))
            total += len(parts[-1])
            x += 1
        s = "".join(parts)[:MOST]
    elif mode == 5:
        # The four omitted cyclic windows start at zeroes after this rotation.
        order, radix = 5, 10
        state, cycle = [0] * (radix * order), []

        def visit(position, period):
            if position > order:
                if order % period == 0:
                    cycle.extend(state[1 : period + 1])
                return
            state[position] = state[position - period]
            visit(position + 1, period)
            for digit in range(state[position - period] + 1, radix):
                state[position] = digit
                visit(position + 1, position)

        visit(1, 1)
        s = "".join(map(str, cycle[order:] + cycle[:order]))
    else:
        s = rng.choice("0123456789") * MOST
    print(s)


main()
