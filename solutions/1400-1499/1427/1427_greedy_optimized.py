import os
from sys import stdin, stdout


def messages(n, m, text):
    size = len(text)
    if n == m or n >= size:
        return (size + n - 1) // n
    letters = b" ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    table = bytearray(256)
    for letter in letters:
        table[letter] = 1
    # Map every non-letter other than space to zero for fast run boundaries.
    marked = text.translate(table)
    longer = b"\x01" * (n + 1)
    count = pos = 0
    while pos < size:
        start = marked.find(longer, pos)
        if start < 0:
            return count + (size - pos + n - 1) // n
        # All earlier greedy steps have length n. Round up to their next boundary.
        short = (start - pos + n - 1) // n
        count += short
        pos += short * n
        end = marked.find(0, start + n + 1)
        if end < 0:
            end = size
        # Batch the greedy messages in this run. No later search revisits its letters.
        full, tail = divmod(end - pos, m)
        count += full
        pos += full * m
        if tail:
            count += 1
            pos += max(n, tail)
    return count


minimum, maximum = map(int, stdin.buffer.readline().split())
line = stdin.buffer.readline().rstrip(b"\r\n")
print(messages(minimum, maximum, line))

# Flush the complete answer before skipping interpreter teardown.
stdout.flush()
os._exit(0)
