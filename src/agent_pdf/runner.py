"""Command routing implementation for PDF controls."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .contracts import error_code_for, is_supported_intent


@dataclass(frozen=True)
class PDFCommandResult:
    """Process-oriented command result for CLI dispatch."""

    return_code: int
    output: str


class PDFRunner:
    """Runner for deterministic info/merge PDF controls."""

    def run(self, argv: list[str]) -> PDFCommandResult:
        """Dispatch an argv-style command to the corresponding PDF control."""

        if not argv:
            return PDFCommandResult(return_code=error_code_for("missing_intent"), output="missing_intent")

        intent = str(argv[0]).strip().lower()
        if not is_supported_intent(intent):
            return PDFCommandResult(
                return_code=error_code_for("unsupported_intent"),
                output=f"unsupported_intent:{intent}",
            )

        if intent == "info":
            if len(argv) < 2:
                return PDFCommandResult(return_code=error_code_for("missing_input"), output="missing_input:pdf")
            return self._info(pdf_path=Path(argv[1]))

        if intent == "merge":
            if len(argv) < 4:
                return PDFCommandResult(
                    return_code=error_code_for("missing_input"),
                    output="missing_input:merge_requires_output_and_two_inputs",
                )
            output_path = Path(argv[1])
            inputs = [Path(item) for item in argv[2:]]
            return self._merge(output_path=output_path, inputs=inputs)

        return PDFCommandResult(return_code=error_code_for("unsupported_intent"), output=f"unsupported_intent:{intent}")

    def _info(self, *, pdf_path: Path) -> PDFCommandResult:
        """Return metadata/page-count information for a single PDF file."""

        if not pdf_path.exists():
            return PDFCommandResult(return_code=error_code_for("invalid_input"), output=f"invalid_input:{pdf_path}")
        try:
            from pypdf import PdfReader

            reader = PdfReader(str(pdf_path))
            metadata = reader.metadata or {}
            lines = [f"file: {pdf_path}", f"pages: {len(reader.pages)}"]
            if metadata:
                lines.append("metadata:")
                for key, value in metadata.items():
                    lines.append(f"  {key}: {value}")
            return PDFCommandResult(return_code=0, output="\n".join(lines))
        except Exception as exc:
            return PDFCommandResult(return_code=error_code_for("failed"), output=f"failed:{exc}")

    def _merge(self, *, output_path: Path, inputs: list[Path]) -> PDFCommandResult:
        """Merge multiple input PDFs into one output PDF."""

        for item in inputs:
            if not item.exists():
                return PDFCommandResult(return_code=error_code_for("invalid_input"), output=f"invalid_input:{item}")
        try:
            from pypdf import PdfReader, PdfWriter

            writer = PdfWriter()
            for item in inputs:
                reader = PdfReader(str(item))
                for page in reader.pages:
                    writer.add_page(page)
            with output_path.open("wb") as handle:
                writer.write(handle)
            return PDFCommandResult(return_code=0, output=f"merged {len(inputs)} files -> {output_path}")
        except Exception as exc:
            return PDFCommandResult(return_code=error_code_for("failed"), output=f"failed:{exc}")
