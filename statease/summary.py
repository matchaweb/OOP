
from .mean import Mean
from .median import Median
from .mode import Mode
from .variance import Variance
from .std_dev import StdDev


class Summary:
    """Provides a summary of statistical calculations."""

    def __init__(self, dataset):
        """Initialize the summary with a dataset and its calculators."""
        self._dataset = dataset
        self._stats = [
            Mean(dataset),
            Median(dataset),
            Mode(dataset),
            Variance(dataset),
            StdDev(dataset)
        ]

    def run(self):
        """Run all statistical calculations and return their results."""
        results = {}

        for stat in self._stats:
            results[stat.__class__.__name__] = stat.compute()

        return results
