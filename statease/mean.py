"""Mean module: the arithmetic average."""

from .base_stat import BaseStat


class Mean(BaseStat):
    """Calculates the average of a dataset.

    Example:
        >>> from statease import Dataset
        >>> Mean(Dataset([10, 20, 30, 40, 50])).compute()
        30.0
    """

    def compute(self):
        """Return the sum of the values divided by how many there are.

        Returns:
            float: The mean.
        """
        values = self._dataset.values()
        return sum(values) / len(values)
