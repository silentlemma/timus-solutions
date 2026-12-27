"""Regression probes for absolute microgram checks, including a large slice."""

import unittest
from decimal import Decimal, localcontext
from pathlib import Path

import checker


class MassCheckerTests(unittest.TestCase):
    def setUp(self):
        self.input = Path(__file__).with_name("06.in").read_text()
        self.expected = Path(__file__).with_name("06.out").read_text()

    def shifted(self, offset):
        with localcontext() as context:
            context.prec = 60
            values = checker.reference_masses(self.input)
            values[0] += Decimal(offset)
            return "\n".join(map(str, values))

    def test_stored_reference_and_whitespace(self):
        self.assertIsNone(checker.check_masses(self.input, self.expected))
        self.assertIsNone(checker.check_masses(self.input, "  " + self.expected + "\n"))

    def test_large_absolute_error_is_not_scaled_by_mass(self):
        self.assertIsNotNone(checker.check_masses(self.input, "261747.230540\n261747.030540"))

    def test_one_microgram_boundary(self):
        self.assertIsNone(checker.check_masses(self.input, self.shifted("0.000001")))
        self.assertIsNone(checker.check_masses(self.input, self.shifted("-0.000001")))
        self.assertIsNotNone(checker.check_masses(self.input, self.shifted("0.0000011")))

    def test_one_mass_per_line(self):
        values = self.expected.split()
        self.assertIsNotNone(checker.check_masses(self.input, " ".join(values)))
        self.assertIsNotNone(checker.check_masses(self.input, "\n\n".join(values)))
        self.assertIsNone(checker.check_masses(self.input, " \r\n\t".join(values)))

    def test_token_count(self):
        self.assertIsNotNone(checker.check_masses(self.input, self.expected.split()[0]))
        self.assertIsNotNone(checker.check_masses(self.input, self.expected + " 0"))

    def test_nonfinite_and_non_numeric(self):
        for token in ["NaN", "sNaN", "Infinity", "-Infinity", "mass"]:
            with self.subTest(token=token):
                self.assertIsNotNone(checker.check_masses(self.input, token + "\n261747.030540"))

    def test_decimal_token_grammar(self):
        for token in ["_1.047198_", "1_0.47198e-1", "1.047198_", "1.047198e_0", "１.０４７１９８"]:
            with self.subTest(token=token):
                self.assertIsNotNone(checker.check_masses("1 2 1", token))

    def test_accuracy_does_not_require_six_fractional_places(self):
        for token in [
            "1.04719755",
            "+1.04719755",
            "1.04719755e+0",
            "104719755.e-8",
            ".104719755e1",
        ]:
            with self.subTest(token=token):
                self.assertIsNone(checker.check_masses("1 2 1", token))

    def test_scientific_notation(self):
        actual = "\n".join(format(Decimal(token), "E") for token in self.expected.split())
        self.assertIsNone(checker.check_masses(self.input, actual))


if __name__ == "__main__":
    unittest.main()
