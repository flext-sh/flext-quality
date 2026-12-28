# AUTO-GENERATED FILE — Regenerate with: make check
"""Source-derived structural model contracts.

Copyright (c) 2026 FLEXT Team. All rights reserved.
src/flext_quality/_protocols/style
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import MutableSequence, Sequence
from typing import Protocol, runtime_checkable

from flext_web import FlextWebProtocols


class FlextQualityProtocolsStyle:
    """Own the structural contracts declared by its model source."""

    @runtime_checkable
    class StyleIssue(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        type: str
        line: int
        content: str
        message: str
        severity: str

    @runtime_checkable
    class StyleFileResults(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        file: str

        @property
        def violations(self) -> Sequence[FlextQualityProtocolsStyle.StyleIssue]:
            """Style rule violations found in the file."""
            ...

        @property
        def issues(self) -> Sequence[FlextQualityProtocolsStyle.StyleIssue]:
            """Structural member projected from the owning model.

            All style issues found in the file, including violations and warnings.
            """
            ...

        suggestions: MutableSequence[str]

    @runtime_checkable
    class StyleSummaryMetrics(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        total_violations: int
        critical_issues: int
        warnings: int
        suggestions_count: int
        accessibility_issues: int

    @runtime_checkable
    class StyleValidationResults(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        files_checked: int

        @property
        def style_violations(self) -> Sequence[FlextQualityProtocolsStyle.StyleIssue]:
            """Style rule violations found across all checked files."""
            ...

        @property
        def accessibility_issues(
            self,
        ) -> Sequence[FlextQualityProtocolsStyle.StyleIssue]:
            """Accessibility-related issues found across all checked files."""
            ...

        @property
        def formatting_errors(self) -> Sequence[FlextQualityProtocolsStyle.StyleIssue]:
            """Formatting rule violations found across all checked files."""
            ...

        suggestions: MutableSequence[str]

        @property
        def summary(self) -> FlextQualityProtocolsStyle.StyleSummaryMetrics:
            """Aggregate counts summarizing the style validation run."""
            ...


__all__: list[str] = [
    "FlextQualityProtocolsStyle",
]
