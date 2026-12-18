"""Accept any well-formed clock time with minimum total forward winding."""

import re
import sys
from pathlib import Path

DIAL = 12 * 60 * 60
MAX_CLOCKS = 50000
TIME = re.compile(r"(?:0?[1-9]|1[0-2]):[0-5][0-9]:[0-5][0-9]")


def fail(message):
    print(message)
    raise SystemExit(1)


def parse_time(word):
    if TIME.fullmatch(word) is None:
        raise ValueError("expected one time h:mm:ss with valid hour, minute and second")
    hour, minute, second = map(int, word.split(":"))
    return (hour % 12) * 60 * 60 + minute * 60 + second


def read_clocks(path):
    words = Path(path).read_text(encoding="utf-8").split()
    if not words:
        raise ValueError("missing clock count")
    count = int(words[0])
    if not 1 <= count <= MAX_CLOCKS or len(words) != count + 1:
        raise ValueError("invalid clock count")
    frequency = [0] * DIAL
    for word in words[1:]:
        frequency[parse_time(word)] += 1
    return count, frequency


def minimum_cost(count, frequency):
    cost = sum((DIAL - time) * at for time, at in enumerate(frequency) if time)
    best = cost
    for time in range(1, DIAL):
        # Advancing the target adds one per clock; clocks at the new time wrap
        # from a full turn minus one to zero and remove one complete turn.
        cost += count - DIAL * frequency[time]
        best = min(best, cost)
    return best


def cost_at(target, frequency):
    return sum(((target - time) % DIAL) * at for time, at in enumerate(frequency))


def main():
    if len(sys.argv) != 4:
        fail("usage: checker input expected output")
    source, _expected, output = sys.argv[1:]
    try:
        count, frequency = read_clocks(source)
        target = parse_time(Path(output).read_text(encoding="utf-8").strip())
    except (OSError, UnicodeError, ValueError) as error:
        fail(str(error))
    # Expected files retain canonical examples; the input defines every optimum.
    if cost_at(target, frequency) != minimum_cost(count, frequency):
        fail("the chosen time does not minimize total forward winding")


if __name__ == "__main__":
    main()
