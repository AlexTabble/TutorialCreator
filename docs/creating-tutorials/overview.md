# Overview

There are multiple steps to create a tutorial. The easiest it to first add the 
constants for the given tutorial:

-  Create `yaml` config under `configs/MODULE_NAME/`
-  Add path to `cfg_paths` variable under `utils.py`
-  Create question and memo directories under `templates/`
-  Create question and memo templates
-  Create subdirectory under module name in `src/tutorialcreator/tutorials/MODULE_NAME`
-  Register the module in `tutorials/registry.yaml`
-  Program the tutorial

