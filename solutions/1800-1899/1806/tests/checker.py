"""Checker: -1 exactly when the expected answer is -1; otherwise the
expected least time, then a path from fighter 1 to fighter n whose
neighbours differ in one digit or by a swap of two digits, with the
stated time equal to the sum of the costs of its steps."""

import re
import sys
from pathlib import Path

DIGITS = 10


class Bad(Exception):
    pass


def step_cost(a, b, cost):
    diff = [p for p in range(DIGITS) if a[p] != b[p]]
    one = len(diff) == 1
    swap = len(diff) == 2 and a[diff[0]] == b[diff[1]] and a[diff[1]] == b[diff[0]]
    if not (one or swap):
        return None
    return cost[diff[0]]


def check(source, expected, output):
    data = Path(source).read_text().split()
    n = int(data[0])
    cost = list(map(int, data[1 : 1 + DIGITS]))
    numbers = data[1 + DIGITS : 1 + DIGITS + n]
    want = Path(expected).read_text().split()
    try:
        lines = Path(output).read_bytes().decode("ascii").replace("\r\n", "\n").rstrip().split("\n")
    except UnicodeDecodeError as error:
        raise Bad("expected ASCII output") from error
    if want[0] == "-1":
        if len(lines) != 1 or lines[0].split() != ["-1"]:
            raise Bad("expected only -1")
        return
    if len(lines) != 3 or any(len(row.split()) != 1 for row in lines[:2]):
        raise Bad("expected time, length and route on three lines")
    got = [token for line in lines for token in line.split()]
    if any(not re.fullmatch(r"[+-]?[0-9]+", word) for word in got):
        raise Bad("expected decimal integers")
    try:
        values = [int(word) for word in got]
    except ValueError as error:
        raise Bad("invalid integer") from error
    if values[0] != int(want[0]):
        raise Bad("incorrect minimum time")
    if len(values) < 2 or not 2 <= values[1] <= n or len(values) != 2 + values[1]:
        raise Bad("the path length does not match the path")
    path = values[2:]
    if path[0] != 1 or path[-1] != n or not all(1 <= v <= n for v in path):
        raise Bad("the path must go from 1 to %d" % n)
    total = 0
    for a, b in zip(path, path[1:]):
        c = step_cost(numbers[a - 1], numbers[b - 1], cost)
        if c is None:
            raise Bad("fighters %d and %d cannot exchange messages" % (a, b))
        total += c
    if total != int(got[0]):
        raise Bad("the path takes %d, not %s" % (total, got[0]))


def main():
    try:
        check(*sys.argv[1:4])
        print("Route or unreachability agrees with the reference")
    except Bad as e:
        print(e)
        sys.exit(1)


if __name__ == "__main__":
    main()
