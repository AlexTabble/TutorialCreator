from pathlib import Path

import yaml
import logging

logger = logging.getLogger(__name__)


class TutorialConfig:
    """
    Configuration manager for tutorial execution settings.

    This class loads configuration from a YAML file, provides access
    to configuration values such as headers and seed values, and allows
    runtime updates to selected configuration fields.

    Attributes:
        path (str | Path): Path to the configuration file.
        __conf (dict): Internal dictionary storing loaded configuration.
        header_template (Path): Path to the header template file.
    """

    def __init__(self, config_path: str | Path, header_template_path: Path):
        """
        Initialize the TutorialConfig object and load configuration.

        Args:
            config_path (str | Path): Path to the YAML configuration file.
            header_template_path (Path): Path to the header template file.
        """
        self.path: str | Path = config_path
        self.__conf: dict = self.__load()
        self.header_template = header_template_path
        logger.info("Created config object")

    def __load(self) -> dict:
        """
        Load configuration from the YAML file.

        Returns:
            dict: Parsed configuration dictionary.

        Raises:
            FileNotFoundError: If the configuration file does not exist.
            yaml.YAMLError: If the YAML file is invalid.
        """
        with open(self.path, "r") as fp:
            return yaml.safe_load(fp)

    def get_header(self) -> dict | None:
        """
        Retrieve the header configuration section.

        Returns:
            dict | None: Header configuration dictionary if present,
            otherwise None.
        """
        cfg = self.get_config()

        return cfg.get("header", None)

    def get_seed(self) -> int:
        """
        Retrieve the random seed from the configuration.

        Returns:
            int: Seed value if defined in config, otherwise 42.
        """
        cfg = self.get_config()

        return cfg.get("seed", 42)

    def get_config(self) -> dict:
        """
        Retrieve the full configuration dictionary.

        Returns:
            dict: Entire configuration data loaded from YAML.
        """
        return self.__conf

    def set_seed(self, seed=42) -> None:
        """
        Update the seed value in the configuration.

        Args:
            seed (int): New seed value to set. Defaults to 42.

        Returns:
            None
        """

        old = self.get_seed()

        self.__conf["seed"] = seed

        logger.debug(f"Updated seed from {old} to {seed}")

    def set_header(self, **kwargs) -> None:
        """
        Update values in the header configuration section.

        Only existing keys in the header configuration are updated.
        Unknown keys are ignored.

        Args:
            **kwargs: Key-value pairs corresponding to header fields
                to update.

        Returns:
            None
        """
        for key, value in kwargs.items():
            if self.__conf["header"].get(key) is None:
                continue
            logger.debug(f"Updated {key}:{self.__conf['header'][key]} to {value}")
            self.__conf["header"][key] = value
