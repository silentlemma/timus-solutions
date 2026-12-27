"""Checker: M rows in input order, each a count and that many ship lengths
adding up to the row length, with every ship used exactly once."""

import re
import sys
from collections import Counter


def fail(reason):
    print(reason)
    sys.exit(1)


def main():
    inp, _, output = sys.argv[1:4]
    tok = iter(map(int, open(inp).read().split()))
    n, m = next(tok), next(tok)
    ships = [next(tok) for _ in range(n)]
    rows = [next(tok) for _ in range(m)]
    if sum(ships) != sum(rows):
        fail("invalid test: the rows and the ships have different total lengths")
    output_text = open(output).read()
    if any(re.fullmatch(r"[+-]?[0-9]+", token) is None for token in output_text.split()):
        fail("expected ASCII decimal integers")
    lines = output_text.rstrip().split("\n")
    if len(lines) != 2 * m:
        fail("expected exactly M pairs of lines")
    used = []
    try:
        for r in range(m):
            count_line = lines[2 * r].split()
            if len(count_line) != 1:
                fail("expected one ship count on the first line of each pair")
            count = int(count_line[0])
            row = [int(x) for x in lines[2 * r + 1].split()]
            if count < 1:
                fail("row %d has no ship" % (r + 1))
            if len(row) != count:
                fail("row %d has a different number of ships than declared" % (r + 1))
            if sum(row) != rows[r]:
                fail("row %d adds up to %d, not %d" % (r + 1, sum(row), rows[r]))
            used += row
    except ValueError:
        fail("expected M rows of integers")
    if Counter(used) != Counter(ships):
        fail("the ships used are not exactly the given ones")


main()
