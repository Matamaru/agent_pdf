"""Command-line interface for PDF utilities."""

from __future__ import annotations

import argparse
from pathlib import Path

from .runner import PDFRunner


def build_parser() -> argparse.ArgumentParser:
    """Build and return the command-line parser for ``agent-pdf``."""

    parser = argparse.ArgumentParser(
        prog="agent-pdf",
        description="Inspect and modify PDF files.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    info_parser = subparsers.add_parser("info", help="Print page count and metadata for a PDF.")
    info_parser.add_argument("pdf", type=Path, help="Path to the PDF file.")

    merge_parser = subparsers.add_parser("merge", help="Merge multiple PDFs into one output file.")
    merge_parser.add_argument("output", type=Path, help="Output PDF path.")
    merge_parser.add_argument("inputs", nargs="+", type=Path, help="Input PDF paths.")

    return parser


def main() -> int:
    """Run the CLI entrypoint and return a process-style exit code."""

    parser = build_parser()
    args = parser.parse_args()
    runner = PDFRunner()

    if args.command == "info":
        result = runner.run(["info", str(args.pdf)])
        print(result.output)
        return result.return_code
    if args.command == "merge":
        argv = ["merge", str(args.output), *[str(item) for item in args.inputs]]
        result = runner.run(argv)
        print(result.output)
        return result.return_code

    parser.error(f"Unsupported command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
