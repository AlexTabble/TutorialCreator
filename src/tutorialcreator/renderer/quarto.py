import logging
import subprocess
from pathlib import Path

from ..core.tutorial import Tutorial
from .outputformat import OutputFormat

logger = logging.getLogger(__name__)


class QuartoRenderer:
    """
    Renderer for converting Quarto (.qmd) tutorials into multiple output formats.

    This class uses the Quarto CLI to render tutorial and memo files into:
    - HTML
    - PDF (via XeLaTeX)
    - DOCX

    It operates on a Tutorial object and renders both:
    - main tutorial file
    - memo file

    Attributes:
        None
    """

    def render(self, tutorial: Tutorial, fmt: OutputFormat) -> None:
        """
        Render a tutorial into the specified output format.

        This method dispatches to the appropriate renderer based on format
        and processes both the tutorial and memo QMD files.

        Args:
            tutorial (Tutorial): The tutorial containing QMD file paths.
            fmt (OutputFormat): Desired output format (HTML, PDF, DOCX).

        Raises:
            ValueError: If an unsupported output format is provided.
            subprocess.CalledProcessError: If Quarto rendering fails.
        """
        dispatch = {
            OutputFormat.HTML: self._render_html,
            OutputFormat.PDF: self._render_pdf,
            OutputFormat.WORD: self._render_docx,
        }

        handler = dispatch.get(fmt)
        if handler is None:
            raise ValueError(f"Unsupported output format: {fmt}")

        logger.debug(f'Rendering {tutorial.name} to {fmt}')
        for qmd_path in (tutorial.tut_path, tutorial.memo_path):
            logger.info("Rendering '%s' → %s", qmd_path.name, fmt.value)
            handler(qmd_path)

    def _render_html(self, qmd_path: Path) -> None:
        """
        Render QMD to a self-contained HTML file.

        Args:
            qmd_path: Path to the source QMD file.
            output_dir: Directory to write rendered output into.
        """
        self._run(
            [
                "quarto",
                "render",
                str(qmd_path),
                "--to",
                "html",
            ]
        )

    def _render_pdf(self, qmd_path: Path) -> None:
        """
        Render QMD to PDF via XeLaTeX engine.

        Args:
            qmd_path: Path to the source QMD file.
            output_dir: Directory to write rendered output into.
        """
        self._run(
            [
                "quarto",
                "render",
                str(qmd_path),
                "--to",
                "pdf",
                "--pdf-engine",
                "xelatex",
            ]
        )

    def _render_docx(self, qmd_path: Path) -> None:
        """
        Render QMD to DOCX using the project reference template.

        Args:
            qmd_path: Path to the source QMD file.
            output_dir: Directory to write rendered output into.
        """
        self._run(
            [
                "quarto",
                "render",
                str(qmd_path),
                "--to",
                "docx",
            ]
        )

    def _run(self, cmd: list[str]) -> None:
        """
        Execute a shell command, logging output on failure.

        Args:
            cmd: Command as a list of string tokens.

        Raises:
            subprocess.CalledProcessError: On non-zero exit code.
        """
        logger.debug("Running: %s", " ".join(cmd))
        try:
            subprocess.run(
                cmd,
                check=True,
                capture_output=True,
                text=True,
            )
        except subprocess.CalledProcessError as exc:
            logger.error(
                "Quarto render failed (exit %d):\n%s",
                exc.returncode,
                exc.stderr,
            )
            raise
