import os
from sys import stdout

small, middle, large = sorted(map(int, open(0, "rb", buffering=0).read().split()))
# For sorted nonnegative operands, one of these two forms attains the minimum.
# other expressions can tie when an operand is zero or one.
print(min(small - middle - large, small - middle * large))

# The answer is flushed before interpreter teardown is skipped.
stdout.flush()
os._exit(0)
