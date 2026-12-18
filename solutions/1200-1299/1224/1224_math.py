import sys


def main():
    n, m = map(int, sys.stdin.buffer.read().split())
    # every full lap turns four times and peels two rows and two columns; the
    # rows or columns run out first, with the initial horizontal sweep setting the branch
    print(2 * (n - 1) if n <= m else 2 * m - 1)


main()
