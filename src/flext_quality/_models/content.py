"""Content validation models for flext-quality.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import MutableMapping, MutableSequence

from flext_web import m

from flext_quality import t


class FlextQualityModelsContent:
    """Own the content validation models of ``m.Quality``."""

    class ContentIssue(m.ManagedModel):
        """Issue found in documentation content."""

        type: str = m.Field(
            description="Identifier of the content issue type.",
        )
        file: str | None = m.Field(
            default=None,
            description="Path of the documentation file the issue was found in.",
        )
        line: int | None = m.Field(
            default=None,
            description="One-based line number where the issue was found.",
        )
        content: str | None = m.Field(
            default=None,
            description="Text content associated with the issue.",
        )
        error: str | None = m.Field(
            default=None,
            description="Error message describing the issue, when applicable.",
        )
        word_count: int | None = m.Field(
            default=None,
            description=(
                "Word count measured for the content associated with the issue."
            ),
        )
        readability_score: float | None = m.Field(
            default=None,
            description=(
                "Readability score measured for the content associated with the issue."
            ),
        )
        warning: str | None = m.Field(
            default=None,
            description="Non-fatal warning message associated with the issue.",
        )

    class ContentValidatorResults(m.ManagedModel):
        """Results for documentation content validation."""

        timestamp: str = m.Field(
            description=("Timestamp at which the content validation run was executed."),
        )
        files_checked: int = m.Field(
            default=0,
            description="Number of documentation files checked during the run.",
        )
        content_issues: MutableSequence[FlextQualityModelsContent.ContentIssue] = (
            m.Field(
                default_factory=list["FlextQualityModelsContent.ContentIssue"],
                description="Content issues found across all checked files.",
            )
        )
        quality_metrics: MutableMapping[str, t.Scalar] = m.Field(
            default_factory=dict[str, t.Scalar],
            description=(
                "Aggregate scalar quality metrics computed from the checked content."
            ),
        )

    class ContentMetrics(m.ManagedModel):
        """Content quality metrics for a documentation file."""

        word_count: int = m.Field(
            default=0,
            description="Number of words in the document.",
        )
        sentence_count: int = m.Field(
            default=0,
            description="Number of sentences in the document.",
        )
        avg_words_per_sentence: float = m.Field(
            default=0.0,
            description="Average number of words per sentence in the document.",
        )
        readability_score: float = m.Field(
            default=0.0,
            description="Computed readability score for the document.",
        )
        has_code_blocks: bool = m.Field(
            default=False,
            description="Whether the document contains one or more code blocks.",
        )
        has_lists: bool = m.Field(
            default=False,
            description="Whether the document contains one or more lists.",
        )
        has_headers: bool = m.Field(
            default=False,
            description="Whether the document contains one or more headings.",
        )


__all__: list[str] = ["FlextQualityModelsContent"]
