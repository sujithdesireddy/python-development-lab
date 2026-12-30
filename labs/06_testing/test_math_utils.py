"""Run with: python -m unittest test_math_utils.py"""

import unittest

from math_utils import average, is_even


class TestMathUtils(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([2, 4, 6]), 4)

    def test_average_rejects_empty_list(self):
        with self.assertRaises(ValueError):
            average([])

    def test_even_and_odd(self):
        self.assertTrue(is_even(8))
        self.assertFalse(is_even(7))


if __name__ == "__main__":
    unittest.main()
