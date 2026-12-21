import os
import sys


def main():
    first = iter(map(int, sys.stdin.buffer.readline().split()))
    next(first)
    pieces = list(zip(first, first, first))
    # Mask heights do not affect the domain. Convert only its two endpoints.
    second = iter(sys.stdin.buffer.readline().split())
    next(second)
    masks = ((int(a), int(b)) for a, b, _ in zip(second, second, second))
    beyond = (32000, 32000)
    left, right = next(masks, beyond)
    result = []
    for a, b, y in pieces:
        cur = a
        # walk through [a, b) and keep what no interval of the second covers
        while cur < b:
            while right <= cur:
                left, right = next(masks, beyond)
            if left <= cur:
                cur = right
                continue
            end = b if b < left else left
            result.append(f" {cur} {end} {y}")
            cur = end
    sys.stdout.write(str(len(result)) + "".join(result) + "\n")


main()

if __name__ == "__main__":
    # Preserve the complete output before avoiding interpreter teardown.
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(0)
