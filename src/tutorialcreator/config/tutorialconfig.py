from pathlib import Path

import yaml
import logging

logger = logging.getLogger(__name__)


class TutorialConfig:
    def __init__(self, config_path: str | Path, header_template_path: str):

        self.path: str | Path = config_path
        self.__conf: dict = self.__load()
        self.header_template = header_template_path
        logger.info("Created config object")

    def __load(self) -> dict:
        with open(self.path, "r") as fp:
            return yaml.safe_load(fp)

    def get_header(self) -> dict | None:
        cfg = self.get_config()

        return cfg.get("header", None)

    def get_seed(self) -> int:

        cfg = self.get_config()

        return cfg.get("seed", 42)

    def get_config(self) -> dict:
        return self.__conf

    def set_seed(self, seed=42) -> None:

        old = self.get_seed()

        self.__conf["seed"] = seed

        logger.debug(f"Updated seed from {old} to {seed}")

    def set_header(self, **kwargs) -> None:
        for key, value in kwargs.items():
            if self.__conf["tutorial"]["header"].get(key) is None:
                continue
            logger.debug(
                f"Updated {key}:{self.__conf['tutorial']['header'][key]} to {value}"
            )
            self.__conf["tutorial"]["header"][key] = value
