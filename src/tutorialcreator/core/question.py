import logging
from pathlib import Path

from .loader import Loader

logger = logging.getLogger(__name__)


class Question:
    """
    Represents a templated question system with associated memo and computed parameters.

    This class manages:
    - Question and memo template paths
    - Parameter binding
    - Lazy computation via a Loader class
    - Cached computed values for efficiency

    Attributes:
        id (str): Unique identifier for the question.
        question_template (Path): Path to the question template file.
        memo_template (Path): Path to the memo template file.
        loader (type[Loader]): Loader class responsible for computing derived values.
        params (dict): Raw input parameters bound to the question.
        computed (dict): Cached computed results derived from parameters.
    """

    def __init__(
        self,
        id: str,
        question_template_path: str | Path,
        memo_template_path: str | Path,
        loader: type[Loader],
    ):
        """
        Initialize a Question instance.

        Args:
            id (str): Unique identifier for the question.
            question_template_path (str | Path): Relative path to the question template
                inside the `templates/question_templates` directory.
            memo_template_path (str | Path): Relative path to the memo template
                inside the `templates/memo_templates` directory.
            loader (type[Loader]): A Loader class used to compute derived parameters.

        Notes:
            Template paths are resolved relative to:
            - templates/question_templates
            - templates/memo_templates
        """

        QUESTION_ROOT = Path("templates") / "question_templates"
        MEMO_ROOT = Path("templates") / "memo_templates"

        self.id = id
        self.question_template = QUESTION_ROOT / question_template_path
        self.memo_template = MEMO_ROOT / memo_template_path

        self.loader = loader

        self.params = {}
        self.computed = {}

    def bind_params(self, params: dict) -> None:
        """
        Bind input parameters to the question and compute derived values.

        If computed values already exist, they are preserved and recomputation is skipped.
        This acts as a simple caching mechanism.

        Args:
            params (dict): Dictionary of parameters to bind to the question.

        Returns:
            None

        Notes:
            - If `computed` is already populated, it will not be recomputed.
            - Use `clear_cache()` to force recomputation.
        """
        self.params = params

        if len(self.computed) > 0:
            logger.debug(
                "Params already computed on previus iteration. Resetting params"
            )
            return

        self.computed = self.loader().compute(params)

    def clear_cache(self) -> None:
        """
        Clear cached computed values.

        This forces recomputation the next time `bind_params` is called.

        Returns:
            None
        """
        if len(self.computed) > 0:
            self.computed = {}
