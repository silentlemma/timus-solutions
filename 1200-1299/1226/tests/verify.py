"""Check every retained runner output against byte-level word reversal.

Run from the repository root after run_tests.py 1226:
    python 1200-1299/1226/tests/verify.py .run/1226/inputs .run/1226/out
Unlike the exact comparison mode, this also checks final whitespace.
"""

from pathlib import Path
import sys


def reversed_words(data):
    result = bytearray(data)
    start = 0
    while start < len(data):
        value = data[start]
        if not (65 <= value <= 90 or 97 <= value <= 122):
            start += 1
            continue
        end = start + 1
        while end < len(data) and (65 <= data[end] <= 90 or 97 <= data[end] <= 122):
            end += 1
        result[start:end] = data[start:end][::-1]
        start = end
    return bytes(result)


def main():
    inputs, outputs = map(Path, sys.argv[1:])
    cases = sorted(inputs.glob("*.in"))
    programs = sorted(path for path in outputs.iterdir() if path.is_dir())
    if not cases or not programs:
        raise SystemExit("No runner inputs or program outputs found")
    checked = 0
    for case in cases:
        expected = reversed_words(case.read_bytes())
        for program in programs:
            actual = program / (case.stem + ".out")
            if actual.read_bytes() != expected:
                raise SystemExit(f"Byte mismatch: {program.name}, {case.name}")
            checked += 1
    print(f"Verified {checked} complete byte outputs from {len(programs)} programs")


if __name__ == "__main__":
    main()
