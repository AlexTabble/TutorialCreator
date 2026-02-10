import numpy as np

from tutorialcreator import select_tutorial
from tutorialcreator.loader import Loader


meta = select_tutorial(module="STSM3714", tutorial="tutorial_1")
Loader.set_seed(1)

meta.tut.preview()
