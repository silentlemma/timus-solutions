import re
import sys

WORD = re.compile(rb"[A-Za-z]+")


def main():
    text = sys.stdin.buffer.read()
    # substitution returns new bytes with reversed letter runs; other bytes stay
    sys.stdout.buffer.write(WORD.sub(lambda m: m.group()[::-1], text))


main()
