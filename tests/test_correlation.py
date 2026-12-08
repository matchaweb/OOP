"""Unit tests for Correlation."""

import unittest

from statease import Correlation, Dataset


class TestCorrelation(unittest.TestCase):
    def test_perfect_positive(self):
        hours = Dataset([1, 2, 3, 4, 5], "Study Hours")
        scores = Dataset([60, 70, 80, 90, 100], "Scores")
        self.assertAlmostEqual(Correlation(hours, scores).compute(), 1.0)

    def test_perfect_negative(self):
        result = Correlation(Dataset([1, 2, 3]), Dataset([6, 4, 2])).compute()
        self.assertAlmostEqual(result, -1.0)

    def test_no_linear_relationship(self):
        result = Correlation(Dataset([1, 2, 3, 4, 5]),
                             Dataset([2, 1, 4, 1, 2])).compute()
        self.assertAlmostEqual(result, 0.0)

    def test_known_value(self):
        # 0.9017000959648741 is the reference answer given by Python's
        # statistics.correlation() (Python 3.10+). It is written in directly
        # so this test also runs on older Python versions.
        x = Dataset([1, 3, 2, 6, 5, 4, 8, 9])
        y = Dataset([2, 4, 4, 4, 5, 5, 7, 9])
        self.assertAlmostEqual(Correlation(x, y).compute(), 0.9017000959648741)

    def test_symmetric(self):
        x, y = Dataset([1, 3, 2, 6]), Dataset([2, 4, 4, 9])
        self.assertAlmostEqual(Correlation(x, y).compute(),
                               Correlation(y, x).compute())

    def test_other_accessor(self):
        x, y = Dataset([1, 2]), Dataset([3, 4])
        self.assertIs(Correlation(x, y).other(), y)

    def test_length_mismatch(self):
        with self.assertRaises(ValueError):
            Correlation(Dataset([1, 2, 3]), Dataset([1, 2]))

    def test_other_must_be_dataset(self):
        with self.assertRaises(TypeError):
            Correlation(Dataset([1, 2]), [1, 2])

    def test_constant_data_is_undefined(self):
        with self.assertRaises(ValueError):
            Correlation(Dataset([5, 5, 5]), Dataset([1, 2, 3])).compute()

    def test_single_value_is_undefined(self):
        with self.assertRaises(ValueError):
            Correlation(Dataset([1]), Dataset([2])).compute()


if __name__ == "__main__":
    unittest.main()
