"""Dataset module: a validated container for numeric data."""

from .utils import validate_numbers


class Dataset:
    """Stores numerical data for statistical calculations.

    The numbers and the name are kept in private attributes and can only be
    read through accessor methods, so they cannot be changed by accident
    (**encapsulation**). Every value is validated when it enters the dataset.

    Args:
        values: An iterable of numbers (``int`` or ``float``). Must not be
            empty.
        name (str): A label for the dataset. Defaults to ``"Dataset"``.

    Raises:
        TypeError: If any value is not a number.
        ValueError: If there are no values, a value is NaN/infinite, or the
            name is blank.

    Example:
        >>> data = Dataset([85, 90, 78], name="Scores")
        >>> data
        Dataset(Scores, [85, 90, 78])
        >>> len(data)
        3
    """

    def __init__(self, values, name="Dataset"):
        """Create a validated Dataset (see the class docstring)."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string.")
        self.__values = validate_numbers(values)
        self.__name = name.strip()

    def values(self):
        """Return a **copy** of the dataset values.

        A copy is returned so outside code cannot change the original data.

        Returns:
            list: The stored numbers.

        Example:
            >>> data = Dataset([1, 2, 3])
            >>> data.values().append(99)   # changes only the copy
            >>> data.values()
            [1, 2, 3]
        """
        return self.__values.copy()

    def name(self):
        """Return the dataset name.

        Returns:
            str: The label of the dataset.
        """
        return self.__name

    def add(self, value):
        """Add one validated number to the dataset.

        Args:
            value: The number to add.

        Raises:
            TypeError: If ``value`` is not a number.
            ValueError: If ``value`` is NaN or infinite.

        Example:
            >>> data = Dataset([1, 2])
            >>> data.add(3)
            >>> data.values()
            [1, 2, 3]
        """
        self.__values.extend(validate_numbers([value]))

    # ---------------------- Dunder methods ----------------------
    def __len__(self):
        """Return the number of values (so ``len(dataset)`` works)."""
        return len(self.__values)

    def __repr__(self):
        """Return a readable dataset representation."""
        return f"Dataset({self.__name}, {self.__values})"

    def __eq__(self, other):
        """Two datasets are equal when their values are equal.

        The names are ignored. Comparing with a non-Dataset returns
        ``NotImplemented`` so Python can handle it.

        Example:
            >>> Dataset([1, 2], "a") == Dataset([1, 2], "b")
            True
        """
        if not isinstance(other, Dataset):
            return NotImplemented
        return self.__values == other.__values

    def __iter__(self):
        """Let you loop over the dataset: ``for x in dataset``."""
        return iter(self.__values)

    def __getitem__(self, index):
        """Let you index the dataset: ``dataset[0]``."""
        return self.__values[index]
