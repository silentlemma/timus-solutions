"""Checker: -1 exactly when the reference prints -1; otherwise any X with
0 <= X < N such that X shifts of the last character to the front turn S
into T."""

import re
import sys
from pathlib import Path


def fail(reason):
    print(reason)
    sys.exit(1)


def main():
    inp, expected, output = sys.argv[1:4]
    n, s, t = Path(inp).read_bytes().split()[:3]
    n = int(n)
    want = int(Path(expected).read_bytes().split()[0])
    got = Path(output).read_bytes().split()
    if len(got) != 1:
        fail("expected one number")
    if not re.fullmatch(rb"[+-]?[0-9]+", got[0]):
        fail("expected one decimal integer")
    digits = got[0].lstrip(b"+-").lstrip(b"0") or b"0"
    if len(digits) > len(str(n)):
        fail("X out of range")
    x = int(digits) * (-1 if got[0].startswith(b"-") else 1)
    if want == -1:
        if x != -1:
            fail("T is not a rotation of S")
        print("No rotation exists, as in the reference")
        return
    if not 0 <= x < n:
        fail("X out of range")
    if s[n - x :] + s[: n - x] != t:
        fail("shift does not give T")
    print("The shift produces T")


main()
