
from .base_stat import BaseStat


class Median(BaseStat):
    """Calculates the middle value of a dataset."""

    def compute(self):
        """Calculate and return the median of the dataset."""
        values = sorted(self._dataset.values())

        if len(values) == 0:
            return 0

        n = len(values)
        middle = n // 2

        if n % 2 == 1:
            return values[middle]

        return (values[middle - 1] + values[middle]) / 2
