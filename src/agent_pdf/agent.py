"""Bridge-friendly PDF agent API."""

from __future__ import annotations

from .contracts import error_code_for
from .models import PDFResult, PDFTask
from .runner import PDFRunner


class PDFAgent:
    """Standalone PDF domain agent with stable control-plane contract."""

    def __init__(self) -> None:
        """Initialize the agent with the default PDF runner."""

        self._runner = PDFRunner()

    def parse_payload(self, payload: tuple[str, ...]) -> PDFTask:
        """Parse ``key=value`` payload values into a normalized task model."""

        data: dict[str, str] = {}
        for item in payload:
            raw = item.strip()
            if not raw or "=" not in raw:
                continue
            key, value = raw.split("=", 1)
            key = key.strip().lower()
            value = value.strip()
            if key:
                data[key] = value

        intent = data.get("intent", "").strip().lower()
        input_path = data.get("input", "").strip()
        output_path = data.get("output", "").strip()
        inputs_raw = data.get("inputs", "").strip()
        inputs = tuple(part.strip() for part in inputs_raw.split(",") if part.strip()) if inputs_raw else ()
        metadata = {k: v for k, v in data.items() if k not in {"intent", "input", "output", "inputs"}}
        return PDFTask(
            intent=intent,
            input_path=input_path,
            output_path=output_path,
            inputs=inputs,
            metadata=metadata,
        )

    def execute_task(self, task: PDFTask) -> PDFResult:
        """Execute task through runner and map to bridge result contract."""

        if not task.intent:
            return PDFResult(exit_code=error_code_for("missing_intent"), reason="missing_intent")
        if task.intent == "info":
            if not task.input_path:
                return PDFResult(exit_code=error_code_for("missing_input"), reason="missing_input")
            result = self._runner.run(["info", task.input_path])
            reason = "accepted" if result.return_code == 0 else self._reason_from_output(result.output)
            return PDFResult(exit_code=result.return_code, reason=reason, details={"output": result.output})
        if task.intent == "merge":
            if not task.output_path or not task.inputs:
                return PDFResult(exit_code=error_code_for("missing_input"), reason="missing_input")
            argv = ["merge", task.output_path, *task.inputs]
            result = self._runner.run(argv)
            reason = "accepted" if result.return_code == 0 else self._reason_from_output(result.output)
            return PDFResult(exit_code=result.return_code, reason=reason, details={"output": result.output})
        return PDFResult(exit_code=error_code_for("unsupported_intent"), reason="unsupported_intent")

    def run(self, payload: tuple[str, ...]) -> PDFResult:
        """Control-plane entrypoint used by layer-1 domain bridges."""

        task = self.parse_payload(payload)
        return self.execute_task(task)

    @staticmethod
    def _reason_from_output(output: str) -> str:
        """Map runner output prefixes to stable reason codes."""

        if output.startswith("unsupported_intent"):
            return "unsupported_intent"
        if output.startswith("missing_intent"):
            return "missing_intent"
        if output.startswith("missing_input"):
            return "missing_input"
        if output.startswith("invalid_input"):
            return "invalid_input"
        return "failed"
