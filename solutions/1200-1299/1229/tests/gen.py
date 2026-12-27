"""Modes:
SEED N M FLIPS: a first layer starting with flat bricks and random flips.
vertical SEED N M: a first layer consisting entirely of standing bricks.

In the numeric mode all bricks initially lie flat. FLIPS counts random
attempts: each attempt selects a 2 x 2 square and rotates its bricks only
when it contains two complete parallel bricks. Other selections leave the
layer unchanged. Successful rotations can cross the aligned block borders.
The brick numbers are shuffled."""

import random
import sys


def main():
    vertical = sys.argv[1] == "vertical"
    if vertical:
        seed, n, m = (int(x) for x in sys.argv[2:5])
        flips = 0
    else:
        seed, n, m, flips = (int(x) for x in sys.argv[1:5])
    rng = random.Random(seed)
    if vertical:
        grid = [[(i // 2) * m + j for j in range(m)] for i in range(n)]
    else:
        grid = [[i * (m // 2) + j // 2 for j in range(m)] for i in range(n)]
    for _ in range(flips):
        i, j = rng.randrange(n - 1), rng.randrange(m - 1)
        a, b = grid[i][j], grid[i][j + 1]
        c, d = grid[i + 1][j], grid[i + 1][j + 1]
        if a == b and c == d:
            grid[i][j] = grid[i + 1][j] = a
            grid[i][j + 1] = grid[i + 1][j + 1] = c
        elif a == c and b == d:
            grid[i][j] = grid[i][j + 1] = a
            grid[i + 1][j] = grid[i + 1][j + 1] = b
    labels = list(range(1, n * m // 2 + 1))
    rng.shuffle(labels)
    lines = ["%d %d" % (n, m)] + [" ".join(str(labels[v]) for v in row) for row in grid]
    sys.stdout.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
