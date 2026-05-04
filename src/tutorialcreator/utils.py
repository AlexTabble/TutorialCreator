from pathlib import Path

import yaml


def load_params(path: str) -> dict:
    with open(path, "r") as fp:
        return yaml.safe_load(fp)


PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

PKG_ROOT = Path(__file__).resolve().parent

cfg_paths = {
    "STSM3714": {
        "tutorial 1": PROJECT_ROOT / "configs" / "STSM3714" / "tutorial1.yaml",
        "tutorial 2": PROJECT_ROOT / "configs" / "STSM3714" / "tutorial2.yaml",
        "tutorial 6": PROJECT_ROOT / "configs" / "STSM3714" / "tutorial6.yaml",
        "tutorial 7": PROJECT_ROOT / "configs" / "STSM3714" / "tutorial7.yaml",
        "tutorial 9": PROJECT_ROOT / "configs" / "STSM3714" / "tutorial9.yaml",
        "practice questions": PROJECT_ROOT
        / "configs"
        / "STSM3714"
        / "practice_questions.yaml",
    },
}
