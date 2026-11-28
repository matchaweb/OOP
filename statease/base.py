
class StatisticsCalculator:
    """Base class for statistical calculations."""

    def __init__(self, dataset):
        """Initialize the calculator with a dataset."""
        self.dataset = dataset

    def calculate(self):
        """Perform a statistical calculation."""
        raise NotImplementedError(
            "Subclasses must implement calculate()."
        )
