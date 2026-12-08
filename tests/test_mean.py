"""Unit tests for Mean."""

import statistics
import unittest

from statease import Dataset, Mean


class TestMean(unittest.TestCase):
    def test_mean(self):
        data = Dataset([10, 20, 30, 40, 50])
        self.assertEqual(Mean(data).compute(), 30)

    def test_float_result(self):
        self.assertAlmostEqual(Mean(Dataset([1, 2])).compute(), 1.5)

    def test_negative_numbers(self):
        self.assertEqual(Mean(Dataset([-2, 2])).compute(), 0)

    def test_single_value(self):
        self.assertEqual(Mean(Dataset([7])).compute(), 7)

    def test_matches_python_statistics(self):
        values = [85, 90, 78, 92, 88, 76, 95, 90]
        self.assertAlmostEqual(Mean(Dataset(values)).compute(),
                               statistics.mean(values))

    def test_reflects_added_values(self):
        data = Dataset([10, 20])
        stat = Mean(data)
        data.add(60)
        self.assertEqual(stat.compute(), 30)


if __name__ == "__main__":
    unittest.main()
