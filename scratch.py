import tutorialcreator as tc
from tutorialcreator import OutputFormat


module = tc.select_tutorial(subject='STSM3714',tutorial_id='Tutorial_1')

registry = tc._load_registry()

module.tut

tc.build_tutorial(module.tut,module.conf,OutputFormat.HTML)
