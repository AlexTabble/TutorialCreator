from abc import ABC, abstractmethod
from typing import Dict

import numpy as np
import logging
from .seed import SeedContext

logger = logging.getLogger(__name__)


class Loader(ABC):
    """
    Abstract Class which stores a given Question's data parameters to be injected
    into templates. 

    Provides seed determinism by isolating the seed generator to the child class
    """

    def _make_rng(self, ctx : SeedContext) -> np.random.Generator:
        """
        Generates a deterministic seed object using a SeedContext dataclass and
        hashing the information to return an integer
        """
        rng = np.random.default_rng(ctx.derive())
        return rng

    @abstractmethod
    def compute(self) -> Dict[str,str|int]:
        """
        Abstract method that is required in child classes of Loader.
        """
        pass

