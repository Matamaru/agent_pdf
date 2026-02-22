"""Dataclasses shared by the runner and agent bridge."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class PDFTask:
    """Normalized PDF task parsed from bridge payload input."""

    intent: str
    input_path: str = ""
    output_path: str = ""
    inputs: tuple[str, ...] = ()
    metadata: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class PDFResult:
    """Stable result contract consumable by layer-1 bridges."""

    exit_code: int
    reason: str
    details: dict[str, str] = field(default_factory=dict)
