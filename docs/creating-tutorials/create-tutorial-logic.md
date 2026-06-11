# Tutorial Program File

Create a tutorial file named:
```text
src/tutorialcreator/tutorials/MODULE_NAME/tutorial_*.py
```

Use relative imports from the core of the package to include:

```python
from tutorialcreator.core.seed import SeedContext
from pathlib import Path

from ....core import Tutorial, Loader
from ....config import TutorialConfig
from ....utils import PROJECT_ROOT, cfg_paths
```

The `SeedContext` is a dataclass used to generate a deterministic seed for each
`Loader` class.

### Object naming conventions

```python

SOME_CFG_PATH = PROJECT_ROOT / cfg_paths["Module"]['tutorial']

cfg = TutorialConfig(
    config_path=SOME_CFG_PATH,
    header_template_path="tut_header.tex", # Choose any header
)

tut = Tutorial(
    name="tutorial_*",
    id = 'T*',
    output_dir=Path("generated_tutorials") / "MODULE_NAME" / "tutorial_*",
)
```

Note that the `TutorialConfig` and `Tutorial` objects **HAVE TO BE NAMED** `cfg`
and `tut`. This convention makes `importlib` recognise any tutorial regardless
of module and tutorial number. It is also used in the GUI to access the selected
tutorial and config.

### Creating Loaders

As mentioned, each question must have a `Loader` object which defines the question's
logic.

```python
class SomeLoader(Loader):

    def compute(self):

        rng = self._make_rng(SeedContext(cfg.get_seed(),tut.tid,'Q1'))

        some_val = rng.integers(low=1,high=20,size=1)

        return {
            'param_name' : some_val
        }
```

The compute method is necessary and enforced via abstraction. It returns the 
parameter dictionary where the **keys are the template parameter names** and 
values are the injected parameters.

### Adding Question to Tutorial

There are two ways to add questions:
- Add a list of questions together
- Add a question individually

#### Adding multiple questions

```python
questions = [
    (
        "Q1",
        TUT_ROOT / "q1.md",
        TUT_ROOT / "q1_memo.md",
        Q1Loader,
    ),
    (
        "Q2",
        TUT_ROOT / "q2.md",
        TUT_ROOT / "q2_memo.md",
        Q2Loader,
    ),
    (
        "Q3",
        TUT_ROOT / "q3.md",
        TUT_ROOT / "q3_memo.md",
        Q3Loader,
    ),
]


tut.add_questions(questions)
```

The order of tuple items is:

1. Question ID
2. template question path
3. template memo path
4. Lazy Loader 

#### Adding a single question

```python
q = Question(
        id='Qid',
        question_template_path='path',
        memo_template_path='path',
        loader=QLoader
        )

tut.add_question(q)
```

