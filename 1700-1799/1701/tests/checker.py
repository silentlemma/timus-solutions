"""Checker: an Impossible line must equal the expected one; otherwise
Possible and n salaries with Vasily's 0, all between 0 and 10^9, that
satisfy every statement."""

import sys
import tempfile
from pathlib import Path

MOST = 10**9


class Bad(Exception):
    pass


def check(source, expected, output):
    data = [int(w) for w in open(source).read().split()]
    n, m = data[0], data[1]
    want = open(expected).read().split("\n")[0].strip()
    lines = open(output).read().split("\n")
    first = lines[0].strip()
    if want != "Possible" or first != "Possible":
        if first != want:
            raise Bad("expected %r, got %r" % (want, first))
        if any(line.strip() for line in lines[1:]):
            raise Bad("extra output after Impossible")
        return
    salary = [int(w) for w in " ".join(lines[1:]).split()]
    if len(salary) != n:
        raise Bad("%d salaries instead of %d" % (len(salary), n))
    if salary[0] != 0:
        raise Bad("Vasily earns %d" % salary[0])
    if not all(0 <= s <= MOST for s in salary):
        raise Bad("a salary is out of range")
    for k in range(m):
        i, j, d = data[2 + 3 * k : 5 + 3 * k]
        if salary[i] - salary[j] != d:
            raise Bad("statement %d fails" % (k + 1))


def self_test():
    """Exercise both branches without adding an unlisted tests-directory file."""
    impossible = "Impossible after 1 statements"
    groups = [
        (
            "1 1\n0 0 1\n",
            impossible + "\n",
            [
                (impossible + "\n", True),
                ("  " + impossible + "  \n\n \t", True),
                (impossible + "\n0\n", False),
                (impossible + "\nextra\n", False),
                (impossible + " extra\n", False),
                ("Impossible after 2 statements\n", False),
            ],
        ),
        (
            "3 1\n1 2 5\n",
            "Possible\n0\n5\n0\n",
            [
                ("Possible\n0\n5\n0\n", True),
                ("Possible\n0 15 10\n", True),
                ("Possible\n0 5 -1\n", False),
                ("Possible\n1 5 0\n", False),
                ("Possible\n0 5 0 0\n", False),
                ("Possible\n0 4 0\n", False),
            ],
        ),
    ]
    checked = 0
    with tempfile.TemporaryDirectory() as directory:
        paths = [Path(directory) / name for name in ("input", "expected", "output")]
        for source, expected, cases in groups:
            paths[0].write_text(source, encoding="utf-8")
            paths[1].write_text(expected, encoding="utf-8")
            for output, accepted in cases:
                paths[2].write_text(output, encoding="utf-8")
                try:
                    check(*map(str, paths))
                    actual = True
                except (Bad, ValueError):
                    actual = False
                assert actual == accepted, repr(output)
                checked += 1
    print("%d checker regression cases passed" % checked)


def main():
    if sys.argv[1:] == ["--self-test"]:
        self_test()
        return
    try:
        check(*sys.argv[1:4])
    except Bad as e:
        print(e)
        sys.exit(1)


main()
