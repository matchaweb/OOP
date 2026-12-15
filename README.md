StatEase

StatEase is a small Python library that takes the pain out of basic statistics. Our group (Group 1, BSDS-2A) built it as the final project for our Object-Oriented Programming course.
Using it is simple. First, put your numbers into a Dataset. Then hand that dataset to a class like Mean, Median, or StdDev and call .compute(). Every statistic works the same way, so once you've figured out one, the rest come easily.
We made it because calculating statistics by hand takes time and mistakes are easy to make, while big libraries can feel like too much when you're just starting out. StatEase keeps things light and clear, which makes it a good fit for students, new programmers, and anyone who wants straightforward statistics in Python.
We started by writing and testing the classes, then showed them off in a demo notebook. After that, we wrote the documentation and added the packaging files (setup.py, requirements.txt, and an MIT License).


What it can do

Mean, Median, and Mode: find the center of your data.
Variance and Standard Deviation: measure how spread out your data is, in both population and sample versions.
Correlation: calculate Pearson's r to see how two datasets relate.
Summary: run several statistics on one dataset and get a neat report. You can add extras like Correlation.
Input checking: text, empty datasets, and NaN values are caught right away with a clear error message.
Protected data: a Dataset keeps its values private, so they can't be changed by accident.
No dependencies: every calculation is plain Python.

Why use StatEase?

Easy to pick up: every statistic follows the same pattern, so learning one means you know them all.
Nothing extra to install: no additional packages needed.
Great for learning: every formula is written from scratch, so you can open the code and see exactly how each answer is calculated.
A solid OOP example: it puts our course's big ideas into practice (encapsulation, inheritance, polymorphism, abstraction, and composition), so it's both a handy statistics tool and a real example of how a Python library is built.

# StatEase: UML Class Diagram

GitHub draws this diagram automatically. You can also paste the code into
https://mermaid.live and export it as an image.

```mermaid
classDiagram
    class Dataset {
        -list __values
        -str __name
        +values() list
        +name() str
        +add(value)
        +__len__() int
        +__repr__() str
        +__eq__(other) bool
        +__iter__()
        +__getitem__(index)
    }

    class BaseStat {
        <<abstract>>
        #Dataset _dataset
        +dataset() Dataset
        +name() str
        +compute()*
        +__repr__() str
        +__lt__(other) bool
    }

    class Mean {
        +compute() float
    }
    class Median {
        +compute() float
    }
    class Mode {
        +compute() list
    }
    class Variance {
        -bool _sample
        +is_sample() bool
        +compute() float
    }
    class StdDev {
        -Variance _variance
        +is_sample() bool
        +compute() float
    }
    class Correlation {
        #Dataset _other
        +other() Dataset
        +compute() float
    }

    class Summary {
        -Dataset _dataset
        -list _stats
        +dataset() Dataset
        +stats() list
        +add_stat(stat)
        +run() dict
        +__len__() int
        +__repr__() str
        +__str__() str
    }

    BaseStat <|-- Mean
    BaseStat <|-- Median
    BaseStat <|-- Mode
    BaseStat <|-- Variance
    BaseStat <|-- StdDev
    BaseStat <|-- Correlation
    BaseStat --> Dataset : uses
    StdDev *-- Variance : contains
    Summary *-- Dataset : contains
    Summary o-- BaseStat : holds many
```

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

|     OOP concept     |                                                Where it is used                                                                    |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------|
|  **Encapsulation**  | `Dataset` keeps its values and name private (`__values`, `__name`), exposes them through accessor methods, and validates all input |
|  **Inheritance**    | `Mean`, `Median`, `Mode`, `Variance`, `StdDev`, and `Correlation` all extend `BaseStat`                                            |
|  **Polymorphism**   | every statistic overrides `compute()`; `Summary.run()` calls it on all of them the same way                                        |
|  **Abstraction**    | `BaseStat` is an abstract base class                                                                                               |
|  **Composition**    | `Summary` contains a `Dataset` and a list of statistics; `StdDev` contains a `Variance`                                            |
|  **Dunder methods** | `__len__`, `__repr__`, `__eq__`, `__iter__`, `__getitem__` (Dataset), `__repr__`, `__lt__` (BaseStat), `__len__`, `__repr__`, `__str__` (Summary)                                                                                                                                      |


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
├── tests/                # unit tests for each classes
│   ├── test_base_stat.py
│   ├── test_correlation.py
│   ├── test_dataset.py
│   ├── test_doctests.py
│   ├── test_mean.py
│   ├── test_median.py
│   ├── test_mode.py
│   ├── test_std_dev.py
│   ├── test_summary.py
│   ├── test_utils.py
│   └── test_variance.py
├── z -docs/                 # project documentation
│   ├── StatEase_Narrative_Report_Phase_1-2.pdf
│   ├── StatEase_Narrative_Report_Phase_3.pdf
│   ├── StatEase_Narrative_Report_Phase_4.pdf
│   └── StatEase_Narrative_Report_Phase_5.pdf
├── .gitignore
├── LICENSE
├── README.md
├── demo.ipynb
├── requirements.txt
└── setup.py
```

## Running the Tests

From the project folder:

```bash
python -m unittest discover -s tests -t . -v
```

## Contributors

Group 1, BSDS-2A. Instructor: Jhun Brian Andam.

|   Name  |  Role  |
|---------|--------|
| Cala-or | Leader |
| Badilla | Member |
| Ganzon  | Member |
| Oclarit | Member |
| Tapia   | Member |

## License

Released under the [MIT License](LICENSE).
