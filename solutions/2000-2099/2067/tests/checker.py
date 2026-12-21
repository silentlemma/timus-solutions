"""Checker: the number of pairs as in the expected output, and the same
pairs, each written in any order."""

import sys


class Bad(Exception):
    pass


def pairs(path):
    with open(path) as answer:
        header = answer.readline().split()
        rows = [line.split() for line in answer]
    if len(header) != 1 or any(len(row) != 2 for row in rows):
        raise Bad("expected a count line and one line per pair")
    if not all(word.isascii() and word.isdecimal() for row in [header, *rows] for word in row):
        raise Bad("not a list of decimal numbers")
    count = int(header[0])
    if len(rows) != count:
        raise Bad("expected %d pairs" % count)
    return {frozenset(map(int, row)) for row in rows}, count


def check(source, expected, output):
    want, k = pairs(expected)
    got, m = pairs(output)
    if m != k:
        raise Bad("expected %d pairs, got %d" % (k, m))
    if got != want:
        raise Bad("wrong pairs")


def main():
    try:
        check(*sys.argv[1:4])
    except (Bad, ValueError) as e:
        print(e)
        sys.exit(1)


main()
print("all best pairs match")
