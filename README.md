# agent_pdf

`agent_pdf` is a standalone PDF domain package for agent control planes and local CLI use.

## What It Provides

- `agent-pdf` CLI for quick PDF operations
- `PDFAgent` for control-plane and adapter integrations
- `PDFRunner` for deterministic command-style execution

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## CLI Quick Start

Inspect metadata and page count:

```bash
agent-pdf info ./input.pdf
```

Merge files:

```bash
agent-pdf merge ./merged.pdf ./part1.pdf ./part2.pdf
```

## Python Quick Start

```python
from agent_pdf import PDFAgent

result = PDFAgent().run(("intent=info", "input=/tmp/input.pdf"))
print(result.exit_code)  # 0 on success
print(result.reason)     # accepted | error reason
print(result.details.get("output", ""))
```

## Input Contract

Intent `info`:
- required: `intent=info`
- required: `input=<pdf_path>`

Intent `merge`:
- required: `intent=merge`
- required: `output=<output_pdf_path>`
- required: `inputs=<pdf1,pdf2,...>`

## Return Contract

`PDFAgent.run(...)` returns `PDFResult`:
- `exit_code: int`
- `reason: str`
- `details: dict[str, str]`

Standard reasons:
- `accepted`
- `missing_intent`
- `unsupported_intent`
- `missing_input`
- `invalid_input`
- `failed`

## Integration Note

`PDFAgent` matches the same bridge shape used by other standalone domain packages:

```python
from agent_pdf import PDFAgent

payload = (
    "intent=merge",
    "output=/tmp/merged.pdf",
    "inputs=/tmp/a.pdf,/tmp/b.pdf",
)
result = PDFAgent().run(payload)
```

For a full function-by-function reference with examples, see `api.md`.
