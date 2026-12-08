"""BaseStat module: the abstract parent of every statistic."""

from abc import ABC, abstractmethod

from .dataset import Dataset


class BaseStat(ABC):
    """Abstract parent class for all statistics.

    Every child class must override :meth:`compute`, so all statistics are
    used the same way: ``Stat(dataset).compute()`` (**inheritance**,
    **polymorphism** and **abstraction**). A ``BaseStat`` cannot be created
    directly.

    Args:
        dataset (Dataset): The dataset to analyse.

    Raises:
        TypeError: If ``dataset`` is not a :class:`Dataset`.
    """

    def __init__(self, dataset):
        """Store the dataset after checking its type."""
        if not isinstance(dataset, Dataset):
            raise TypeError("dataset must be a Dataset instance.")
        self._dataset = dataset   # protected attribute

    def dataset(self):
        """Return the dataset this statistic works on."""
        return self._dataset

    def name(self):
        """Return the name of the statistic (its class name, e.g. 'Mean')."""
        return self.__class__.__name__

    @abstractmethod
    def compute(self):
        """Calculate and return the statistic.

        Every child class **must override** this method.
        """

    # ---------------------- Dunder methods ----------------------
    def __repr__(self):
        """Return a readable string, e.g. ``Mean(Dataset(Grades, [10, 20]))``."""
        return f"{self.name()}({self._dataset})"

    def __lt__(self, other):
        """Compare two statistics by their computed results.

        Example:
            >>> from statease import Mean
            >>> Mean(Dataset([1, 2])) < Mean(Dataset([10, 20]))
            True
        """
        if not isinstance(other, BaseStat):
            return NotImplemented
        return self.compute() < other.compute()
