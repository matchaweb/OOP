"""Unit tests for Dataset."""

import unittest

from statease import Dataset


class TestDataset(unittest.TestCase):
    def setUp(self):
        self.data = Dataset([10, 20, 30, 40, 50], "Grades")

    # ---- normal cases ----
    def test_values_and_name(self):
        self.assertEqual(self.data.values(), [10, 20, 30, 40, 50])
        self.assertEqual(self.data.name(), "Grades")

    def test_default_name(self):
        self.assertEqual(Dataset([1]).name(), "Dataset")

    def test_add(self):
        self.data.add(60)
        self.assertEqual(self.data.values(), [10, 20, 30, 40, 50, 60])
        self.assertEqual(len(self.data), 6)

    def test_accepts_floats_and_negatives(self):
        self.assertEqual(Dataset([-1.5, 2, 0]).values(), [-1.5, 2, 0])

    def test_accepts_any_iterable(self):
        self.assertEqual(Dataset(range(3)).values(), [0, 1, 2])
        self.assertEqual(Dataset((1, 2)).values(), [1, 2])

    def test_input_list_is_not_shared(self):
        source = [1, 2, 3]
        data = Dataset(source)
        source.append(99)
        self.assertEqual(data.values(), [1, 2, 3])

    # ---- encapsulation ----
    def test_values_returns_copy(self):
        self.data.values().append(999)
        self.assertEqual(len(self.data), 5)

    def test_private_attribute_not_accessible_by_plain_name(self):
        with self.assertRaises(AttributeError):
            getattr(self.data, "__values")
        with self.assertRaises(AttributeError):
            getattr(self.data, "_values")

    # ---- error cases ----
    def test_empty_rejected(self):
        with self.assertRaises(ValueError):
            Dataset([])

    def test_text_rejected(self):
        with self.assertRaises(TypeError):
            Dataset([1, "two", 3])

    def test_bool_rejected(self):
        with self.assertRaises(TypeError):
            Dataset([True, False])

    def test_none_rejected(self):
        with self.assertRaises(TypeError):
            Dataset([None])

    def test_nan_and_infinity_rejected(self):
        with self.assertRaises(ValueError):
            Dataset([1, float("nan")])
        with self.assertRaises(ValueError):
            Dataset([float("inf")])

    def test_not_iterable_rejected(self):
        with self.assertRaises(TypeError):
            Dataset(5)

    def test_blank_name_rejected(self):
        with self.assertRaises(ValueError):
            Dataset([1], "   ")
        with self.assertRaises(ValueError):
            Dataset([1], 123)

    def test_add_invalid_rejected_and_data_unchanged(self):
        with self.assertRaises(TypeError):
            self.data.add("60")
        self.assertEqual(len(self.data), 5)

    # ---- dunder methods ----
    def test_len(self):
        self.assertEqual(len(self.data), 5)

    def test_repr(self):
        self.assertEqual(repr(Dataset([1, 2], "X")), "Dataset(X, [1, 2])")

    def test_eq_compares_values_not_names(self):
        self.assertEqual(Dataset([1, 2], "a"), Dataset([1, 2], "b"))
        self.assertNotEqual(Dataset([1, 2]), Dataset([1, 3]))

    def test_eq_with_other_type(self):
        self.assertNotEqual(self.data, [10, 20, 30, 40, 50])

    def test_iter_and_getitem(self):
        self.assertEqual(list(self.data), [10, 20, 30, 40, 50])
        self.assertEqual(self.data[0], 10)
        self.assertEqual(self.data[-1], 50)
        self.assertEqual(max(self.data), 50)


if __name__ == "__main__":
    unittest.main()
