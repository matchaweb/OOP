"""Unit tests for Mode."""

import unittest

from statease import Dataset, Mode


class TestMode(unittest.TestCase):
    def test_single_mode(self):
        data = Dataset([10, 20, 20, 30, 40, 20], "Grades")
        self.assertEqual(Mode(data).compute(), [20])

    def test_multiple_modes(self):
        self.assertEqual(Mode(Dataset([1, 1, 2, 2, 3])).compute(), [1, 2])

    def test_all_values_unique(self):
        self.assertEqual(Mode(Dataset([3, 1, 2])).compute(), [1, 2, 3])

    def test_single_value(self):
        self.assertEqual(Mode(Dataset([5])).compute(), [5])

    def test_floats(self):
        self.assertEqual(Mode(Dataset([1.5, 1.5, 2.0])).compute(), [1.5])

    def test_always_returns_a_list(self):
        self.assertIsInstance(Mode(Dataset([1, 2, 2])).compute(), list)


if __name__ == "__main__":
    unittest.main()
