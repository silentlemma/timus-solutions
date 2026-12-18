"""Preserve every name character while allowing terminal newline characters."""

from pathlib import Path
import sys


def roster(text):
    # Line-ending normalization must not strip spaces belonging to names.
    return text.replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")


def main():
    _, reference, output = sys.argv[1:]
    expected = Path(reference).read_text(encoding="utf-8")
    actual = Path(output).read_text(encoding="utf-8")
    if roster(actual) != roster(expected):
        print("house blocks and complete name lines must match")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
