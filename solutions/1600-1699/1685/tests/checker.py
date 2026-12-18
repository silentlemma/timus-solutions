"""Check the exact line ending and replay the forward encoding."""

import sys
from pathlib import Path


def check(encoded, answer):
    if not answer.endswith(b"\n"):
        return "missing final newline"
    text = answer.removesuffix(b"\n").removesuffix(b"\r")
    if len(text) != len(encoded):
        return "decoded length mismatch"
    if not text.isascii() or b"\n" in text or b"\r" in text:
        return "expected one ASCII line"
    result = bytearray()

    def encode(start, size):
        if size:
            left = (size - 1) // 2
            result.append(text[start + left])
            encode(start, left)
            encode(start + left + 1, size - left - 1)

    encode(0, len(text))
    return "" if result == encoded else "encoding mismatch"


if __name__ == "__main__":
    source, _, output = sys.argv[1:4]
    error = check(Path(source).read_bytes().rstrip(b"\r\n"), Path(output).read_bytes())
    print(error or "OK")
    sys.exit(int(bool(error)))
