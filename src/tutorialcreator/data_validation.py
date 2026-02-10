from .tutorialconfig import TutorialConfig
from .tutorial import Tutorial
from pydantic import BaseModel
from datetime import date

class TutorialInterface:
    def __init__(self, tutorial : Tutorial, config : TutorialConfig):
        self.cfg : TutorialConfig = config
        self.tut : Tutorial = tutorial
