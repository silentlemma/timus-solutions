import sys

POSITION_BITS = 17
POSITION_MASK = (1 << POSITION_BITS) - 1


def main():
    stream = sys.stdin.buffer
    n = int(stream.readline())
    # Positions fit in 17 bits. Numeric order sorts by moisture, then position.
    flowers = [
        (value << POSITION_BITS) | i for i, value in enumerate(map(int, stream.readline().split()))
    ]
    flowers.sort()
    at_left = at_right = 0
    left = right = 0
    i = 0
    while i < n:
        first = flowers[i]
        lo = first & POSITION_MASK
        # The largest possible key with this moisture ends the group's range.
        limit = first | POSITION_MASK
        i += 1
        if i == n or flowers[i] > limit:
            # One flower has just one destination, often one departure too.
            cost = at_left + abs(left - lo)
            if left != right:
                cost = min(cost, at_right + abs(right - lo))
            at_left = at_right = cost
            left = right = lo
            continue
        while i < n and flowers[i] <= limit:
            i += 1
        hi = flowers[i - 1] & POSITION_MASK
        width = hi - lo
        to_left = min(at_left + abs(left - hi), at_right + abs(right - hi)) + width
        to_right = min(at_left + abs(left - lo), at_right + abs(right - lo)) + width
        at_left, at_right, left, right = to_left, to_right, lo, hi
    print(min(at_left, at_right) + n)


main()
