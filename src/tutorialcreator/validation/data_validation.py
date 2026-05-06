from ..core.tutorial import Tutorial
from ..tutorialconfig import TutorialConfig

class ITutorialCfg:

    def __init__(self, tut : Tutorial, cfg : TutorialConfig):
        self.tut = tut
        self.cfg = cfg
