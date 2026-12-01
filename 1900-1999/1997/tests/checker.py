"""Validate any explanation pairing every event exactly once."""

from pathlib import Path
import sys


def has_explanation(a, b, records):
    entries = [time for time, direction in records if direction == 0]
    exits = [time for time, direction in records if direction == 1]
    if len(entries) != len(exits):
        return False
    rows = []
    for entry in entries:
        row = 0
        for index, exit_time in enumerate(exits):
            duration = exit_time - entry
            if duration > 0 and (duration <= b or duration >= a):
                row |= 1 << index
        if not row:
            return False
        rows.append(row)
    matched = [-1] * len(exits)
    seen = 0

    def augment(vertex):
        nonlocal seen
        candidates = rows[vertex] & ~seen
        while candidates:
            bit = candidates & -candidates
            seen |= bit
            target = bit.bit_length() - 1
            owner = matched[target]
            if owner < 0 or augment(owner):
                matched[target] = vertex
                return True
            candidates = rows[vertex] & ~seen
        return False

    # Constrained arrivals first; each search may rearrange earlier assignments.
    for vertex in sorted(range(len(rows)), key=lambda index: rows[index].bit_count()):
        seen = 0
        if not augment(vertex):
            return False
    return True


def judge(a, b, records, output):
    tokens = output.split()
    if tokens == ["Liar"]:
        feasible = has_explanation(a, b, records)
        return (not feasible, "ok" if not feasible else "a legal explanation exists")
    if tokens[:2] != ["No", "reason"]:
        return False, "wrong answer header"
    entries = {time for time, direction in records if direction == 0}
    exits = {time for time, direction in records if direction == 1}
    if len(entries) != len(exits) or len(tokens) != 2 + 2 * len(entries):
        return False, "wrong number of pairs"
    try:
        values = list(map(int, tokens[2:]))
    except ValueError:
        return False, "pair contains a noninteger"
    for position in range(0, len(values), 2):
        entry, exit_time = values[position : position + 2]
        if entry not in entries or exit_time not in exits:
            return False, "unknown or reused event"
        duration = exit_time - entry
        if duration <= 0 or not (duration <= b or duration >= a):
            return False, "forbidden duration"
        entries.remove(entry)
        exits.remove(exit_time)
    return (not entries and not exits, "ok")


def main():
    data = list(map(int, Path(sys.argv[1]).read_text().split()))
    a, b, count = data[:3]
    records = list(zip(data[3::2], data[4::2]))
    if len(data) != 3 + 2 * count or len(records) != count:
        raise ValueError("wrong event count in input")
    # Argument 2 is retained for the runner protocol, never used as an oracle.
    passed, detail = judge(a, b, records, Path(sys.argv[3]).read_text())
    print(detail)
    raise SystemExit(0 if passed else 1)


def self_test():
    """Regress against exhaustive pairing, answer validation and the CLI."""
    from itertools import combinations, permutations
    import subprocess
    from tempfile import TemporaryDirectory
    import unittest

    class CheckerTests(unittest.TestCase):
        def test_exhaustive_pairings(self):
            checked = 0
            for visitors in range(1, 6):
                times = tuple(range(1, 2 * visitors + 1))
                for entries in combinations(times, visitors):
                    exits = tuple(time for time in times if time not in entries)
                    records = [(time, int(time not in entries)) for time in times]
                    for b in range(1, 7):
                        for a in range(b + 2, 9):
                            feasible = any(
                                all(
                                    exit_time > entry and not b < exit_time - entry < a
                                    for entry, exit_time in zip(entries, ordered)
                                )
                                for ordered in permutations(exits)
                            )
                            self.assertEqual(has_explanation(a, b, records), feasible)
                            self.assertEqual(judge(a, b, records, "Liar")[0], not feasible)
                            checked += 1
            self.assertEqual(checked, 7350)

        def test_duration_boundaries(self):
            for duration, feasible in [(1, True), (2, True), (3, False), (6, False), (7, True)]:
                records = [(1, 0), (1 + duration, 1)]
                self.assertEqual(has_explanation(7, 2, records), feasible)
                self.assertEqual(judge(7, 2, records, f"No reason 1 {1 + duration}")[0], feasible)
            self.assertFalse(has_explanation(7, 2, [(1, 1), (2, 0)]))
            self.assertFalse(has_explanation(7, 2, [(1, 0), (2, 0)]))

        def test_valid_witness_and_pair_order(self):
            records = [(1, 0), (10, 0), (11, 1), (14, 1)]
            for output in ["No reason 10 11 1 14", "No reason 1 14 10 11"]:
                self.assertTrue(judge(10, 2, records, output)[0])
            self.assertFalse(judge(10, 2, records, "Liar")[0])

        def test_reject_malformed_or_invalid_witnesses(self):
            records = [(1, 0), (10, 0), (11, 1), (14, 1)]
            for output in [
                "",
                "No",
                "No reason 10 11",
                "No reason 10 11 1 14 extra",
                "Liar extra",
                "No reason 10 11 10 14",
                "No reason 10 11 1 11",
                "No reason 2 14 10 11",
                "No reason 1 11 10 14",
                "No reason 1 14 10 word",
                "No Reason 1 14 10 11",
                "No reason 11 10 1 14",
            ]:
                with self.subTest(output=output):
                    self.assertFalse(judge(10, 2, records, output)[0])

        def run_checker(self, data, expected, actual):
            with TemporaryDirectory() as directory:
                root = Path(directory)
                input_path, expected_path, actual_path = (
                    root / name for name in ["in", "out", "actual"]
                )
                input_path.write_text(data)
                if expected is not None:
                    expected_path.write_text(expected)
                actual_path.write_text(actual)
                result = subprocess.run(
                    [
                        sys.executable,
                        str(Path(__file__).with_name("checker.py")),
                        str(input_path),
                        str(expected_path),
                        str(actual_path),
                    ],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertIn(result.returncode, [0, 1], result.stderr)
                self.assertEqual(result.stderr, "")
                return result.returncode == 0

        def test_expected_file_is_not_a_feasibility_oracle(self):
            data = "10 2\n4\n1 0\n10 0\n11 1\n14 1\n"
            self.assertFalse(self.run_checker(data, "Liar", "Liar"))
            self.assertTrue(self.run_checker(data, "Liar", "No reason 10 11 1 14"))
            self.assertTrue(self.run_checker(data, None, "No reason 10 11 1 14"))
            self.assertTrue(self.run_checker("7 2\n2\n1 0\n5 1\n", "No reason 1 5", "Liar"))

    suite = unittest.defaultTestLoader.loadTestsFromTestCase(CheckerTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() else 1)


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    else:
        main()
