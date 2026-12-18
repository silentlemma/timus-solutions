"""Generator bounds include balanced replacements and the final newline."""

import io
import re
import runpy
import string
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

GENERATOR = Path(__file__).with_name("gen.py")
MOST = 10000


def message(seed, mode):
    output = io.StringIO()
    with patch("sys.argv", [str(GENERATOR), str(seed), str(mode)]), redirect_stdout(output):
        runpy.run_path(str(GENERATOR), run_name="__main__")
    return output.getvalue()


class ShortWords:
    """The longest replacement growth: every initial token is 'the '."""

    def random(self):
        return 0.5

    def choice(self, values):
        return values[0]

    def shuffle(self, values):
        pass


class GeneratorTests(unittest.TestCase):
    def check_message(self, text, mode):
        self.assertLessEqual(len(text), MOST)
        self.assertTrue(text.endswith("\n"))
        self.assertLessEqual(set(text), set(string.ascii_lowercase + " \n.,-:!?"))
        words = re.findall("[a-z]+", text)
        if mode == 2:
            self.assertEqual(words.count("tram"), words.count("trolleybus"))
        if mode == 4:
            self.assertEqual(words.count("tram") + words.count("trolleybus"), 0)

    def test_balanced_maximum_growth(self):
        with patch("random.Random", return_value=ShortWords()):
            text = message(0, 2)
        self.check_message(text, 2)
        self.assertIn("tram", text)
        self.assertIn("trolleybus", text)

    def test_seeded_modes_obey_their_contracts(self):
        for seed in range(20):
            for mode in range(1, 5):
                with self.subTest(seed=seed, mode=mode):
                    self.check_message(message(seed, mode), mode)


if __name__ == "__main__":
    unittest.main()
