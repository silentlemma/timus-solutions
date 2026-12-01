import os
from sys import stdout
import sys

TOTAL_TASKS = 12
FIRST_HOUR_MINUTES = 60
MINUTES_PER_TASK = 45
CONTEST_MINUTES = 300

first_hour = int(sys.stdin.buffer.read())
finish = FIRST_HOUR_MINUTES + (TOTAL_TASKS - first_hour) * MINUTES_PER_TASK
print("YES" if finish <= CONTEST_MINUTES else "NO")

# Flush the complete answer before skipping interpreter teardown.
stdout.flush()
os._exit(0)
