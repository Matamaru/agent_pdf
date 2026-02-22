"""Shared contracts for PDF command routing."""

PDF_CONTRACT_VERSION = "0.2.0"

PDF_SUPPORTED_INTENTS: tuple[str, ...] = (
    "info",
    "merge",
)

PDF_ERROR_CODE_BY_REASON: dict[str, int] = {
    "accepted": 0,
    "missing_intent": 2,
    "unsupported_intent": 2,
    "missing_input": 2,
    "invalid_input": 2,
    "failed": 1,
}


def is_supported_intent(intent: str) -> bool:
    """Return ``True`` when ``intent`` is supported by the runner contract."""

    return intent in PDF_SUPPORTED_INTENTS


def error_code_for(reason: str) -> int:
    """Map a reason to a stable process-compatible error code."""

    return PDF_ERROR_CODE_BY_REASON.get(reason, 1)
