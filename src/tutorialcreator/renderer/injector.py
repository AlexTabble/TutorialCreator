import logging
from pathlib import Path

import yaml
from jinja2 import ChoiceLoader, Environment, FileSystemLoader

from ..config import TutorialConfig
from ..core.tutorial import Tutorial

logger = logging.getLogger(__name__)


class TemplateInjector:
    """
    Responsible for rendering and injecting Jinja2 templates into tutorial output files.

    This class orchestrates:
    - Injection of YAML + templated headers
    - Rendering of question and memo templates using Jinja2
    - Writing generated content to tutorial output files
    - Managing template environments and macro loading

    Attributes:
        tut (Tutorial): The tutorial object being rendered.
        cfg (TutorialConfig): Configuration object providing header and settings.
    """

    def __init__(self, tut: Tutorial, cfg: TutorialConfig):
        """
        Initialize the TemplateInjector.

        Args:
            tut (Tutorial): Tutorial instance containing questions and output paths.
            cfg (TutorialConfig): Configuration instance for header and settings.
        """
        self.tut = tut
        self.cfg = cfg

    def inject_header(self) -> None:
        """
        Inject the header section into both tutorial and memo output files.

        This method:
        1. Retrieves header configuration from TutorialConfig
        2. Writes a YAML front matter block to both output files
        3. Renders a Jinja2 header template using the configuration
        4. Appends rendered header content to both files

        Returns:
            None
        """

        logger.debug(f"Injecting header for {self.tut.name}")
        header_dict = self.cfg.get_header()
        header = f"---\n{yaml.safe_dump(header_dict)}---\n\n"

        self.tut.tut_path.write_text(header, encoding="utf-8")
        self.tut.memo_path.write_text(header, encoding="utf-8")

        env = Environment(
            loader=FileSystemLoader(str(Path("templates") / "header_templates")),
            autoescape=False,
            trim_blocks=True,
            lstrip_blocks=True,
        )
        template = env.get_template(str(self.cfg.header_template))
        h = template.render(**header_dict)

        with open(self.tut.tut_path, "a") as fp:
            fp.write(h)
        with open(self.tut.memo_path, "a") as fp:
            fp.write(h)

    def _inject_template(self, template_path: Path, context: dict) -> str:
        """
        Render a Jinja2 template using a given context.

        This method sets up a Jinja2 environment with:
        - The template's directory
        - A shared macro directory
        - Custom global helpers from memo_macros

        Args:
            template_path (Path): Path to the Jinja2 template file.
            context (dict): Context variables used for rendering.

        Returns:
            str: Rendered template output.
        """
        template_dir = template_path.parent
        template_name = template_path.name

        MACRO_DIR = str(Path("templates") / "macros")

        env = Environment(
            loader=ChoiceLoader(
                [FileSystemLoader(str(template_dir)), FileSystemLoader(MACRO_DIR)]
            ),
            autoescape=False,
            trim_blocks=True,
            lstrip_blocks=True,
        )

        memo_macros = env.get_template("memo_macros.jinja").make_module()
        env.globals["ticks"] = memo_macros.ticks
        env.globals["tag"] = memo_macros.tag

        template = env.get_template(template_name)
        return template.render(**context, **{"u": "UNDEFINED"})

    def _inject_question(self, context: str):
        """
        Append rendered question content to the tutorial output file.

        Args:
            context (str): Rendered question string.
        """
        path = self.tut.tut_path
        with open(path, "a") as fp:
            fp.write("\n" + context)

    def _inject_question_memo(self, context: str):
        """
        Append rendered memo content to the memo output file.

        Args:
            context (str): Rendered memo string.
        """
        path = self.tut.memo_path
        with open(path, "a") as fp:
            fp.write("\n" + context)

    def clear(self) -> None:
        """
        Clear existing content from both tutorial and memo output files.

        This resets the output files before a fresh render.

        Returns:
            None
        """
        logger.debug(f"Clearing existing file contents for {self.tut.name}")
        self.tut.tut_path.write_text("", encoding="utf-8")
        self.tut.memo_path.write_text("", encoding="utf-8")

    def inject(self) -> None:
        """
        Render and inject all questions and memos into output files.

        Workflow:
        1. Iterate through all questions in the tutorial
        2. Compute parameters via each question's loader
        3. Render question and memo templates
        4. Append rendered content to respective output files

        Returns:
            None
        """
        questions = self.tut.Questions

        for q in questions:
            params = q.loader().compute()

            logger.debug(f"Injecting question and memo: {self.tut.name} | {q.id}")
            question_str = self._inject_template(q.question_template, params)
            memo_str = self._inject_template(q.memo_template, params)

            self._inject_question(question_str)
            self._inject_question_memo(memo_str)
