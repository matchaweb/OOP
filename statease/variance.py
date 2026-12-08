"""Variance module: how spread out the data is."""

from .base_stat import BaseStat


class Variance(BaseStat):
    """Calculates the variance of a dataset.

    Args:
        dataset (Dataset): The dataset to analyse.
        sample (bool): If True, use the *sample* formula (divide by n - 1).
            If False (default), use the *population* formula (divide by n).

    Example:
        >>> from statease import Dataset
        >>> data = Dataset([10, 20, 30, 40, 50])
        >>> Variance(data).compute()
        200.0
        >>> Variance(data, sample=True).compute()
        250.0
    """

    def __init__(self, dataset, sample=False):
        """Store the dataset and the formula choice."""
        super().__init__(dataset)
        self._sample = bool(sample)

    def is_sample(self):
        """Return True if the sample formula (n - 1) is used."""
        return self._sample

    def compute(self):
        """Calculate and return the variance.

        Returns:
            float: The average squared distance from the mean.

        Raises:
            ValueError: If ``sample`` is True and there are fewer than
                2 values.
        """
        values = self._dataset.values()
        n = len(values)

        if self._sample and n < 2:
            raise ValueError("Sample variance needs at least 2 values.")

        mean = sum(values) / n
        squared_differences = [(value - mean) ** 2 for value in values]

        return sum(squared_differences) / (n - 1 if self._sample else n)
