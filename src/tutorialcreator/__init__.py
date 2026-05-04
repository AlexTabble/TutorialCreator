import importlib
from typing import Tuple

from .data_validation import TutorialInterface
from .loader import Loader
from .tutorial import Tutorial #noqa
from .question import Question #noqa
from .tutorialconfig import TutorialConfig #noqa
from .utils import PKG_ROOT
from .logger import logger


def list_tutorials(module="STSM3714") -> Tuple[str]:
    module_root = PKG_ROOT / "tutorials" / module
    tutorials = [tut.name for tut in module_root.iterdir()]
    try:
        tutorials.remove("__init__.py")
        tutorials.remove("__pycache__")
    except Exception() as e:
        logger.error(f"No invalid tutorial paths to remove: {e}")
    return tuple(tutorials)


def select_tutorial(module="STSM3714", tutorial="tutorial_1"):
    path = ".tutorials." + module + "." + tutorial
    module = importlib.import_module(path, package="tutorialcreator")
    logger.info(f"Imported tutorial meta from {path}")
    return TutorialInterface(tutorial=module.tut, config=module.conf)


# def set_metadata(meta: TutorialInterface, **params) -> None:
#     meta.cfg.set_header(**metadata.model_dump())


def set_seed(meta: TutorialInterface, seed: int) -> None:
    meta.cfg.set_seed(seed=seed)
    Loader.set_seed(seed=seed)
    logger.info(f"Set config and Loader seed: {seed}")
