import unittest

from checker import matches


class EmptyRows(unittest.TestCase):
    def test_zero_width(self):
        self.assertTrue(matches(3, 0, "\n\n\n", "\n\n\n"))
        for wrong in ("", "\n\n", "\n\n\n\n", "B\n\n\n"):
            self.assertFalse(matches(3, 0, "\n\n\n", wrong))

    def test_visible_rows(self):
        self.assertTrue(matches(2, 1, "W\nB\n", "W\nB"))
        self.assertFalse(matches(2, 1, "W\nB\n", "W B\n"))
