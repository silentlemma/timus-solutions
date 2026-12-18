import sys

TIME = 30000
INPUT_BATCH_BYTES = 8192
START_BYTES = 2


def main():
    source = sys.stdin.buffer
    int(source.readline())
    # Bounded times fit unsigned 16-bit cells, without importing an array module.
    latest = memoryview(bytearray(START_BYTES * (TIME + 1))).cast("H")
    while True:
        block = source.read(INPUT_BATCH_BYTES)
        if not block:
            break
        # Complete the current input line, so every batch contains whole talk pairs.
        # map and zip parse pairs directly, without yielding each numeric token.
        values = iter(map(int, (block + source.readline()).split()))
        for start, end in zip(values, values):
            if start > latest[end]:
                latest[end] = start
    count, last = 0, 0
    # The latest start dominates other talks with this finish; compatibility is strict.
    for end, start in enumerate(latest):
        if start > last:
            count += 1
            last = end
    print(count)


main()
