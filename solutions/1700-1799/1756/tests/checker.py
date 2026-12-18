"""Checker: one whole number per day, none negative, adding up to the
work m * d1, with the busiest day using no more diggers than the
rounded-up average."""

import sys
from pathlib import Path


class Bad(Exception):
    pass


def check(source, expected, output):
    m, d1, d2 = (int(w) for w in Path(source).read_bytes().split())
    work = m * d1
    fewest = -(-work // d2)
    lines = Path(output).read_bytes().rstrip().splitlines()
    if len(lines) != 1:
        raise Bad("expected one line")
    got = lines[0].split()
    if len(got) != d2:
        raise Bad("expected %d numbers, got %d" % (d2, len(got)))
    if not all(w.isdigit() for w in got):
        raise Bad("every day needs a whole number of diggers")
    # Trim leading zeros before conversion and reject impossible large counts.
    digits = [word.lstrip(b"0") or b"0" for word in got]
    if any(len(word) > len(str(fewest)) for word in digits):
        raise Bad("daily count exceeds the minimum peak")
    days = [int(word) for word in digits]
    if sum(days) != work:
        raise Bad("the diggers do %d digger-days instead of %d" % (sum(days), work))
    if max(days) > fewest:
        raise Bad("%d diggers are hired, %d are enough" % (max(days), fewest))


def main():
    try:
        check(*sys.argv[1:4])
        print("Correct workload and minimum staffing")
    except Bad as e:
        print(e)
        sys.exit(1)


if __name__ == "__main__":
    main()
