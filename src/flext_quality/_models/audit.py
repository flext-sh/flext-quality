"""Documentation audit models for flext-quality.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Mapping, MutableMapping, MutableSequence, Sequence

from flext_web import m

from flext_quality import t


class FlextQualityModelsAudit:
    """Own the documentation audit models of ``m.Quality``."""

    class AuditMetrics(m.ManagedModel):
        """Typed metrics for documentation audit results."""

        total_issues: int = m.Field(
            default=0,
            description="Total number of documentation issues found by the audit.",
        )
        severity_breakdown: MutableMapping[str, int] = m.Field(
            default_factory=dict[str, int],
            description=(
                "Count of issues found for each severity level (e.g. critical, "
                "high, medium, low)."
            ),
        )
        quality_score: int = m.Field(
            default=0,
            description=(
                "Overall documentation quality score from 0 to 100, higher is better."
            ),
        )
        files_analyzed: int = m.Field(
            default=0,
            description="Number of documentation files the audit inspected.",
        )
        issues_per_file: float = m.Field(
            default=0.0,
            description="Average number of issues found per analyzed file.",
        )

    class AuditRecommendation(m.ManagedModel):
        """Typed recommendation from documentation audit."""

        priority: str = m.Field(
            description=(
                "Priority level of the recommendation (e.g. high, medium, low)."
            ),
        )
        category: str = m.Field(
            description=(
                "Category the recommendation belongs to (e.g. content, style, links)."
            ),
        )
        recommendation: str = m.Field(
            description=("Human-readable text describing the recommended improvement."),
        )
        actions: Sequence[str] = m.Field(
            default_factory=tuple,
            description=(
                "Concrete action items suggested to address the recommendation."
            ),
        )

    class AuditorResults(m.ManagedModel):
        """Results for documentation audit execution."""

        timestamp: str = m.Field(
            description="Timestamp at which the documentation audit was executed.",
        )
        files_analyzed: int = m.Field(
            default=0,
            description="Number of documentation files the audit analyzed.",
        )
        issues: MutableSequence[
            MutableMapping[
                str,
                t.Primitives | Sequence[str] | Sequence[Mapping[str, str]] | None,
            ]
        ] = m.Field(
            default_factory=list[
                MutableMapping[
                    str,
                    t.Primitives | Sequence[str] | Sequence[Mapping[str, str]] | None,
                ]
            ],
            description=(
                "Raw issue records collected during the audit, keyed by field name."
            ),
        )
        metrics: FlextQualityModelsAudit.AuditMetrics = m.Field(
            description=(
                "Aggregate quality metrics computed from the audit's findings."
            ),
        )
        recommendations: MutableSequence[
            FlextQualityModelsAudit.AuditRecommendation
        ] = m.Field(
            default_factory=list["FlextQualityModelsAudit.AuditRecommendation"],
            description="Recommendations generated from the audit's findings.",
        )


__all__: list[str] = ["FlextQualityModelsAudit"]
