# AUTO-GENERATED FILE — Regenerate with: make check
"""Source-derived structural model contracts.

Copyright (c) 2026 FLEXT Team. All rights reserved.
src/flext_quality/_protocols/links
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import TYPE_CHECKING, Protocol, runtime_checkable

from flext_web import FlextWebProtocols

if TYPE_CHECKING:
    from flext_quality import t


class FlextQualityProtocolsLinks:
    """Own the structural contracts declared by its model source."""

    @runtime_checkable
    class LinkRecord(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        text: str
        url: str
        type: str
        file: str
        line_number: int | None
        reference: str | None
        context: t.JsonMapping | None

    @runtime_checkable
    class LinkCheckResult(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        valid: bool | None
        url: str | None
        file: str | None
        line: int | None
        status_code: int | None
        error: str | None
        type: str | None
        target: str | None
        src: str | None
        text: str | None
        anchor: str | None
        warning: str | None
        context: t.JsonMapping
        response_time: float | None
        redirected: bool | None
        final_url: str | None
        content_type: str | None

    @runtime_checkable
    class LinkPerformanceMetrics(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        total_time: float
        average_response_time: float
        slowest_response: float

    @runtime_checkable
    class LinkValidatorResults(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        timestamp: str
        links_checked: int
        valid_links: int
        broken_links: int
        warnings: int

        @property
        def errors(self) -> Sequence[FlextQualityProtocolsLinks.LinkCheckResult]:
            """Detailed results for links that failed validation."""
            ...

        @property
        def warnings_list(self) -> Sequence[FlextQualityProtocolsLinks.LinkCheckResult]:
            """Detailed results for links that produced a non-fatal warning."""
            ...

        @property
        def performance(self) -> FlextQualityProtocolsLinks.LinkPerformanceMetrics:
            """Measured timing performance of the link validation run."""
            ...


__all__: list[str] = [
    "FlextQualityProtocolsLinks",
]
