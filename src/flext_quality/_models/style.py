"""Documentation style models for flext-quality.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import MutableSequence

from flext_web import m


class FlextQualityModelsStyle:
    """Own the documentation style models of ``m.Quality``."""

    class StyleIssue(m.ManagedModel):
        """A documentation style violation."""

        type: str = m.Field(
            description="Identifier of the style rule that was violated.",
        )
        line: int = m.Field(
            description="One-based line number where the violation occurred.",
        )
        content: str = m.Field(
            description="Text content of the offending line.",
        )
        message: str = m.Field(
            description="Human-readable description of the violation.",
        )
        severity: str = m.Field(
            description=(
                "Severity level of the violation (e.g. critical, high, medium, low)."
            ),
        )

    class StyleFileResults(m.ManagedModel):
        """Style findings for one file."""

        file: str = m.Field(
            description="Path of the documentation file that was checked.",
        )
        violations: MutableSequence[FlextQualityModelsStyle.StyleIssue] = m.Field(
            description="Style rule violations found in the file."
        )
        issues: MutableSequence[FlextQualityModelsStyle.StyleIssue] = m.Field(
            description=(
                "All style issues found in the file, including violations and warnings."
            ),
        )
        suggestions: MutableSequence[str] = m.Field(
            description=("Human-readable suggestions for improving the file's style."),
        )

    class StyleSummaryMetrics(m.ManagedModel):
        """Counts for a style validation run."""

        total_violations: int = m.Field(
            description=(
                "Total number of style violations found across all checked files."
            ),
        )
        critical_issues: int = m.Field(
            description="Number of style issues classified as critical severity.",
        )
        warnings: int = m.Field(
            description="Number of style warnings raised during the run.",
        )
        suggestions_count: int = m.Field(
            description=(
                "Number of style improvement suggestions generated during the run."
            ),
        )
        accessibility_issues: int = m.Field(
            description=(
                "Number of accessibility-related style issues found during the run."
            ),
        )

    class StyleValidationResults(m.ManagedModel):
        """Aggregated style findings."""

        files_checked: int = m.Field(
            description=(
                "Number of documentation files inspected during the style "
                "validation run."
            ),
        )
        style_violations: MutableSequence[FlextQualityModelsStyle.StyleIssue] = m.Field(
            description="Style rule violations found across all checked files.",
        )
        accessibility_issues: MutableSequence[FlextQualityModelsStyle.StyleIssue] = (
            m.Field(
                description=(
                    "Accessibility-related issues found across all checked files."
                ),
            )
        )
        formatting_errors: MutableSequence[FlextQualityModelsStyle.StyleIssue] = (
            m.Field(
                description=(
                    "Formatting rule violations found across all checked files."
                ),
            )
        )
        suggestions: MutableSequence[str] = m.Field(
            description=(
                "Human-readable suggestions for improving style across all "
                "checked files."
            ),
        )
        summary: FlextQualityModelsStyle.StyleSummaryMetrics = m.Field(
            description=("Aggregate counts summarizing the style validation run."),
        )


__all__: list[str] = ["FlextQualityModelsStyle"]
