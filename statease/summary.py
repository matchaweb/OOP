"""Summary module: run many statistics on one dataset."""

from .base_stat import BaseStat
from .dataset import Dataset
from .mean import Mean
from .median import Median
from .mode import Mode
from .std_dev import StdDev
from .utils import format_result
from .variance import Variance


class Summary:
    """Provides a summary of statistical calculations.

    A new Summary starts with five default statistics (Mean, Median, Mode,
    Variance and StdDev). More can be added with :meth:`add_stat`.

    This class uses **composition**: it *contains* a :class:`Dataset` and a
    list of :class:`BaseStat` objects.

    Args:
        dataset (Dataset): The dataset to summarise.

    Raises:
        TypeError: If ``dataset`` is not a :class:`Dataset`.

    Example:
        >>> data = Dataset([1, 2, 3, 4], "Demo")
        >>> summary = Summary(data)
        >>> summary.run()["Mean"]
        2.5
        >>> summary
        Summary(dataset='Demo', stats=5)
    """

    def __init__(self, dataset):
        """Initialize the summary with a dataset and its calculators."""
        if not isinstance(dataset, Dataset):
            raise TypeError("dataset must be a Dataset instance.")
        self._dataset = dataset
        self._stats = [
            Mean(dataset),
            Median(dataset),
            Mode(dataset),
            Variance(dataset),
            StdDev(dataset),
        ]

    def dataset(self):
        """Return the dataset being summarised."""
        return self._dataset

    def stats(self):
        """Return a **copy** of the list of statistics in this summary."""
        return list(self._stats)

    def add_stat(self, stat):
        """Add another statistic (any :class:`BaseStat` child).

        Args:
            stat (BaseStat): The statistic to add.

        Raises:
            TypeError: If ``stat`` is not a :class:`BaseStat`.
            ValueError: If ``stat`` uses a different dataset, or a statistic
                of the same kind was already added.

        Example:
            >>> from statease import Correlation
            >>> data = Dataset([1, 2, 3], "D")
            >>> summary = Summary(data)
            >>> summary.add_stat(Correlation(data, Dataset([2, 4, 6])))
            >>> len(summary)
            6
        """
        if not isinstance(stat, BaseStat):
            raise TypeError("stat must be a BaseStat instance.")
        if stat.dataset() is not self._dataset:
            raise ValueError("stat must use the same dataset as the Summary.")
        if any(stat.name() == existing.name() for existing in self._stats):
            raise ValueError(f"{stat.name()} is already in the summary.")
        self._stats.append(stat)

    def run(self):
        """Run all statistical calculations and return their results.

        **Polymorphism:** ``compute()`` is called the same way on every
        statistic, and each class runs its own version.

        Returns:
            dict: ``{statistic name: result}`` in the order they were added.
        """
        results = {}

        for stat in self._stats:
            results[stat.name()] = stat.compute()

        return results

    # ---------------------- Dunder methods ----------------------
    def __len__(self):
        """Return how many statistics are in the summary."""
        return len(self._stats)

    def __repr__(self):
        """Return a short string, e.g. ``Summary(dataset='Grades', stats=5)``."""
        return f"Summary(dataset={self._dataset.name()!r}, stats={len(self)})"

    def __str__(self):
        """Return a printable report of all results."""
        lines = [f"Summary of '{self._dataset.name()}' "
                 f"({len(self._dataset)} values)"]
        for name, result in self.run().items():
            lines.append(f"  {name:<12}: {format_result(result)}")
        return "\n".join(lines)
