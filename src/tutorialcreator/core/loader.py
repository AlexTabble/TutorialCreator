from abc import ABC, abstractmethod
from typing import Dict

import numpy as np
import logging
from .seed import SeedContext

logger = logging.getLogger(__name__)


class Loader(ABC):

    def _make_rng(self, ctx : SeedContext) -> np.random.Generator:
        rng = np.random.default_rng(ctx.derive())
        return rng

    @abstractmethod
    def compute(self) -> Dict[str,str|int]:
        pass

