from os.path import join
from pathlib import Path

from jinja2 import ChoiceLoader, Environment, FileSystemLoader

from .loader import Loader


class Question:

    def __init__(
        self,
        id: str,
        question_template_path: str,
        memo_template_path: str,
        loader: Loader,
    ):

        self.id = id
        self.question_template = Path(
            join("templates", "question_templates", question_template_path)
        )
        self.memo_template = Path(
            join("templates", "memo_templates", memo_template_path)
        )
        self.loader = loader

        self.params = {}
        self.computed = {}

    def bind_params(self, params: dict) -> None:
        self.params = params
        self.computed = self.loader.compute(params)

    def _render_template(self, template_path: Path, context: dict) -> str:
        template_dir = template_path.parent
        template_name = template_path.name

        MACRO_DIR = str(join("templates", "macros"))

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
        return template.render(**context)

    def render_question(self) -> str:
        return self._render_template(
            self.question_template,
            {**self.params, **self.computed, "u": "UNDEFINED"},
        )

    def render_memo(self) -> str:
        return self._render_template(
            self.memo_template, {**self.params, **self.computed, "u": "UNDEFINED"}
        )
