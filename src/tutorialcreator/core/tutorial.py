import logging
from pathlib import Path

from .loader import Loader
from .question import Question

logger = logging.getLogger(__name__)


class Tutorial:
    def __init__(self, id: str, name: str, output_dir: Path):

        self.tid = id
        self.name = name
        self.tut_path: Path = output_dir / f"{name}.qmd"
        self.memo_path: Path = output_dir / f"{name}_memo.qmd"
        self.output_dir = output_dir

        self.Questions: list[Question] = []
        logger.info(f"Created tutorial {name}")

    def add_question(self, q: Question):
        self.Questions.append(q)

    def add_questions(
        self, questions: list[tuple[str, str | Path, str | Path, type[Loader]]]
    ) -> None:

        for qid, question_template, memo_template, loader in questions:
            q = Question(
                id=qid,
                question_template_path=question_template,
                memo_template_path=memo_template,
                loader=loader,
            )
            logger.debug(f"Adding question: {qid}")
            self.add_question(q)
