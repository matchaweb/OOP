"""Median module: the middle value."""

from .base_stat import BaseStat


class Median(BaseStat):
    """Calculates the middle value of a dataset.

    Example:
        >>> from statease import Dataset
        >>> Median(Dataset([3, 1, 2])).compute()
        2
        >>> Median(Dataset([4, 1, 3, 2])).compute()
        2.5
    """

    def compute(self):
        """Calculate and return the median of the dataset.

        With an even number of values, the two middle values are averaged.
        The original dataset is not changed.

        Returns:
            int or float: The median.
        """
        values = sorted(self._dataset.values())
        n = len(values)
        middle = n // 2

        if n % 2 == 1:
            return values[middle]

        return (values[middle - 1] + values[middle]) / 2
