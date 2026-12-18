"""Checker: as many folds as the expected answer (the least possible),
each strictly between zero and the current length. A fold leaves length
max(x, length - x); the final strip must measure 1 cm."""

import re
import sys


class Bad(Exception):
    pass


def integer(word):
    if re.fullmatch(r"[+-]?[0-9]+", word) is None:
        raise Bad("non-integer token")
    try:
        return int(word)
    except ValueError:
        raise Bad("non-integer token") from None


def check(source, expected, output):
    n = int(open(source).read().split()[0])
    want = int(open(expected).read().split()[0])
    text = open(output, encoding="utf-8", errors="replace").read()
    if text.endswith("\n"):
        text = text[:-1]
    lines = text.split("\n")
    if not lines or len(lines[0].split()) != 1:
        raise Bad("expected a fold count on the first line")
    count_word = lines[0].strip()
    if len(lines) == 1 and integer(count_word) == 0:
        lines.append("")
    if len(lines) != 2:
        raise Bad("expected fold lengths on the second line")
    words = [count_word] + lines[1].split()
    if not words:
        raise Bad("empty output")
    count = integer(words[0])
    if count != want:
        raise Bad("incorrect number of folds")
    if len(words) != count + 1:
        raise Bad("%d fold lengths for %d folds" % (len(words) - 1, count))
    length = n
    for word in words[1:]:
        x = integer(word)
        if not 1 <= x < length:
            raise Bad("fold length must be strictly inside the current strip")
        length = max(x, length - x)
    if length != 1:
        raise Bad("the strip ends %d cm long" % length)


def main():
    try:
        check(*sys.argv[1:4])
    except Bad as e:
        print(e)
        sys.exit(1)


main()
