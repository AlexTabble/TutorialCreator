# Installation

If you have [git](https://git-scm.com/) installed, run:
```bash
git clone git@github.com:AlexTabble/TutorialCreator.git
```

This will install the project on your system's '$HOME' directory. Otherwise, you
can manually download the project as a `.zip` folder and extract.

## Installing External Dependencies

1. **Pandoc**
Install Pandoc [here](https://pandoc.org/installing.html)

1. **Quarto**
Install Quarto [here](https://quarto.org/docs/download/index.html).

### What these dependencies are used for

`Pandoc` is a universal document converter which is the easiest method to turn
`.md` and `.qmd` files into multiple output formats. `Pandoc` is used internally
by `Quarto` which is the main renderer software used. 

`Quarto` by its nature is used for scientific computing and is written in its 
own markdown flavour but it provides opportunities to extend the functionality of
the software, like including code-rended graphs if desired.


## Creating the Virtual Environment

The software is executed as an *editable installable* from within a virtual environment
with all python packages used with it. 

From within the project directory `tutorialcreator`, run:

```bash
python -m venv .venv

.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -e .
```

First, it creates a python virtual environment called `.venv`. Then installs all
packages in the `requirements.txt` file to that virtual environment.

The last line creates the editable install of the `src/tutorialcreator` source code
such that it behaves like a package from within the virtual environment.

This allows statements like:

```python
import tutorialcreator as tc
```

which are within the root level of the project.


