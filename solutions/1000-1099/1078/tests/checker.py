"""Checker: the count must be the length of the longest chain, found here
by a memoised search over all segments, and the listed segments must be
different and each strictly inside the next one, with no common ends."""

import sys
from functools import lru_cache


def fail(reason):
    print(reason)
    sys.exit(1)


def main():
    inp, _, output = sys.argv[1:4]
    data = list(map(int, open(inp).read().split()))
    n = data[0]
    seg = [(data[1 + 2 * i], data[2 + 2 * i]) for i in range(n)]

    def inside(a, b):
        return seg[b][0] < seg[a][0] and seg[a][1] < seg[b][1]

    @lru_cache(maxsize=None)
    def longest(a):
        return 1 + max((longest(b) for b in range(n) if inside(a, b)), default=0)

    sys.setrecursionlimit(10000)
    want = max(longest(a) for a in range(n))
    lines = open(output, encoding="utf-8").read().splitlines()
    if len(lines) != 2 or len(lines[0].split()) != 1:
        fail("expected a count line and a separate index line")

    def number(token):
        digits = token[1:] if token.startswith("+") else token
        if not digits.isascii() or not digits.isdecimal():
            fail("expected a positive decimal integer")
        digits = digits.lstrip("0") or "0"
        if len(digits) > len(str(n)):
            fail("number out of range")
        return int(digits)

    if number(lines[0].strip()) != want:
        fail("expected a chain of %d segments" % want)
    chain = [number(token) for token in lines[1].split()]
    if len(chain) != want:
        fail("the chain lists %d segments" % len(chain))
    if not all(1 <= x <= n for x in chain):
        fail("a segment number is out of range")
    for a, b in zip(chain, chain[1:]):
        if not inside(a - 1, b - 1):
            fail("segment %d is not strictly inside segment %d" % (a, b))


main()
print("maximum strict nesting chain")
