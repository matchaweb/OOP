# StatEase

**StatEase** is a small, beginner-friendly **object-oriented statistics
library** for Python. Load numbers into a `Dataset` and compute common
statistics with clean, consistent classes. Everything is calculated from
scratch with plain Python, so it has **no dependencies**.

It was built by Group 1 (BSDS-2A) as the final project for the Object-Oriented
Programming course.

## Features

- **Mean, Median, Mode**: measures of central tendency
- **Variance and Standard Deviation**: population or sample versions
- **Correlation**: Pearson's r between two datasets
- **Summary**: runs several statistics on a dataset and prints a report
- **Input checking**: invalid data (text, empty data, NaN) raises clear errors

## Installation

```bash
pip install statease-2a
```

> The package is published as `statease-2a` on PyPI, but you import it as
> `statease`.

## Usage

```python
from statease import Dataset, Mean, Median, Mode, Summary

grades = Dataset([10, 20, 20, 30, 40, 50], "Grades")

print(Mean(grades).compute())     # 28.333333333333332
print(Median(grades).compute())   # 25.0
print(Mode(grades).compute())     # [20]

print(Summary(grades))
```

Output:

```
Summary of 'Grades' (6 values)
  Mean        : 28.3333
  Median      : 25.0
  Mode        : [20]
  Variance    : 180.5556
  StdDev      : 13.4371
```

Correlation between two datasets, and the sample formulas:

```python
from statease import Correlation, StdDev

hours = Dataset([1, 2, 3, 4, 5], "Study Hours")
scores = Dataset([60, 70, 80, 90, 100], "Scores")

print(Correlation(hours, scores).compute())      # 1.0
print(StdDev(scores, sample=True).compute())     # 15.811388300841896
```

Bad data is rejected with a clear error:

```python
Dataset([1, "two", 3])   # TypeError: Values must be numbers, got 'two'.
Dataset([])              # ValueError: Dataset cannot be empty.
```

See [`demo.ipynb`](demo.ipynb) for a full walkthrough.

## OOP Design

| OOP concept | Where it is used |
|---|---|
| **Encapsulation** | `Dataset` keeps its values and name private (`__values`, `__name`), exposes them through accessor methods, and validates all input |
| **Inheritance** | `Mean`, `Median`, `Mode`, `Variance`, `StdDev`, and `Correlation` all extend `BaseStat` |
| **Polymorphism** | every statistic overrides `compute()`; `Summary.run()` calls it on all of them the same way |
| **Abstraction** | `BaseStat` is an abstract base class |
| **Composition** | `Summary` contains a `Dataset` and a list of statistics; `StdDev` contains a `Variance` |
| **Dunder methods** | `__len__`, `__repr__`, `__eq__`, `__iter__`, `__getitem__` (Dataset), `__repr__`, `__lt__` (BaseStat), `__len__`, `__repr__`, `__str__` (Summary) |

The full class diagram is in [`docs/UML.md`](docs/UML.md).

## Project Structure

```
OOP/
├── statease/
│   ├── __init__.py       # version and public exports
│   ├── dataset.py        # Dataset
│   ├── base_stat.py      # BaseStat (abstract parent)
│   ├── mean.py           # Mean
│   ├── median.py         # Median
│   ├── mode.py           # Mode
│   ├── variance.py       # Variance
│   ├── std_dev.py        # StdDev
│   ├── correlation.py    # Correlation
│   ├── summary.py        # Summary
│   └── utils.py          # helper functions
├── tests/                # unit tests
├── docs/UML.md           # class diagram
├── demo.ipynb
├── README.md
├── setup.py
├── LICENSE
└── requirements.txt
```

## Running the Tests

From the project folder:

```bash
python -m unittest discover -s tests -t . -v
```

## Version

Current version: **0.1.0**

## Contributors

Group 1, BSDS-2A. Instructor: Jhun Brian Andam.

| Name | Role |
|---|---|
| Badilla | *(role)* |
| Cala-or | *(role)* |
| Ganzon | *(role)* |
| Oclarit | *(role)* |
| Tapia | *(role)* |

## License

Released under the [MIT License](LICENSE).
