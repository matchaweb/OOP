
from .base_stat import BaseStat
from .variance import Variance


class StdDev(BaseStat):
    """Calculates the standard deviation of a dataset."""

    def compute(self):
        """Calculate standard deviation using the dataset variance."""
        variance = Variance(self._dataset)
        return variance.compute() ** 0.5
