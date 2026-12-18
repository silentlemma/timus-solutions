import sys


def main():
    n = int(sys.stdin.readline())
    # A fold at x leaves max(x, length - x), at least ceil(length / 2).
    # Folding floor(length / 2) attains this bound without overhang.
    folds = []
    while n > 1:
        folds.append(n // 2)
        n -= n // 2
    print(len(folds))
    print(" ".join(map(str, folds)))


main()
