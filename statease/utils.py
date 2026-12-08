"""Helper functions shared across the statease package."""

import math


def is_number(value):
    """Check whether a value is a real, finite number.

    Booleans are rejected on purpose, even though ``True`` and ``False`` are
    technically integers in Python.

    Args:
        value: Any object.

    Returns:
        bool: True if ``value`` is an ``int`` or ``float`` (not a bool).

    Example:
        >>> is_number(3), is_number(2.5), is_number("3"), is_number(True)
        (True, True, False, False)
    """
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def validate_numbers(values):
    """Check that ``values`` is a non-empty collection of finite numbers.

    Args:
        values: An iterable of numbers.

    Returns:
        list: A new list with the same numbers.

    Raises:
        TypeError: If ``values`` is not iterable, or any item is not a number.
        ValueError: If there are no values, or any value is NaN or infinite.

    Example:
        >>> validate_numbers((1, 2.5, 3))
        [1, 2.5, 3]
    """
    try:
        cleaned = list(values)
    except TypeError:
        raise TypeError("values must be an iterable of numbers.") from None
    for value in cleaned:
        if not is_number(value):
            raise TypeError(f"Values must be numbers, got {value!r}.")
        if not math.isfinite(value):
            raise ValueError(f"Values must be finite, got {value!r}.")
    if not cleaned:
        raise ValueError("Dataset cannot be empty.")
    return cleaned


def format_result(result, decimals=4):
    """Round a float for display; return anything else unchanged.

    Args:
        result: A statistic result (float, int, list, ...).
        decimals (int): Number of decimal places for floats. Defaults to 4.

    Returns:
        The rounded float, or the original ``result`` if it is not a float.

    Example:
        >>> format_result(3.14159265, 2)
        3.14
        >>> format_result([1, 2])
        [1, 2]
    """
    if isinstance(result, float):
        return round(result, decimals)
    return result


def to_dataset(values, name="Dataset"):
    """Build a :class:`~statease.dataset.Dataset` from any iterable of numbers.

    A convenience shortcut: ``to_dataset(range(3))`` instead of
    ``Dataset(list(range(3)))``.

    Args:
        values: An iterable of numbers.
        name (str): A label for the dataset. Defaults to ``"Dataset"``.

    Returns:
        Dataset: The new dataset.

    Raises:
        TypeError: If any value is not a number.
        ValueError: If there are no values.

    Example:
        >>> to_dataset(range(3), name="r").values()
        [0, 1, 2]
    """
    from .dataset import Dataset  # imported here to avoid a circular import
    return Dataset(list(values), name=name)
