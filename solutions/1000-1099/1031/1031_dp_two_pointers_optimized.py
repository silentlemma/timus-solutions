import os
from array import array
from itertools import islice
import sys

INPUT_BUFFER_BYTES = 4096
ASCII_SPACE = ord(" ")

KINDS = 3
# the input: lengths, prices, then N and the two stations, then positions
PRICES = KINDS
QUERY = 2 * KINDS
POSITIONS = QUERY + 3


def words():
    """Yield whitespace-separated tokens with bounded temporary storage."""
    pending = b""
    while True:
        block = os.read(0, INPUT_BUFFER_BYTES)
        if not block:
            break
        data = pending + block
        parts = data.split()
        pending = parts.pop() if data[-1] > ASCII_SPACE else b""
        yield from parts
    if pending:
        yield pending


def main():
    values = map(int, words())
    length = [next(values) for _ in range(KINDS)]
    price = [next(values) for _ in range(KINDS)]
    n, a, b = next(values), next(values), next(values)
    a, b = min(a, b), max(a, b)
    # Coordinates are at most 10^9. Costs do not decrease, and the final
    # query cost is at most 10^9, so both arrays fit unsigned 32-bit entries.
    x = array("I", [0, 0])
    x.extend(islice(values, n - 1))
    cost = array("I", [0]) * (b + 1)
    short, medium, long = length
    cheap, middle, expensive = price
    first, second, third = a, a, a
    # cost[i]: the cheapest way from a to i; it never decreases along the
    # line, so for every kind of ticket the farthest start in reach is best.
    # There are exactly three ticket kinds; unroll their fixed transition list.
    for i in range(a + 1, b + 1):
        position = x[i]
        while position - x[first] > short:
            first += 1
        while position - x[second] > medium:
            second += 1
        while position - x[third] > long:
            third += 1
        # Every adjacent gap fits the longest ticket, so this predecessor exists.
        best = cost[third] + expensive
        if second < i:
            candidate = cost[second] + middle
            if candidate < best:
                best = candidate
        if first < i:
            candidate = cost[first] + cheap
            if candidate < best:
                best = candidate
        cost[i] = best
    print(cost[b])


main()


if __name__ == "__main__":
    # Preserve the complete output before avoiding interpreter teardown.
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(0)
