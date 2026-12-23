# AUTO-GENERATED FILE — Regenerate with: make check
"""Source-derived structural model contracts.

Copyright (c) 2026 FLEXT Team. All rights reserved.
src/flext_quality/_protocols/content
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import MutableMapping, Sequence
from typing import TYPE_CHECKING, Protocol, runtime_checkable

from flext_web import FlextWebProtocols

if TYPE_CHECKING:
    from flext_quality import t


class FlextQualityProtocolsContent:
    """Own the structural contracts declared by its model source."""

    @runtime_checkable
    class ContentIssue(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        type: str
        file: str | None
        line: int | None
        content: str | None
        error: str | None
        word_count: int | None
        readability_score: float | None
        warning: str | None

    @runtime_checkable
    class ContentValidatorResults(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        timestamp: str
        files_checked: int

        @property
        def content_issues(self) -> Sequence[FlextQualityProtocolsContent.ContentIssue]:
            """Content issues found across all checked files."""
            ...

        quality_metrics: MutableMapping[str, t.Scalar]

    @runtime_checkable
    class ContentMetrics(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        word_count: int
        sentence_count: int
        avg_words_per_sentence: float
        readability_score: float
        has_code_blocks: bool
        has_lists: bool
        has_headers: bool


__all__: list[str] = [
    "FlextQualityProtocolsContent",
]
