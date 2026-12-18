"""Whitespace is part of the decoded message."""

import unittest

from checker import check


class Lines(unittest.TestCase):
    def test_round_trip(self):
        for end in (b"\n", b"\r\n"):
            for encoded, text in ((b"", b""), (b"bacd", b"abcd"), (b"x  ", b" x ")):
                self.assertEqual(check(encoded, text + end), "")

    def test_errors(self):
        for answer in (b" x ", b" x\n", b"x \n", b" x  \n", b"x  \n", b" x\n\n", b" x\xff\n"):
            self.assertTrue(check(b"x  ", answer))
        self.assertTrue(check(b"", b""))
