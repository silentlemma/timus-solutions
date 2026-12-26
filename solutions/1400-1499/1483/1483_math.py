import sys

WIN = 3


def main():
    n = int(sys.stdin.read())
    # every match gives out at least 2 points (a draw) and at most WIN,
    # so the leader has at least the average of all draws and the last team
    # at most the floor of the all-wins average; both integer bounds are attainable
    print(n - 1, WIN * (n - 1) // 2)


main()
