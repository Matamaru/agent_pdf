from agent_pdf.agent import PDFAgent
from agent_pdf.runner import PDFRunner


def test_parse_payload_info_task() -> None:
    """`parse_payload` should map key/value fields into a `PDFTask`."""

    task = PDFAgent().parse_payload(("intent=info", "input=/tmp/doc.pdf", "trace_id=abc"))
    assert task.intent == "info"
    assert task.input_path == "/tmp/doc.pdf"
    assert task.metadata["trace_id"] == "abc"


def test_agent_missing_intent_returns_stable_error() -> None:
    """Running without an intent should return the missing-intent contract error."""

    result = PDFAgent().run(("input=/tmp/doc.pdf",))
    assert result.exit_code == 2
    assert result.reason == "missing_intent"


def test_agent_unsupported_intent_returns_stable_error() -> None:
    """Unsupported intents should map to deterministic validation errors."""

    result = PDFAgent().run(("intent=rotate", "input=/tmp/doc.pdf"))
    assert result.exit_code == 2
    assert result.reason == "unsupported_intent"


def test_runner_missing_input_for_info() -> None:
    """The runner should require an input path for the `info` intent."""

    result = PDFRunner().run(["info"])
    assert result.return_code == 2
    assert result.output == "missing_input:pdf"
