from abc import ABC, abstractmethod
from .dataset import Dataset


class BaseStat(ABC):

    def __init__(self, dataset):
        self._dataset = dataset

    @abstractmethod
    def compute(self):
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}({self._dataset})"

    def __lt__(self, other):
        return self.compute() < other.compute()