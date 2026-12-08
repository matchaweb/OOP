"""Unit tests for Summary."""

import unittest

from statease import Correlation, Dataset, Mean, StdDev, Summary


class TestSummary(unittest.TestCase):
    def setUp(self):
        self.data = Dataset([10, 20, 20, 30, 40, 50], "Grades")
        self.summary = Summary(self.data)

    def test_default_statistics(self):
        self.assertEqual(list(self.summary.run()),
                         ["Mean", "Median", "Mode", "Variance", "StdDev"])
        self.assertEqual(len(self.summary), 5)

    def test_default_results(self):
        results = self.summary.run()
        self.assertAlmostEqual(results["Mean"], 170 / 6)
        self.assertEqual(results["Median"], 25)
        self.assertEqual(results["Mode"], [20])
        self.assertAlmostEqual(results["StdDev"], results["Variance"] ** 0.5)

    def test_add_stat(self):
        other = Dataset([1, 2, 3, 4, 5, 6])
        self.summary.add_stat(Correlation(self.data, other))
        self.assertEqual(len(self.summary), 6)
        self.assertIn("Correlation", self.summary.run())

    def test_add_stat_rejects_non_stat(self):
        with self.assertRaises(TypeError):
            self.summary.add_stat("Mean")

    def test_add_stat_rejects_other_dataset(self):
        with self.assertRaises(ValueError):
            self.summary.add_stat(Correlation(Dataset([1, 2]), Dataset([3, 4])))

    def test_add_stat_rejects_duplicate(self):
        with self.assertRaises(ValueError):
            self.summary.add_stat(Mean(self.data))
        with self.assertRaises(ValueError):
            self.summary.add_stat(StdDev(self.data, sample=True))

    def test_requires_dataset(self):
        with self.assertRaises(TypeError):
            Summary([1, 2, 3])

    def test_accessors_return_safe_values(self):
        self.assertIs(self.summary.dataset(), self.data)
        self.summary.stats().clear()          # clears the copy only
        self.assertEqual(len(self.summary), 5)

    def test_repr(self):
        self.assertEqual(repr(self.summary), "Summary(dataset='Grades', stats=5)")

    def test_str_report(self):
        report = str(self.summary)
        self.assertTrue(report.startswith("Summary of 'Grades' (6 values)"))
        for name in ("Mean", "Median", "Mode", "Variance", "StdDev"):
            self.assertIn(name, report)

    def test_polymorphism_one_call_many_behaviours(self):
        # run() calls compute() on every statistic the same way.
        self.assertEqual(len({type(s) for s in self.summary.stats()}), 5)
        self.assertEqual(len(self.summary.run()), 5)


if __name__ == "__main__":
    unittest.main()
