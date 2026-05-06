import logging
import subprocess
from pathlib import Path

from ..core.tutorial import Tutorial
from .outputformat import OutputFormat

logger = logging.getLogger(__name__)


class QuartoRenderer:

    def render(self, tutorial: Tutorial, fmt: OutputFormat) -> None:
        dispatch = {
            OutputFormat.HTML: self._render_html,
            OutputFormat.PDF: self._render_pdf,
            OutputFormat.WORD: self._render_docx,
        }

        handler = dispatch.get(fmt)
        if handler is None:
            raise ValueError(f"Unsupported output format: {fmt}")

        for qmd_path in (tutorial.tut_path, tutorial.memo_path):
            logger.info("Rendering '%s' → %s", qmd_path.name, fmt.value)
            handler(qmd_path, tutorial.output_dir)

    def _render_html(self, qmd_path: Path, output_dir: Path) -> None:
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
                "--output-dir",
                str(output_dir),
            ]
        )

    def _render_pdf(self, qmd_path: Path, output_dir: Path) -> None:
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
                "--output-dir",
                str(output_dir),
            ]
        )

    def _render_docx(self, qmd_path: Path, output_dir: Path) -> None:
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
                "--output-dir",
                str(output_dir),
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
