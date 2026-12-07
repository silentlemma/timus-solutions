"""Preserve all message whitespace while normalizing line-ending encodings."""

from pathlib import Path
import sys


def normalized(path):
    return Path(path).read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def main():
    _, reference, output = sys.argv[1:]
    if normalized(output) != normalized(reference):
        print("the complete transformed message must match, including its ending")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
