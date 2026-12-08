"""Unit tests for the helper functions in utils.py."""

import unittest

from statease.utils import format_result, is_number, to_dataset, validate_numbers


class TestUtils(unittest.TestCase):
    def test_is_number(self):
        self.assertTrue(is_number(3))
        self.assertTrue(is_number(2.5))
        self.assertFalse(is_number("3"))
        self.assertFalse(is_number(True))
        self.assertFalse(is_number(None))

    def test_validate_numbers_returns_new_list(self):
        source = (1, 2, 3)
        self.assertEqual(validate_numbers(source), [1, 2, 3])

    def test_validate_numbers_errors(self):
        with self.assertRaises(ValueError):
            validate_numbers([])
        with self.assertRaises(TypeError):
            validate_numbers([1, "a"])
        with self.assertRaises(ValueError):
            validate_numbers([float("nan")])
        with self.assertRaises(TypeError):
            validate_numbers(42)

    def test_format_result(self):
        self.assertEqual(format_result(3.14159265, 2), 3.14)
        self.assertEqual(format_result(7), 7)
        self.assertEqual(format_result([1, 2]), [1, 2])

    def test_to_dataset(self):
        data = to_dataset(range(3), name="r")
        self.assertEqual(data.values(), [0, 1, 2])
        self.assertEqual(data.name(), "r")


if __name__ == "__main__":
    unittest.main()
