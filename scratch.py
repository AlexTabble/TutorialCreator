import tutorialcreator as tc
from tutorialcreator import OutputFormat

tut,conf= tc.select_tutorial(subject='STSM3714',tutorial_id='Tutorial_9')

tc.build(tut,conf,OutputFormat.HTML)
