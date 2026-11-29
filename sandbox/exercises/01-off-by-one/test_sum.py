import unittest

from sum import sum_numbers


class TestSum(unittest.TestCase):
    def test_sum_includes_last(self):
        self.assertEqual(sum_numbers([1, 2, 3, 4]), 10)

    def test_empty(self):
        self.assertEqual(sum_numbers([]), 0)

    def test_single(self):
        self.assertEqual(sum_numbers([7]), 7)


if __name__ == "__main__":
    unittest.main()
