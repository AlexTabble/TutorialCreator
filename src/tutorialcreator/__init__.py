import importlib
import os
from pathlib import Path

from .loader import Loader
from .question import Question
from .tutorial import Tutorial
from .tutorialconfig import TutorialConfig
from .utils import load_params, PKG_ROOT, PROJECT_ROOT 
from .data_validation import TutorialInterface, MetadataConfig

from typing import Tuple

def list_tutorials(module="STSM3714") -> Tuple[str]:
    module_root = PKG_ROOT / 'tutorials' /module
    tutorials = [tut.name for tut in module_root.iterdir()]
    try:
        tutorials.remove('__init__.py')
        tutorials.remove('__pycache__')
    except: 
        print('No invalid tutorial paths to remove')
        
    finally:
        return tuple(tutorials)



def select_tutorial(module="STSM3714", tutorial="tutorial_1"):
    path = ".tutorials." + module + "." + tutorial
    module = importlib.import_module(path,package='tutorialcreator')
    return TutorialInterface(tutorial=module.tut, config=module.conf)


def set_metadata(meta : TutorialInterface,**params) -> None:
    metadata = MetadataConfig(**params)

    meta.cfg.set_header(**metadata.model_dump())

def set_seed(meta : TutorialInterface, seed : int) -> None:
    meta.cfg.set_seed(seed=seed)

