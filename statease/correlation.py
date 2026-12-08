
"""Correlation module: relationship between two datasets."""

import math

from .base_stat import BaseStat
from .dataset import Dataset


class Correlation(BaseStat):
    """Calculates the correlation between two datasets.

    Args:
        dataset (Dataset): The first dataset.
        other (Dataset): The second dataset. Must be the same length.

    Raises:
        TypeError: If ``other`` is not a :class:`Dataset`.
        ValueError: If the two datasets have different lengths.

    Example:
        >>> from statease import Dataset
        >>> hours = Dataset([1, 2, 3, 4, 5], "Study Hours")
        >>> scores = Dataset([60, 70, 80, 90, 100], "Scores")
        >>> round(Correlation(hours, scores).compute(), 4)
        1.0
    """

    def __init__(self, dataset, other):
        """Initialize correlation with two datasets."""
        super().__init__(dataset)
        if not isinstance(other, Dataset):
            raise TypeError("other must be a Dataset instance.")
        if len(other) != len(dataset):
            raise ValueError("Both datasets must have the same length.")
        self._other = other   # protected attribute

    def other(self):
        """Return the second dataset."""
        return self._other

    def compute(self):
        """Calculate and return Pearson's correlation coefficient.

        Returns:
            float: A value from -1 to 1. ``1`` is a perfect positive
            relationship, ``-1`` a perfect negative one, and ``0`` means no
            linear relationship.

        Raises:
            ValueError: If either dataset is constant (or has a single
                value), because the correlation is undefined.
        """
        x = self._dataset.values()
        y = self._other.values()

        mean_x = sum(x) / len(x)
        mean_y = sum(y) / len(y)

        numerator = sum((a - mean_x) * (b - mean_y) for a, b in zip(x, y))
        denominator_x = sum((a - mean_x) ** 2 for a in x)
        denominator_y = sum((b - mean_y) ** 2 for b in y)

        if denominator_x == 0 or denominator_y == 0:
            raise ValueError("Correlation is undefined for constant data.")

        return numerator / math.sqrt(denominator_x * denominator_y)

        return numerator / denominator
