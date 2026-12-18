"""Independent exact-cover tilings and adversarial candidate-output checks."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

HERE = Path(__file__).resolve().parent


def exact_cover(side, hole):
    triples = []
    for r in range(side - 1):
        for c in range(side - 1):
            square = [r * side + c, r * side + c + 1, (r + 1) * side + c, (r + 1) * side + c + 1]
            for omitted in square:
                triple = tuple(x for x in square if x != omitted)
                if hole not in triple:
                    triples.append(triple)
    full = (1 << (side * side)) - 1

    def search(occupied):
        if occupied == full:
            return []
        first = next(i for i in range(side * side) if not occupied >> i & 1)
        for triple in triples:
            mask = sum(1 << x for x in triple)
            if first in triple and not occupied & mask:
                rest = search(occupied | mask)
                if rest is not None:
                    return [triple] + rest
        return None

    result = search(1 << hole)
    assert result is not None
    values = [0] * (side * side)
    for label, triple in enumerate(result, 1):
        for cell in triple:
            values[cell] = label
    return values


class CheckerTests(unittest.TestCase):
    def check(self, n, hole, raw, expected):
        side = 1 << n
        with TemporaryDirectory() as temporary:
            base = Path(temporary)
            inp, out, ref = [base / name for name in ("in", "out", "ref")]
            row, col = divmod(hole, side)
            inp.write_text(f"{n}\n{row + 1} {col + 1}\n", encoding="utf-8")
            out.write_bytes(raw)
            ref.write_bytes(b"not a canonical tiling")
            result = subprocess.run(
                [sys.executable, str(HERE / "checker.py"), str(inp), str(ref), str(out)],
                capture_output=True,
                check=False,
            )
        self.assertEqual(result.returncode == 0, expected, (result.stdout, result.stderr))
        self.assertNotIn(b"Traceback", result.stderr)
        self.assertTrue(result.stdout.strip(), "checker must explain either verdict")
        self.assertLessEqual(len(result.stdout), 200)

    def test_independent_exact_covers_and_relabellings(self):
        for n in (1, 2):
            side = 1 << n
            pieces = (side * side - 1) // 3
            for hole in range(side * side):
                values = exact_cover(side, hole)
                for reverse in (False, True):
                    alternate = [pieces + 1 - v if reverse and v else v for v in values]
                    raw = (" \t".join(map(str, alternate)) + "\n").encode()
                    self.check(n, hole, raw, True)

    def test_rejects_malformed_tokens_without_traceback(self):
        for raw in (
            b"0 1 1 x",
            b"0 0_1 1 1",
            "0 １ 1 1".encode(),
            b"0 1 1 1_0",
            b"0 1 1 \xff",
            b"0 1 1",
            b"0 1 1 1 1",
            b"-1",
            b"0 " + b"9" * 4000 + b" 1 1",
            b"0 " + b"9" * 5000 + b" 1 1",
        ):
            self.check(1, 0, raw, False)

    def test_rejects_invalid_geometry_and_missing_hole(self):
        valid = exact_cover(4, 0)
        changed = valid.copy()
        changed[0] = 1
        self.check(2, 0, " ".join(map(str, changed)).encode(), False)
        changed = valid.copy()
        changed[1] = 0
        self.check(2, 0, " ".join(map(str, changed)).encode(), False)
        changed = valid.copy()
        changed[1] = 6
        self.check(2, 0, " ".join(map(str, changed)).encode(), False)
        # Swapping distant nonzero cells preserves multiplicities, but breaks geometry.
        broken = False
        for i in range(1, 16):
            for j in range(i + 1, 16):
                if valid[i] == valid[j]:
                    continue
                changed = valid.copy()
                changed[i], changed[j] = changed[j], changed[i]
                groups = [
                    [divmod(k, 4) for k, v in enumerate(changed) if v == label]
                    for label in range(1, 6)
                ]
                if any(
                    max(r for r, _ in g) - min(r for r, _ in g) > 1
                    or max(c for _, c in g) - min(c for _, c in g) > 1
                    for g in groups
                ):
                    self.check(2, 0, " ".join(map(str, changed)).encode(), False)
                    broken = True
                    break
            if broken:
                break
        self.assertTrue(broken)


if __name__ == "__main__":
    unittest.main()
