import sys


def main():
    # Keep the basic version's single bulk input operation, then release all
    # pixel-token objects after packing their bounded values into one byte each.
    words = sys.stdin.buffer.read().split()
    n = int(words.pop(0))
    grid = bytearray(map(int, words))
    del words
    if n == 1:
        print(grid[0])
        return
    colors = tuple(map(str, range(101)))
    diagonals = []
    step = n - 1
    # Upward/right movement decreases the flat index by n-1. Slice the packed
    # matrix in C and join colour texts one diagonal at a time.
    for diagonal in range(2 * n - 1):
        high = min(diagonal, n - 1) * step + diagonal
        low = max(0, diagonal - n + 1) * step + diagonal
        stop = None if low == 0 else low - 1
        diagonals.append(" ".join([colors[value] for value in grid[high:stop:-step]]))
    # Unicode joining avoids the per-pixel buffer descriptors of a large bytes join.
    print(" ".join(diagonals))


main()
