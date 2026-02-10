from abc import ABC, abstractmethod
import numpy as np


class Loader(ABC):

    _rng = np.random.default_rng(42)

    @abstractmethod
    def compute(self, params : dict) -> dict:
        pass


    @classmethod
    def set_seed(cls, seed) -> None:
        cls._rng = np.random.default_rng(seed)

