"""Random negotiation pairs covering everyone: a seed, M, N, K and a mode.
The complete mode prints every edge of the maximum simple graph.
After initial coverage, extra pairs are random (0), near a scaled diagonal (1),
inside blocks (2) or directed to a few right-side hubs (3). The initial pairs
can cross blocks and use other vertices, so the matching size is not fixed.
"""

import random
import sys

BLOCKS = 5
HUBS = 10


def main():
    if sys.argv[1:] == ["complete"]:
        side = 1000
        print(side, side, side * side)
        for a in range(1, side + 1):
            sys.stdout.write("".join(f"{a} {b}\n" for b in range(1, side + 1)))
        return
    seed, m, n, k, mode = (int(x) for x in sys.argv[1:6])
    rng = random.Random(seed)
    if not (1 <= m <= 1000 and 1 <= n <= 1000 and mode in range(4)):
        raise ValueError("expected 1..1000 vertices per side and mode 0..3")
    if k < max(m, n):
        raise ValueError("K must be at least max(M, N) to cover every vertex")
    pairs = []
    if k < m + n:
        # A shuffled minimum edge cover leaves room for exactly K pairs.
        left, right = list(range(1, m + 1)), list(range(1, n + 1))
        rng.shuffle(left)
        rng.shuffle(right)
        for i in range(max(m, n)):
            pairs.append((left[i % m], right[i % n]))
    else:
        # Preserve the seeded random coverage for the larger existing cases.
        for a in range(1, m + 1):
            pairs.append((a, rng.randint(1, n)))
        for b in range(1, n + 1):
            pairs.append((rng.randint(1, m), b))
    while len(pairs) < k:
        if mode == 1:
            a = rng.randint(1, m)
            b = min(n, a * n // m + rng.randint(0, 1))
            pairs.append((a, max(1, b)))
        elif mode == 2:
            parts = min(BLOCKS, m, n)
            block = rng.randrange(parts)
            a = rng.randint(block * m // parts, (block + 1) * m // parts - 1) + 1
            b = rng.randint(block * n // parts, (block + 1) * n // parts - 1) + 1
            pairs.append((a, b))
        elif mode == 3:
            pairs.append((rng.randint(1, m), rng.randint(1, min(n, HUBS))))
        else:
            pairs.append((rng.randint(1, m), rng.randint(1, n)))
    rng.shuffle(pairs)
    lines = ["%d %d %d" % (m, n, len(pairs))] + ["%d %d" % p for p in pairs]
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
