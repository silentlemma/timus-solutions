"""Checker: the output is three different whole numbers A, B and C
between N^2 and (N + 1)^2 with A^2 + B^2 divisible by C. A triple always
exists, so No solution is never right."""

import sys
from pathlib import Path

COUNT = 3


def fail(reason):
    raise ValueError(reason)


def check(n, output):
    got = output.split()
    if len(got) != COUNT:
        fail("expected three whole numbers")
    digits = [word.removeprefix(b"+") for word in got]
    if not all(word.isdigit() for word in digits):
        fail("expected positive decimal integers")
    trimmed = [word.lstrip(b"0") or b"0" for word in digits]
    if any(len(word) > len(str((n + 1) ** 2)) for word in trimmed):
        fail("number outside interval")
    a, b, c = map(int, trimmed)
    if len({a, b, c}) != COUNT:
        fail("the numbers are not different")
    if not all(n * n <= v <= (n + 1) ** 2 for v in (a, b, c)):
        fail("a number lies outside [%d, %d]" % (n * n, (n + 1) ** 2))
    if (a * a + b * b) % c != 0:
        fail("%d^2 + %d^2 is not divisible by %d" % (a, b, c))


if __name__ == "__main__":
    try:
        check(int(Path(sys.argv[1]).read_bytes()), Path(sys.argv[3]).read_bytes())
    except ValueError as error:
        print(error)
        sys.exit(1)
    print("Distinct values in range satisfy divisibility")
