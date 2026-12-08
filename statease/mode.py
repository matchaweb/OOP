"""Mode module: the most frequent value(s)."""

from .base_stat import BaseStat


class Mode(BaseStat):
    """Calculates the most frequent value in a dataset.

    Example:
        >>> from statease import Dataset
        >>> Mode(Dataset([1, 2, 2, 3])).compute()
        [2]
        >>> Mode(Dataset([1, 1, 2, 2, 3])).compute()
        [1, 2]
    """

    def compute(self):
        """Calculate and return the mode or modes of the dataset.

        A list is returned because a dataset can have more than one mode.
        If every value appears once, all of them are returned.

        Returns:
            list: The most frequent value(s), in ascending order.
        """
        frequency = {}

        for value in self._dataset.values():
            frequency[value] = frequency.get(value, 0) + 1

        highest = max(frequency.values())

        return sorted(v for v, count in frequency.items() if count == highest)
