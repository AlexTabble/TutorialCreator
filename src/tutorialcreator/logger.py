import logging
from pathlib import Path

from .utils import PROJECT_ROOT

LOG_PATH = PROJECT_ROOT / "tutorialcreator.log"

#WARNING: Stolen from ChatGPT to save time. Learn logging properly later
def get_logger(name: str = __name__, log_file: str = LOG_PATH, level=logging.INFO):
    """
    Returns a logger for the package.
    
    Args:
        name: logger name (usually module name)
        log_file: file to log to
        level: logging level
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Avoid adding multiple handlers if logger is reused
    if not logger.hasHandlers():
        # Console handler
        ch = logging.StreamHandler()
        ch.setLevel(level)
        ch_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        ch.setFormatter(ch_formatter)
        logger.addHandler(ch)

        # File handler
        fh = logging.FileHandler(log_file)
        fh.setLevel(level)
        fh_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        fh.setFormatter(fh_formatter)
        logger.addHandler(fh)

    return logger

# Package-level default logger
logger = get_logger(name="tutorialcreator")
