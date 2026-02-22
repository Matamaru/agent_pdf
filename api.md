# agent_pdf API Reference

This document focuses on the core public functions and how to use them quickly.

## 1. Main Entry Points

- `PDFAgent.run(payload)` for control-plane style integration
- `PDFRunner.run(argv)` for command-style execution
- `agent-pdf` CLI for terminal usage

## 2. `PDFAgent` (Recommended for Integrations)

### `PDFAgent.parse_payload(payload: tuple[str, ...]) -> PDFTask`

Parses tuple entries in `key=value` format into a normalized `PDFTask`.

Example:

```python
from agent_pdf import PDFAgent

task = PDFAgent().parse_payload(
    ("intent=merge", "output=/tmp/out.pdf", "inputs=/tmp/a.pdf,/tmp/b.pdf")
)
print(task.intent)       # merge
print(task.output_path)  # /tmp/out.pdf
print(task.inputs)       # ('/tmp/a.pdf', '/tmp/b.pdf')
```

### `PDFAgent.execute_task(task: PDFTask) -> PDFResult`

Executes a pre-built `PDFTask` and returns a contract-friendly result.

Example:

```python
from agent_pdf.agent import PDFAgent
from agent_pdf.models import PDFTask

task = PDFTask(intent="info", input_path="/tmp/sample.pdf")
result = PDFAgent().execute_task(task)
print(result.exit_code, result.reason)
```

### `PDFAgent.run(payload: tuple[str, ...]) -> PDFResult`

Convenience method that does parse + execute in one call.

Example:

```python
from agent_pdf import PDFAgent

result = PDFAgent().run(("intent=info", "input=/tmp/sample.pdf"))
if result.exit_code == 0:
    print(result.details["output"])
else:
    print("error:", result.reason)
```

## 3. `PDFRunner` (Low-Level)

### `PDFRunner.run(argv: list[str]) -> PDFCommandResult`

Executes intents using argv-style commands (`info` or `merge`).

Example:

```python
from agent_pdf import PDFRunner

runner = PDFRunner()
result = runner.run(["merge", "/tmp/merged.pdf", "/tmp/a.pdf", "/tmp/b.pdf"])
print(result.return_code)
print(result.output)
```

## 4. Contract Helpers

### `is_supported_intent(intent: str) -> bool`

```python
from agent_pdf.contracts import is_supported_intent

print(is_supported_intent("info"))   # True
print(is_supported_intent("rotate")) # False
```

### `error_code_for(reason: str) -> int`

```python
from agent_pdf.contracts import error_code_for

print(error_code_for("accepted"))      # 0
print(error_code_for("missing_input")) # 2
```

## 5. Data Models

`PDFTask`
- `intent: str`
- `input_path: str`
- `output_path: str`
- `inputs: tuple[str, ...]`
- `metadata: dict[str, str]`

`PDFResult`
- `exit_code: int`
- `reason: str`
- `details: dict[str, str]`

`PDFCommandResult`
- `return_code: int`
- `output: str`

## 6. Supported Intents

`info`
- requires `input=<pdf_path>`

`merge`
- requires `output=<output_pdf_path>`
- requires `inputs=<pdf1,pdf2,...>`

## 7. Reason Codes

- `accepted`
- `missing_intent`
- `unsupported_intent`
- `missing_input`
- `invalid_input`
- `failed`

## 8. CLI Examples

```bash
agent-pdf info /path/to/input.pdf
agent-pdf merge /path/to/output.pdf /path/to/a.pdf /path/to/b.pdf
```
