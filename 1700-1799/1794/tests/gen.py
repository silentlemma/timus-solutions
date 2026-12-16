"""One test from a seed and a mode: mode 1 any wishes of a small class,
mode 2 any wishes of up to 100000 students, mode 3 favors one random start
with a random probability and otherwise draws uniform wishes, mode 4 exactly
100000 students randomly split between two starts with a two-vote margin,
mode 5 all 100000 students agree on the last start."""

import random
import sys

LIMIT = 100000
SMALL = 8


def main():
    seed, mode = (int(v) for v in sys.argv[1:3])
    rng = random.Random(seed)
    n = LIMIT if mode == 4 else rng.randint(2, SMALL if mode == 1 else LIMIT)
    if mode == 5:
        n = LIMIT
    if mode == 3:
        start = rng.randint(1, n)
        share = rng.random()
        wants = [
            (i - start) % n + 1 if rng.random() < share else rng.randint(1, n)
            for i in range(1, n + 1)
        ]
    elif mode == 4:
        first, second = rng.sample(range(1, n + 1), 2)
        starts = [first] * (n // 2 - 1) + [second] * (n // 2 + 1)
        rng.shuffle(starts)
        wants = [(i - start) % n + 1 for i, start in enumerate(starts, start=1)]
    elif mode == 5:
        wants = list(range(2, n + 1)) + [1]
    else:
        wants = [rng.randint(1, n) for _ in range(n)]
    print(n)
    print(*wants)


main()
