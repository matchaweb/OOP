"""Unit tests for StdDev."""

import math
import statistics
import unittest

from statease import BaseStat, Dataset, StdDev, Variance


class TestStdDev(unittest.TestCase):
    def setUp(self):
        self.data = Dataset([10, 20, 30, 40, 50], "Grades")

    def test_standard_deviation(self):
        self.assertAlmostEqual(StdDev(self.data).compute(), 14.142135623730951)

    def test_is_square_root_of_variance(self):
        self.assertAlmostEqual(StdDev(self.data).compute(),
                               math.sqrt(Variance(self.data).compute()))

    def test_sample_option(self):
        self.assertAlmostEqual(StdDev(self.data, sample=True).compute(),
                               statistics.stdev(self.data.values()))
        self.assertTrue(StdDev(self.data, sample=True).is_sample())

    def test_constant_data_is_zero(self):
        self.assertEqual(StdDev(Dataset([4, 4, 4])).compute(), 0)

    def test_sample_needs_two_values(self):
        with self.assertRaises(ValueError):
            StdDev(Dataset([5]), sample=True).compute()

    def test_is_a_basestat(self):
        self.assertIsInstance(StdDev(self.data), BaseStat)

    def test_matches_python_statistics(self):
        values = [2, 4, 4, 4, 5, 5, 7, 9]
        self.assertAlmostEqual(StdDev(Dataset(values)).compute(),
                               statistics.pstdev(values))


if __name__ == "__main__":
    unittest.main()
