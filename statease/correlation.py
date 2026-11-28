
from .base_stat import BaseStat


class Correlation(BaseStat):
    """Calculates the correlation between two datasets."""

    def __init__(self, dataset, other):
        """Initialize correlation with two datasets."""
        super().__init__(dataset)
        self._other = other

    def compute(self):
        """Calculate and return Pearson's correlation coefficient."""
        x = self._dataset.values()
        y = self._other.values()

        if len(x) != len(y) or len(x) < 2:
            return 0

        mean_x = sum(x) / len(x)
        mean_y = sum(y) / len(y)

        numerator = sum(
            (x[i] - mean_x) * (y[i] - mean_y)
            for i in range(len(x))
        )

        denominator_x = sum((value - mean_x) ** 2 for value in x)
        denominator_y = sum((value - mean_y) ** 2 for value in y)

        denominator = (denominator_x * denominator_y) ** 0.5

        if denominator == 0:
            return 0

        return numerator / denominator
