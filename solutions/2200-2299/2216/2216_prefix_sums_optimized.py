from array import array
from itertools import accumulate
from sys import stdin, stdout, stderr
from os import _exit

BLOCK_SIZE = 4096


def numbers():
    pending = b""
    while block := stdin.buffer.read(BLOCK_SIZE):
        fields = (pending + block).split()
        pending = fields.pop() if fields and not block[-1:].isspace() else b""
        yield from map(int, fields)
    if pending:
        yield int(pending)


def main():
    values = numbers()
    floors, _ = next(values), next(values)
    if floors == 1:
        print(-1)
        return
    # Entry i tracks the gap between floors i+1 and i+2.
    difference = array("i", [0]) * floors
    for left, right in zip(values, values):
        difference[left - 1] += 1
        difference[right - 1] -= 1
    # The final entry is beyond the last gap.
    difference.pop()
    print(min(accumulate(difference)))


if __name__ == "__main__":
    main()

if __name__ == "__main__":
    stdout.flush()
    stderr.flush()
    _exit(0)
