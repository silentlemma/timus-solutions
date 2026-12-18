"""Checker: every sign used exactly as many times as made, and as few equal
neighbours as possible, which is max(0, 2m - n - 1) for the largest
count m: the other n - m signs can split the commonest kind into at most
n - m + 1 runs."""

import re
import sys
from collections import Counter


def fail(reason):
    print(reason)
    sys.exit(1)


def main():
    source, expected, output = sys.argv[1:4]
    data = open(source).read().split()
    k = int(data[0])
    counts = [int(c) for c in data[1 : k + 1]]
    n = sum(counts)
    try:
        got = open(output, encoding="utf-8").read().split()
    except UnicodeDecodeError:
        fail("output is not valid UTF-8")
    if len(got) != n or any(re.fullmatch(r"[+-]?[0-9]+", w) is None for w in got):
        fail("expected %d sign numbers" % n)
    try:
        order = [int(w) for w in got]
    except ValueError:
        fail("invalid decimal sign number")
    have = Counter(order)
    if any(have[t] != counts[t - 1] for t in range(1, k + 1)) or sum(have.values()) != n:
        fail("the signs do not match the ones made")
    equal = sum(1 for a, b in zip(order, order[1:]) if a == b)
    best = max(0, 2 * max(counts) - n - 1)
    if equal != best:
        fail("%d equal neighbours, %d possible" % (equal, best))


main()
