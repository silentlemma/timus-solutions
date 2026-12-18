"""Compare grid rows, preserving the blank lines of a zero-width board."""

import sys
from pathlib import Path


def matches(m, n, expected, actual):
    if not m:
        return not actual.strip()
    if not n:
        return actual == "\n" * m
    rows = actual.splitlines()
    return len(rows) == m and [row.strip() for row in rows] == expected.split()


if __name__ == "__main__":
    data, answer, output = map(Path, sys.argv[1:])
    height, width = map(int, data.read_bytes().split()[:2])
    if not matches(height, width, answer.read_text(), output.read_text()):
        print("wrong grid or row count")
        sys.exit(1)
