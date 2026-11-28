from .base_stat import BaseStat

class Mean(BaseStat):
    """Calculates the average of a dataset."""

    def compute(self):
        values = self._dataset.values()

        if len(values) == 0:
            return 0

        return sum(values) / len(values)