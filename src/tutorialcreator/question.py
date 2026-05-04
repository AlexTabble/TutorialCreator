from os.path import join
from pathlib import Path

from jinja2 import ChoiceLoader, Environment, FileSystemLoader

from .loader import Loader
from .logger import logger


class Question:

    def __init__(
        self,
        id: str,
        question_template_path: str | Path,
        memo_template_path: str | Path,
        loader: Loader,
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
            # self.computed = {}

        self.computed = self.loader().compute(params)

    def clear_cache(self) -> None:
        self.computed = {}
        logger.debug(f"Cache cleared for {self.id}")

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
        logger.debug(
            f"Injecting template values into {template.filename} for {self.id} with state:{self.loader._rng.bit_generator.state}"
        )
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
