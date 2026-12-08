"""Unit tests for Median."""

import statistics
import unittest

from statease import Dataset, Median


class TestMedian(unittest.TestCase):
    def test_odd_count(self):
        self.assertEqual(Median(Dataset([10, 20, 30, 40, 50])).compute(), 30)

    def test_even_count_averages_middle_two(self):
        self.assertEqual(Median(Dataset([4, 1, 3, 2])).compute(), 2.5)

    def test_unsorted_input(self):
        self.assertEqual(Median(Dataset([50, 10, 30])).compute(), 30)

    def test_original_data_not_modified(self):
        data = Dataset([3, 1, 2])
        Median(data).compute()
        self.assertEqual(data.values(), [3, 1, 2])

    def test_single_value(self):
        self.assertEqual(Median(Dataset([9])).compute(), 9)

    def test_matches_python_statistics(self):
        values = [85, 90, 78, 92, 88, 76, 95, 90]
        self.assertEqual(Median(Dataset(values)).compute(),
                         statistics.median(values))


if __name__ == "__main__":
    unittest.main()
