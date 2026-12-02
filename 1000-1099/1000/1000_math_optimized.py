import os
from sys import stdout

# Read the two tokens as raw bytes without creating a text-decoding wrapper.
left, right = map(int, open(0, "rb", buffering=0).read().split())
print(left + right)

# The answer is flushed before interpreter teardown is skipped.
stdout.flush()
os._exit(0)
