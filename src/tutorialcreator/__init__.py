import importlib
import webbrowser
from pathlib import Path

import yaml

from .config import TutorialConfig
from .core import Tutorial
from .logger import logger
from .renderer import OutputFormat, QuartoRenderer, TemplateInjector
from .utils import PKG_ROOT

logger.debug("Imported TutorialCreator Package")

__version__ = "1.0"


def _load_registry() -> dict:
    path = PKG_ROOT / "tutorials" / "registry.yaml"
    with path.open(encoding="utf-8") as f:
        raw = yaml.safe_load(f)
    return raw


def select_tutorial(subject: str, tutorial_id: str) -> tuple[Tutorial, TutorialConfig]:
    """
    Select a Tutorial and its Configuration object 

    args:
        subject: Module code identifier
        tutorial_id: Typically the tutorial name as identifier
    """
    registry = _load_registry()

    if subject not in registry:
        available = ", ".join(registry.keys())
        raise KeyError(
            f"Subject '{subject}' not found in registry. "
            f"Available subjects: {available}"
        )

    subject_tutorials = registry[subject]

    entry = next(
        (t for t in subject_tutorials if t["id"] == tutorial_id),
        None,
    )

    if entry is None:
        available = ", ".join(t["id"] for t in subject_tutorials)
        raise KeyError(
            f"Tutorial '{tutorial_id}' not found under subject '{subject}'. "
            f"Available tutorials: {available}"
        )

    module_path = entry["module"]

    logger.debug(
        "Importing '%s' from subject '%s' at '%s'.",
        tutorial_id,
        subject,
        module_path,
    )

    try:
        module = importlib.import_module(module_path)
    except ImportError as exc:
        raise ImportError(
            f"Failed to import module '{module_path}' "
            f"for tutorial '{tutorial_id}': {exc}"
        ) from exc

    logger.info("Selected '%s' under subject '%s'.", tutorial_id, subject)

    return (module.tut, module.cfg)


def list_tutorials(module="STSM3714") -> list[str]:
    """
    Return all tutorial_id identifiers for a given module id

    args:
        module: Module Code identifier

    returns:
        list of tutorial ids associated with Module Code
    """
    registry = _load_registry()

    return [item["id"] for item in registry[module]]


def open_in_browser(output_dir: Path, tutorial_name: str) -> None:
    """
    Opens the HTML tutorial and memo in the default browser set in PATH

    args:
        output_dir: output path (typically generated tutorials)
        tutorial_name: filepath name of the HTML files at the output directory

    returns:
        None
    """
    tut_path = output_dir / f"{tutorial_name}.html"
    memo_path = output_dir / f"{tutorial_name}_memo.html"

    if not tut_path.exists():
        raise FileNotFoundError(
            f"No rendered HTML found at '{tut_path}'. "
            "Run the render step before previewing."
        )
    if not memo_path.exists():
        raise FileNotFoundError(
            f"No rendered HTML found at '{memo_path}'. "
            "Run the render step before previewing."
        )

    webbrowser.open(tut_path.absolute().as_uri())
    webbrowser.open(memo_path.absolute().as_uri())


def build(tutorial: Tutorial, cfg: TutorialConfig, fmt: OutputFormat) -> None:
    """
    Orchestrate the build process of a selected tutorial with a given config and
    output format.

    1. Injects templates for all question and answers filled with randomised values
    2. Renders .qmd files to specified output format
    3. Opens file in browser if the output format is HTML

    args:
        tutorial: Tutorial object
        cfg: TutorialConfig object
        fmt: OutputFormat enum

    """
    injector = TemplateInjector(tutorial, cfg)

    injector.clear()

    injector.inject_header()
    injector.inject()

    QuartoRenderer().render(tutorial, fmt)

    if fmt == OutputFormat.HTML:
        logger.debug(f"Opening html files in browser preview for {tutorial.name}")
        open_in_browser(tutorial.output_dir, tutorial.name)
