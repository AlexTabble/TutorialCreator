from .logger import logger
import importlib
import yaml
from pathlib import Path
from .utils import PKG_ROOT
from .core import Tutorial
from .config import TutorialConfig
from .renderer import OutputFormat, TemplateInjector, QuartoRenderer

import importlib
import logging
from pathlib import Path
from types import ModuleType

import yaml

logger = logging.getLogger(__name__)

def _load_registry() -> dict:
    path = PKG_ROOT /'tutorials'/'registry.yaml'
    with path.open(encoding="utf-8") as f:
        raw = yaml.safe_load(f)
    return raw


def select_tutorial(subject: str, tutorial_id: str) -> ModuleType:
    registry = _load_registry()

    if subject not in registry:
        available = ", ".join(registry.keys())
        raise KeyError(
            f"Subject '{subject}' not found in registry. "
            f"Available subjects: {available}"
        )

    subject_tutorials = registry[subject]

    # Find the matching entry in the list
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
        tutorial_id, subject, module_path,
    )

    try:
        module = importlib.import_module(module_path)
    except ImportError as exc:
        raise ImportError(
            f"Failed to import module '{module_path}' "
            f"for tutorial '{tutorial_id}': {exc}"
        ) from exc

    logger.info("Selected '%s' under subject '%s'.", tutorial_id, subject)

    return module

def list_tutorials(module='STSM3714') -> list[str]:
    registry = _load_registry()

    return [item['id'] for item in registry[module]]

def build_tutorial(tutorial : Tutorial, cfg : TutorialConfig, fmt : OutputFormat) -> None:
    injector = TemplateInjector(tutorial,cfg)

    injector.inject_header()
    injector.inject()

    QuartoRenderer().render(tutorial,fmt)
