import logging
from pathlib import Path

from .loader import Loader
from .question import Question

logger = logging.getLogger(__name__)


class Tutorial:
    """
    Represents a tutorial composed of multiple templated questions.

    This class manages:
    - Tutorial metadata (id, name)
    - Output file paths for generated content
    - A collection of Question objects
    - Batch creation of questions from configuration data

    Attributes:
        tid (str): Unique tutorial identifier.
        name (str): Name of the tutorial.
        tut_path (Path): Output path for the main tutorial file.
        memo_path (Path): Output path for the memo file.
        output_dir (Path): Directory where output files are written.
        Questions (list[Question]): List of associated Question objects.
    """
    def __init__(self, id: str, name: str, output_dir: Path):
        """
        Initialize a Tutorial instance.

        Args:
            id (str): Unique identifier for the tutorial.
            name (str): Human-readable tutorial name.
            output_dir (Path): Directory where generated tutorial files will be stored.

        Notes:
            The tutorial generates two output files:
            - `{name}.qmd` for the main tutorial
            - `{name}_memo.qmd` for supporting memo content
        """

        self.tid = id
        self.name = name
        self.tut_path: Path = output_dir / f"{name}.qmd"
        self.memo_path: Path = output_dir / f"{name}_memo.qmd"
        self.output_dir = output_dir

        self.Questions: list[Question] = []
        logger.info(f"Created tutorial {name}")

    def add_question(self, q: Question):
        """
        Add a single Question to the tutorial.

        Args:
            q (Question): A Question instance to append to the tutorial.

        Returns:
            None
        """
        self.Questions.append(q)

    def add_questions(
        self, questions: list[tuple[str, str | Path, str | Path, type[Loader]]]
    ) -> None:
        """
        Add multiple questions to the tutorial from a structured list.

        Each tuple must contain:
        - question id
        - question template path
        - memo template path
        - Loader class used for computation

        Args:
            questions (list[tuple]): A list of question definitions in the form:
                (qid, question_template, memo_template, loader)

        Returns:
            None

        Example:
            add_questions([
                ("q1", "q1.md", "q1_memo.md", MyLoader),
                ("q2", "q2.md", "q2_memo.md", MyLoader),
            ])
        """

        for qid, question_template, memo_template, loader in questions:
            q = Question(
                id=qid,
                question_template_path=question_template,
                memo_template_path=memo_template,
                loader=loader,
            )
            logger.debug(f"Adding question: {qid}")
            self.add_question(q)
