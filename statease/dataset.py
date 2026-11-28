
class Dataset:
    """Stores numerical data for statistical calculations."""

    def __init__(self, values, name="Dataset"):
        self.__values = list(values)
        self.__name = name

    def values(self):
        """Return a copy of the dataset values."""
        return self.__values.copy()

    def name(self):
        """Return the dataset name."""
        return self.__name

    def add(self, value):
        """Add a value to the dataset."""
        self.__values.append(value)

    def __len__(self):
        """Return the number of values."""
        return len(self.__values)

    def __repr__(self):
        """Return a readable dataset representation."""
        return f"Dataset({self.__name}, {self.__values})"

    def __eq__(self, other):
        """Compare two datasets."""
        if not isinstance(other, Dataset):
            return NotImplemented
        return self.__values == other.__values
