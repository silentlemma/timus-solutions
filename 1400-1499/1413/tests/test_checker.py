import unittest

from checker import check


class Positions(unittest.TestCase):
    def test_precision(self):
        data = b"9" * 575389 + b"4" * 406861
        check(data, b"0.46372014639352 406861.4637201464")
        with self.assertRaises(ValueError):
            check(data, b"0.4637201465 406861.4637201465")

    def test_stop_and_format(self):
        check(b"680444", b"1 1")
        check(b"55", b"1e-10 -1e-10")
        for bad in (b"0", b"0 0 0", b"nan 0", b"inf 0", b"0_0 0", b"0 -1.01e-10"):
            with self.assertRaises(ValueError):
                check(b"5", bad)
