"""Unit tests for BaseStat (the abstract parent)."""

import unittest

from statease import BaseStat, Dataset, Mean, Median


class TestBaseStat(unittest.TestCase):
    def test_cannot_instantiate_abstract_class(self):
        with self.assertRaises(TypeError):
            BaseStat(Dataset([1, 2]))

    def test_child_without_compute_cannot_be_created(self):
        class Broken(BaseStat):
            pass
        with self.assertRaises(TypeError):
            Broken(Dataset([1]))

    def test_requires_a_dataset(self):
        with self.assertRaises(TypeError):
            Mean([1, 2, 3])

    def test_accessors(self):
        data = Dataset([1, 2], "D")
        stat = Mean(data)
        self.assertIs(stat.dataset(), data)
        self.assertEqual(stat.name(), "Mean")

    def test_repr(self):
        self.assertEqual(repr(Mean(Dataset([1, 2], "D"))),
                         "Mean(Dataset(D, [1, 2]))")

    def test_lt_compares_results(self):
        small, big = Mean(Dataset([1, 2])), Mean(Dataset([10, 20]))
        self.assertTrue(small < big)
        self.assertFalse(big < small)

    def test_lt_works_across_different_stats(self):
        data = Dataset([1, 2, 3, 100])
        self.assertTrue(Median(data) < Mean(data))   # 2.5 < 26.5

    def test_lt_with_non_stat_raises_type_error(self):
        with self.assertRaises(TypeError):
            Mean(Dataset([1, 2])) < 5

    def test_sorting_stats(self):
        stats = [Mean(Dataset([30])), Mean(Dataset([10])), Mean(Dataset([20]))]
        self.assertEqual([s.compute() for s in sorted(stats)], [10, 20, 30])


if __name__ == "__main__":
    unittest.main()
