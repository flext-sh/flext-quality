# AUTO-GENERATED FILE — Regenerate with: make check
"""Source-derived structural model contracts.

Copyright (c) 2026 FLEXT Team. All rights reserved.
src/flext_quality/_protocols/audit
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Mapping, MutableMapping, MutableSequence, Sequence
from typing import TYPE_CHECKING, Protocol, runtime_checkable

from flext_web import FlextWebProtocols

if TYPE_CHECKING:
    from flext_quality import t


class FlextQualityProtocolsAudit:
    """Own the structural contracts declared by its model source."""

    @runtime_checkable
    class AuditMetrics(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        total_issues: int
        severity_breakdown: MutableMapping[str, int]
        quality_score: int
        files_analyzed: int
        issues_per_file: float

    @runtime_checkable
    class AuditRecommendation(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        priority: str
        category: str
        recommendation: str
        actions: Sequence[str]

    @runtime_checkable
    class AuditorResults(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        timestamp: str
        files_analyzed: int
        issues: MutableSequence[
            MutableMapping[
                str, t.Primitives | Sequence[str] | Sequence[Mapping[str, str]] | None
            ]
        ]

        @property
        def metrics(self) -> FlextQualityProtocolsAudit.AuditMetrics:
            """Aggregate quality metrics computed from the audit's findings."""
            ...

        @property
        def recommendations(
            self,
        ) -> Sequence[FlextQualityProtocolsAudit.AuditRecommendation]:
            """Recommendations generated from the audit's findings."""
            ...


__all__: list[str] = [
    "FlextQualityProtocolsAudit",
]
