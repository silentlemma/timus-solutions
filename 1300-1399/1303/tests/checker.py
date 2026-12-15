"""Checker: if the expected answer is No solution the output must say so
too. Otherwise the output gives the same, minimal count and then that
many segments, each taken from the input (no segment more often than it
appears there), in order of their left ends, that together cover [0, M]."""

import re
import sys
from pathlib import Path
from collections import Counter

NO = "No solution"


def fail(reason):
    print(reason)
    sys.exit(1)


def main():
    inp, ans, output = sys.argv[1:4]
    data = Path(inp).read_text().split()
    m = int(data[0])
    pool = Counter()
    for i in range(1, len(data) - 1, 2):
        pair = (int(data[i]), int(data[i + 1]))
        if pair == (0, 0):
            break
        pool[pair] += 1
    expected = Path(ans).read_text().split()
    try:
        lines = Path(output).read_bytes().decode("ascii").replace("\r\n", "\n").rstrip().split("\n")
    except UnicodeDecodeError:
        fail("expected ASCII output")
    if expected[:2] == NO.split():
        if lines != [NO]:
            fail("expected No solution")
        print("No cover exists according to the reference")
        return
    if not re.fullmatch(r"[+-]?[0-9]+", lines[0]):
        fail("expected a count")
    if any(not re.fullmatch(r"[+-]?[0-9]+ [+-]?[0-9]+", row) for row in lines[1:]):
        fail("expected one pair per line with a single space")
    try:
        count = int(lines[0])
        chosen = [tuple(map(int, row.split())) for row in lines[1:]]
    except ValueError:
        fail("integer too long")
    if count != int(expected[0]) or len(chosen) != count:
        fail("the listed segments must match the minimum count")
    used = Counter(chosen)
    for pair, times in used.items():
        if pool[pair] < times:
            fail("segment missing from input or used too often")
    if any(a[0] > b[0] for a, b in zip(chosen, chosen[1:])):
        fail("segments are not ordered by left end")
    covered = 0
    for left, right in chosen:
        if left > covered:
            fail("gap after %d" % covered)
        covered = max(covered, right)
    if covered < m:
        fail("coverage ends at %d" % covered)
    print("Valid minimum cover")


if __name__ == "__main__":
    main()
