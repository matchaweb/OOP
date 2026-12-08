"""Runs the ``>>>`` examples written inside the docstrings.

This proves the examples shown in the documentation are correct.
"""

import doctest
import importlib

MODULE_NAMES = [
    "statease", "statease.base_stat", "statease.correlation",
    "statease.dataset", "statease.mean", "statease.median", "statease.mode",
    "statease.std_dev", "statease.summary", "statease.utils",
    "statease.variance",
]


def load_tests(loader, tests, ignore):
    """Add every module's docstring examples to the test run."""
    for name in MODULE_NAMES:
        tests.addTests(doctest.DocTestSuite(importlib.import_module(name)))
    return tests
