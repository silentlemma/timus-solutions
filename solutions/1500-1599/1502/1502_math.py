import sys


def main():
    n = int(sys.stdin.read())
    # Value v appears once on each of the n non-double tiles v-w (w != v),
    # and twice on v-v, so the total is (n + 2) * (0 + ... + n).
    print((n + 2) * n * (n + 1) // 2)


main()
