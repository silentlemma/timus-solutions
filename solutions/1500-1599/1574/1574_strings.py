import sys
from itertools import accumulate


def main():
    line = sys.stdin.readline().strip()
    # With zero total balance, a shift stays nonnegative exactly when
    # it starts after a prefix of minimum balance.
    prefix = list(accumulate(1 if c == "(" else -1 for c in line))
    print(prefix.count(min(prefix)) if prefix[-1] == 0 else 0)


main()
