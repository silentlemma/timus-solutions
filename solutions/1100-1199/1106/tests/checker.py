"""Checker: the first team is a set of distinct members given with its size,
and every member, in the first team or not, has a friend on the other side.
Every member has a friend, so a split always exists and 0 is never
accepted."""

import re
import sys


def fail(reason):
    print(reason)
    sys.exit(1)


def main():
    inp, _, output = sys.argv[1:4]
    tok = iter(map(int, open(inp).read().split()))
    n = next(tok)
    adj = [[] for _ in range(n + 1)]
    for v in range(1, n + 1):
        adj[v] = list(iter(lambda: next(tok), 0))
    lines = open(output).read().splitlines()
    while lines and not lines[-1].strip():
        lines.pop()
    if len(lines) != 2:
        fail("expected a count line and a team line")
    if not re.fullmatch(r"[0-9]+", lines[0].strip()):
        fail("expected one decimal count on the first line")
    if not re.fullmatch(r"[0-9]+(?: [0-9]+)*", lines[1].strip()):
        fail("expected decimal team IDs separated by single spaces")
    got = [int(lines[0]), *map(int, lines[1].split())]
    if not got or got[0] != len(got) - 1 or got[0] == 0:
        fail("a non-empty first team with its size is expected")
    team = set(got[1:])
    if len(team) != got[0] or not all(1 <= v <= n for v in team):
        fail("members must be distinct and in range")
    for v in range(1, n + 1):
        if not any((u in team) != (v in team) for u in adj[v]):
            fail("member %d has no friend in the other team" % v)


main()
