"""Checker: the same hieroglyphs as expected, in any order."""

import sys


def main():
    _, expected, output = sys.argv[1:4]
    want = sorted(open(expected).read().split())
    text = open(output, encoding="utf-8", errors="replace").read()
    if text.endswith("\n"):
        text = text[:-1]
    lines = text.split("\n") if text else []
    words = []
    for line in lines:
        fields = line.split()
        if len(fields) != 1:
            print("expected one matching entry per line")
            sys.exit(1)
        words.append(fields[0])
    got = sorted(words)
    if want != got:
        print("matching entries or multiplicities differ")
        sys.exit(1)


main()
