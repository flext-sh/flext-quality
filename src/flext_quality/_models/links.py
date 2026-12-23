"""Link validation models for flext-quality.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import MutableSequence
from types import MappingProxyType

from flext_web import m

from flext_quality import t


class FlextQualityModelsLinks:
    """Own the link validation models of ``m.Quality``."""

    class LinkRecord(m.ManagedModel):
        """Record of a link found in documentation."""

        text: str = m.Field(
            description="Visible text of the link as it appears in the document.",
        )
        url: str = m.Field(
            description="Target URL or path the link points to.",
        )
        type: str = m.Field(
            description="Kind of link (e.g. external, internal, anchor, image).",
        )
        file: str = m.Field(
            description="Path of the documentation file the link was found in.",
        )
        line_number: int | None = m.Field(
            default=None,
            description="One-based line number where the link was found.",
        )
        reference: str | None = m.Field(
            default=None,
            description="Reference label, for reference-style Markdown links.",
        )
        context: t.JsonMapping | None = m.Field(
            default=None,
            description=("Optional structured context data associated with the link."),
        )

    class LinkCheckResult(m.ManagedModel):
        """Result of checking a single link."""

        valid: bool | None = m.Field(
            default=None,
            description=(
                "Whether the link was found to be valid; None if not yet checked."
            ),
        )
        url: str | None = m.Field(
            default=None,
            description="Target URL or path that was checked.",
        )
        file: str | None = m.Field(
            default=None,
            description=(
                "Path of the documentation file the checked link was found in."
            ),
        )
        line: int | None = m.Field(
            default=None,
            description="One-based line number where the checked link was found.",
        )
        status_code: int | None = m.Field(
            default=None,
            description="HTTP status code returned when checking an external link.",
        )
        error: str | None = m.Field(
            default=None,
            description=(
                "Error message describing why the link check failed, when applicable."
            ),
        )
        type: str | None = m.Field(
            default=None,
            description=(
                "Kind of link that was checked (e.g. external, internal, anchor, "
                "image)."
            ),
        )
        target: str | None = m.Field(
            default=None,
            description="Resolved target the link points to.",
        )
        src: str | None = m.Field(
            default=None,
            description="Source attribute value for an image or media link.",
        )
        text: str | None = m.Field(
            default=None,
            description="Visible text of the checked link.",
        )
        anchor: str | None = m.Field(
            default=None,
            description="Heading anchor the link references, when applicable.",
        )
        warning: str | None = m.Field(
            default=None,
            description="Non-fatal warning raised while checking the link.",
        )
        context: t.JsonMapping = m.Field(
            default_factory=lambda: MappingProxyType[str, t.JsonValue]({}),
            description=(
                "Additional structured context captured while checking the link."
            ),
        )
        response_time: float | None = m.Field(
            default=None,
            description=(
                "Time taken, in seconds, to receive a response for the link check."
            ),
        )
        redirected: bool | None = m.Field(
            default=None,
            description=("Whether the link check followed one or more HTTP redirects."),
        )
        final_url: str | None = m.Field(
            default=None,
            description="Final URL reached after following any redirects.",
        )
        content_type: str | None = m.Field(
            default=None,
            description=(
                "Content-Type header value returned by the checked link's response."
            ),
        )

    class LinkPerformanceMetrics(m.ManagedModel):
        """Measured link validation duration."""

        total_time: float = m.Field(
            default=0.0,
            description="Total time, in seconds, spent validating all links.",
        )
        average_response_time: float = m.Field(
            default=0.0,
            description=(
                "Average response time, in seconds, across all checked links."
            ),
        )
        slowest_response: float = m.Field(
            default=0.0,
            description=(
                "Slowest single response time, in seconds, observed while "
                "checking links."
            ),
        )

    class LinkValidatorResults(m.ManagedModel):
        """Results for documentation link validation."""

        timestamp: str = m.Field(
            description="Timestamp at which the link validation run was executed.",
        )
        links_checked: int = m.Field(
            default=0,
            description="Total number of links checked during the run.",
        )
        valid_links: int = m.Field(
            default=0,
            description="Number of links found to be valid.",
        )
        broken_links: int = m.Field(
            default=0,
            description="Number of links found to be broken.",
        )
        warnings: int = m.Field(
            default=0,
            description="Number of non-fatal warnings raised during the run.",
        )
        errors: MutableSequence[FlextQualityModelsLinks.LinkCheckResult] = m.Field(
            default_factory=list["FlextQualityModelsLinks.LinkCheckResult"],
            description="Detailed results for links that failed validation.",
        )
        warnings_list: MutableSequence[FlextQualityModelsLinks.LinkCheckResult] = (
            m.Field(
                default_factory=list["FlextQualityModelsLinks.LinkCheckResult"],
                description=(
                    "Detailed results for links that produced a non-fatal warning."
                ),
            )
        )
        performance: FlextQualityModelsLinks.LinkPerformanceMetrics = m.Field(
            description=("Measured timing performance of the link validation run."),
        )


__all__: list[str] = ["FlextQualityModelsLinks"]
