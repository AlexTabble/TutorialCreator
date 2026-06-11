import logging
from pathlib import Path

from .loader import Loader

logger = logging.getLogger(__name__)


class Question:
    def __init__(
        self,
        id: str,
        question_template_path: str | Path,
        memo_template_path: str | Path,
        loader: type[Loader],
    ):

        QUESTION_ROOT = Path("templates") / "question_templates"
        MEMO_ROOT = Path("templates") / "memo_templates"

        self.id = id
        self.question_template = QUESTION_ROOT / question_template_path
        self.memo_template = MEMO_ROOT / memo_template_path

        self.loader = loader

        self.params = {}
        self.computed = {}

    def bind_params(self, params: dict) -> None:
        self.params = params

        if len(self.computed) > 0:
            logger.debug(
                "Params already computed on previus iteration. Resetting params"
            )
            return

        self.computed = self.loader().compute(params)

    def clear_cache(self) -> None:
        if len(self.computed) > 0:
            self.computed = {}

