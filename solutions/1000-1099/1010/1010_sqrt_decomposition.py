import sys
from itertools import islice
from math import isqrt


def summarize(block):
    # A chord slope is the mean of its consecutive step slopes.
    # A singleton has no internal step. Use -1 to rank it below a flat step.
    steps = [abs(b - a) for a, b in zip(block, block[1:])]
    gap = max(steps, default=-1)
    left = steps.index(gap) + 1 if steps else 0
    return len(block), block[0], block[-1], gap, left


def merge(a, b):
    # Exactly one new step crosses the join. Inspect candidates left to right.
    size, first, last, gap, left = a
    count, start, end, other, index = b
    bridge = abs(start - last)
    if bridge > gap:
        gap, left = bridge, size
    if other > gap:
        gap, left = other, size + index
    return size + count, first, end, gap, left


def main():
    values = map(int, sys.stdin.buffer)
    width = isqrt(next(values))
    total = summarize(list(islice(values, width)))
    while block := list(islice(values, width)):
        total = merge(total, summarize(block))
    left = total[-1]
    print(left, left + 1)


main()
