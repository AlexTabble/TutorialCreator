from abc import ABC, abstractmethod

import numpy as np

from .logger import logger


class Loader(ABC):

    _seed = None
    _rng = np.random.default_rng(42)
    logger.debug("Default base seed is 42")

    @abstractmethod
    def compute(self, params: dict) -> dict:
        pass

    @classmethod
    def set_seed(cls, seed) -> None:
        logger.debug(f"Setting base seed to {seed}")
        cls._rng = np.random.default_rng(seed)
        cls._seed = seed
