"""StdDev module: the square root of the variance."""

import math

from .base_stat import BaseStat
from .variance import Variance


class StdDev(BaseStat):
    """Calculates the standard deviation of a dataset.

    This class uses **composition**: it contains a :class:`Variance` object
    and takes the square root of its result.

    Args:
        dataset (Dataset): The dataset to analyse.
        sample (bool): If True, use the sample formula (n - 1). Defaults to
            False (population).

    Example:
        >>> from statease import Dataset
        >>> round(StdDev(Dataset([10, 20, 30, 40, 50])).compute(), 4)
        14.1421
    """

    def __init__(self, dataset, sample=False):
        """Create the StdDev and the Variance it relies on."""
        super().__init__(dataset)
        self._variance = Variance(dataset, sample=sample)

    def is_sample(self):
        """Return True if the sample formula (n - 1) is used."""
        return self._variance.is_sample()

    def compute(self):
        """Calculate standard deviation using the dataset variance.

        Returns:
            float: The square root of the variance.

        Raises:
            ValueError: If ``sample`` is True and there are fewer than
                2 values.
        """
        return math.sqrt(self._variance.compute())
