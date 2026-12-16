import sys
from itertools import islice


def main():
    stream = sys.stdin.buffer
    n, m = map(int, stream.readline().split())

    def summary(count):
        first = int(stream.readline())
        middle = max(map(int, islice(stream, count - 2)), default=0)
        last = int(stream.readline())
        return first, last, max(first, middle, last)

    first_v, last_v, max_v = summary(n)
    first_h, last_h, max_h = summary(m)
    # Input gives one street per line. No whole-file tokens or street lists.
    # Qualifying streets cross: both directions and both endpoints must work.
    print(min(max_v, max_h, max(first_v, first_h), max(last_v, last_h)))


main()
