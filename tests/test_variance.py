"""Unit tests for Variance."""

import statistics
import unittest

from statease import Dataset, Variance


class TestVariance(unittest.TestCase):
    def setUp(self):
        self.data = Dataset([10, 20, 30, 40, 50], "Grades")

    def test_population_variance(self):
        self.assertAlmostEqual(Variance(self.data).compute(), 200.0)

    def test_sample_variance(self):
        self.assertAlmostEqual(Variance(self.data, sample=True).compute(), 250.0)

    def test_default_is_population(self):
        self.assertFalse(Variance(self.data).is_sample())
        self.assertTrue(Variance(self.data, sample=True).is_sample())

    def test_constant_data_has_zero_variance(self):
        self.assertEqual(Variance(Dataset([3, 3, 3])).compute(), 0)

    def test_single_value_population(self):
        self.assertEqual(Variance(Dataset([5])).compute(), 0)

    def test_sample_needs_two_values(self):
        with self.assertRaises(ValueError):
            Variance(Dataset([5]), sample=True).compute()

    def test_matches_python_statistics(self):
        values = [2, 4, 4, 4, 5, 5, 7, 9]
        data = Dataset(values)
        self.assertAlmostEqual(Variance(data).compute(),
                               statistics.pvariance(values))
        self.assertAlmostEqual(Variance(data, sample=True).compute(),
                               statistics.variance(values))


if __name__ == "__main__":
    unittest.main()
