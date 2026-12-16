import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    # votes[k]: how many students get their wish if student k starts
    votes = [0] * (n + 1)
    for i, want in enumerate(map(int, data[1 : n + 1]), start=1):
        # Student i gets turn want if the start is 1 + ((i - want) mod n), in 1..n.
        votes[(i - want) % n + 1] += 1
    print(max(range(1, n + 1), key=votes.__getitem__))


main()
