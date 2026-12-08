"""statease: a small object-oriented statistics library.

statease provides a :class:`Dataset` container and a family of statistic
classes (:class:`Mean`, :class:`Median`, :class:`Mode`, :class:`Variance`,
:class:`StdDev`, :class:`Correlation`) that all follow the same pattern::

    Stat(dataset).compute()

A :class:`Summary` can run many statistics on one dataset at once.

Example:
    >>> from statease import Dataset, Mean
    >>> Mean(Dataset([1, 2, 3])).compute()
    2.0
"""

from .dataset import Dataset
from .base_stat import BaseStat
from .mean import Mean
from .median import Median
from .mode import Mode
from .variance import Variance
from .std_dev import StdDev
from .correlation import Correlation
from .summary import Summary

__version__ = "0.1.0"
__all__ = ["Dataset", "BaseStat", "Mean", "Median", "Mode",
           "Variance", "StdDev", "Correlation", "Summary"]
