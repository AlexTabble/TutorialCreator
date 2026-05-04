import os
import re
import subprocess
import webbrowser
from pathlib import Path
from typing import Optional

from jinja2 import Environment
from jinja2.loaders import FileSystemLoader

from .loader import Loader
from .logger import logger
from .question import Question
from .tutorialconfig import TutorialConfig


class Tutorial:
    def __init__(self, name: str, output_dir: Optional[Path], config: TutorialConfig):

        self.tut_path = output_dir / f"{name}.qmd"
        self.memo_path = output_dir / f"{name}_memo.qmd"
        if output_dir is None:
            self.output_dir = os.getcwd()
        else:
            self.output_dir = output_dir

        self.Questions: list[Question] = []
        self.config = config
        self.__is_docx: bool = False
        logger.info(f"Created tutorial {name}")

    def add_question(self, q: Question):
        self.Questions.append(q)

    def __create_document_content(self) -> None:

        tutorial = []
        memo = []

        logger.debug("Starting document content binding")

        for q in self.Questions:
            q.bind_params(self.config.get_question_params(q.id))

            question = q.render_question()
            answer = q.render_memo()
            if self.__is_docx:
                pattern = r"\\textcolor\{(?:red|blue)\}\{.*?\}"
                answer = re.sub(pattern, "", answer, flags=re.DOTALL)

            logger.debug(f"{q.id} added to tutorial")

            tutorial.append(question)
            tutorial.append("\n---\n")
            memo.append(answer)
            memo.append("\n---\n")

        self.tutorial = "\n".join(tutorial)
        self.memo = "\n".join(memo)

    def __create_yaml_header(self) -> str:
        doc_params = self.config.get_tutorial_yaml()
        params = ""
        for key, value in doc_params.items():
            params += f"{key}: {value}\n"

        return "---\n" + params + "---" + "\n"

    # TODO: Add support for custom headers
    def create_header(self) -> str:
        HEADER_ROOT = Path("templates") / "header_templates"
        env = Environment(
            loader=FileSystemLoader(HEADER_ROOT),
            autoescape=False,
            trim_blocks=True,
            lstrip_blocks=True,
        )
        template = env.get_template(self.config.header_template)
        logger.debug(f"Inserting header metadata from {HEADER_ROOT}")
        return template.render(**self.config.get_tutorial_header())

    def bind_document(self, is_memo: bool = False) -> str:
        yaml = self.__create_yaml_header()
        header = self.create_header()
        self.__create_document_content()

        if is_memo:
            return str(yaml + header + self.memo)
        else:
            return str(yaml + header + self.tutorial)

    def create_quarto(self) -> None:

        already_computed = [
            True if len(q.computed) > 0 else False for q in self.Questions
        ]
        if True in already_computed:
            self.clear_cache()

        with open(self.tut_path, "w") as tut:
            tut.write(self.bind_document())
            logger.debug("Creating quarto tutorial")

        with open(self.memo_path, "w") as memo:
            memo.write(self.bind_document(is_memo=True))
            logger.debug("Creating quarto memo")

    def render(self) -> None:
        self.create_quarto()
        command = "render"
        tut_command = ["quarto", command, self.tut_path]
        memo_command = ["quarto", command, self.memo_path]

        subprocess.run(tut_command)
        subprocess.run(memo_command)

    def render_docx(self) -> None:
        self.__is_docx = True
        self.create_quarto()
        self.__is_docx = False

        # Render directly to docx — avoid the latex intermediate entirely
        docx_tut = [
            "quarto",
            "render",
            self.tut_path,
            "--to",
            "docx",
        ]  # optional style template
        docx_memo = [
            "quarto",
            "render",
            self.memo_path,
            "--to",
            "docx",
        ]

        subprocess.run(docx_tut)
        subprocess.run(docx_memo)

    # def render_docx(self) -> None:
    #     self.__is_docx = True
    #     self.create_quarto()
    #     self.__is_docx = False
    #
    #     tex_tut = ["quarto", "render", self.tut_path, "--to", "latex"]
    #     tex_memo = ["quarto", "render", self.memo_path, "--to", "latex"]
    #
    #     tex_tut_path = str(self.tut_path).replace(".qmd", ".tex")
    #     tex_memo_path = str(self.memo_path).replace(".qmd", ".tex")
    #
    #     docx_tut_path = str(self.tut_path).replace(".qmd", ".docx")
    #     docx_memo_path = str(self.memo_path).replace(".qmd", ".docx")
    #
    #     pandoc_tut = ["pandoc", tex_tut_path, "-o", docx_tut_path]
    #     pandoc_memo = ["pandoc", tex_memo_path, "-o", docx_memo_path]
    #
    #     subprocess.run(tex_tut)
    #     subprocess.run(tex_memo)
    #     subprocess.run(pandoc_tut)
    #     subprocess.run(pandoc_memo)

    def preview(self) -> None:
        self.create_quarto()
        command = "render"

        tut_command = ["quarto", command, self.tut_path, "--to", "html"]
        memo_command = ["quarto", command, self.memo_path, "--to", "html"]

        subprocess.run(tut_command)
        subprocess.run(memo_command)

        webbrowser.open_new_tab(str(self.tut_path).replace(".qmd", ".html"))
        webbrowser.open_new_tab(str(self.memo_path).replace(".qmd", ".html"))

    def add_questions(
        self, questions: list[tuple[str, str | Path, str | Path, Loader]]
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

    def clear_cache(self) -> None:
        for question in self.Questions:
            question.clear_cache()
            logger.debug(f"Cleared cache for question: {question.id}")
