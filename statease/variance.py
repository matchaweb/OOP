
from .base_stat import BaseStat


class Variance(BaseStat):
    """Calculates the variance of a dataset."""

    def compute(self):
        """Calculate and return the population variance."""
        values = self._dataset.values()

        if len(values) == 0:
            return 0

        mean = sum(values) / len(values)

        squared_differences = []

        for value in values:
            difference = value - mean
            squared_differences.append(difference ** 2)

        return sum(squared_differences) / len(values)
