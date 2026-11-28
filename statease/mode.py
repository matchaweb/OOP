
from .base_stat import BaseStat


class Mode(BaseStat):
    """Calculates the most frequent value in a dataset."""

    def compute(self):
        """Calculate and return the mode or modes of the dataset."""
        values = self._dataset.values()

        if len(values) == 0:
            return None

        frequency = {}

        for value in values:
            frequency[value] = frequency.get(value, 0) + 1

        highest = max(frequency.values())

        return [value for value, count in frequency.items() if count == highest]
