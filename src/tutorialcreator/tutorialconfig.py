from pathlib import Path

import yaml

from .logger import logger


class TutorialConfig:

    def __init__(self, config_path: str | Path, header_template_path: str):

        self.path: str | Path = config_path
        self.__conf: dict = self.__load()
        self.header_template = header_template_path
        logger.info(f"Created config object")

    def __load(self) -> dict:
        with open(self.path, "r") as fp:
            return yaml.safe_load(fp)

    def get_question_params(self, id: str) -> dict:
        params = self.__conf["questions"].get(id)["params"]
        if params is None:
            return {"default": 0}
        return params

    def get_tutorial_yaml(self) -> dict:
        return self.__conf["tutorial"]["yaml"]

    def get_tutorial_metadata(self) -> dict:
        return self.__conf["tutorial"]["metadata"]

    def get_tutorial_header(self) -> dict:
        return self.__conf["tutorial"]["header"]

    def get_config(self) -> dict:
        return self.__conf

    def set_seed(self, seed=42) -> None:
        metadata = self.__conf["tutorial"]["metadata"]
        old = metadata["seed"]
        metadata["seed"] = seed
        logger.debug(f"Updated seed from {old} to {seed}")

    def set_header(self, **kwargs) -> None:
        for key, value in kwargs.items():
            if self.__conf["tutorial"]["header"].get(key) is None:
                continue
            logger.debug(
                f"Updated {key}:{self.__conf['tutorial']['header'][key]} to {value}"
            )
            self.__conf["tutorial"]["header"][key] = value
