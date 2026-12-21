import sys


def main():
    n, k = map(int, sys.stdin.read().split())
    # count[r]: strings of length r without two adjacent ones (Fibonacci)
    count = [1, 2]
    while len(count) <= n:
        count.append(count[-1] + count[-2])
    if k > count[n]:
        print(-1)
        return
    out = []
    for pos in range(n):
        rest = n - pos - 1
        # Zero comes first. One is allowed at the start or after a zero.
        if (out and out[-1] == "1") or k <= count[rest]:
            out.append("0")
        else:
            k -= count[rest]
            out.append("1")
    print("".join(out))


main()
