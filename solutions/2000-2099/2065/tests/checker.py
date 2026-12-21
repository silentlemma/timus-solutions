"""Checker: n integers of absolute value at most 10^6 with at least k
distinct values whose segment sums take exactly k distinct values, the
least possible since every single element is a segment sum."""

import sys

LIMIT = 10**6


class Bad(Exception):
    pass


def check(source, expected, output):
    n, k = map(int, open(source).read().split())
    lines = open(output, encoding="utf-8").read().splitlines()
    if len(lines) != 1:
        raise Bad("expected one answer line")
    got = lines[0].split()
    if len(got) != n:
        raise Bad("expected %d integers" % n)
    a = []
    for token in got:
        digits = token[1:] if token[0] in "+-" else token
        if not digits.isascii() or not digits.isdecimal():
            raise Bad("invalid integer")
        digits = digits.lstrip("0") or "0"
        if len(digits) > len(str(LIMIT)):
            raise Bad("a value is too large")
        a.append(-int(digits) if token[0] == "-" else int(digits))
    if any(abs(v) > LIMIT for v in a):
        raise Bad("a value is too large")
    if len(set(a)) < k:
        raise Bad("fewer than %d distinct values" % k)
    sums = set()
    for i in range(n):
        s = 0
        for j in range(i, n):
            s += a[j]
            sums.add(s)
    if len(sums) != k:
        raise Bad("%d distinct sums, the least is %d" % (len(sums), k))


def main():
    try:
        check(*sys.argv[1:4])
    except Bad as e:
        print(e)
        sys.exit(1)


main()
print("valid construction")
