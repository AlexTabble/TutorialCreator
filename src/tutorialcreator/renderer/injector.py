import logging
from pathlib import Path

import yaml
from jinja2 import ChoiceLoader, Environment, FileSystemLoader

from ..config import TutorialConfig
from ..core.tutorial import Tutorial

logger = logging.getLogger(__name__)


class TemplateInjector:

    def __init__(self, tut: Tutorial, cfg: TutorialConfig):
        self.tut = tut
        self.cfg = cfg

    def inject_header(self) -> None:

        logger.debug(f"Injecting header for {self.tut.name}")
        header_dict = self.cfg.get_header()
        header = f"---\n{yaml.safe_dump(header_dict)}---\n\n"

        self.tut.tut_path.write_text(header, encoding="utf-8")
        self.tut.memo_path.write_text(header, encoding="utf-8")

        env = Environment(
                loader=FileSystemLoader(str(Path('templates')/'header_templates')),
                autoescape=False,
                trim_blocks=True,
                lstrip_blocks=True,
                )
        template = env.get_template(str(self.cfg.header_template))
        h = template.render(**header_dict)

        with open(self.tut.tut_path, 'a') as fp:
            fp.write(h)
        with open(self.tut.memo_path, 'a') as fp:
            fp.write(h)


    def _inject_template(self, template_path: Path, context: dict) -> str:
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
        path = self.tut.tut_path
        with open(path, "a") as fp:
            fp.write("\n" + context)

    def _inject_question_memo(self, context: str):
        path = self.tut.memo_path
        with open(path, "a") as fp:
            fp.write("\n" + context)

    def clear(self) -> None:

        logger.debug(f'Clearing existing file contents for {self.tut.name}')
        self.tut.tut_path.write_text("", encoding="utf-8")
        self.tut.memo_path.write_text("", encoding="utf-8")

    def inject(self) -> None:
        questions = self.tut.Questions

        for q in questions:

            params = q.loader().compute()

            logger.debug(f'Injecting question and memo: {self.tut.name} | {q.id}')
            question_str = self._inject_template(q.question_template, params)
            memo_str = self._inject_template(q.memo_template, params)

            self._inject_question(question_str)
            self._inject_question_memo(memo_str)
