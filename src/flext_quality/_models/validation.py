"""Documentation validation models for flext-quality.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Mapping, MutableMapping, MutableSequence
from typing import Annotated

from flext_web import m

from flext_quality import c, t


class FlextQualityModelsValidation:
    """Own the documentation validation models of ``m.Quality``."""

    class RuleDefinition(m.ManagedModel):
        """A rule definition from YAML."""

        name: str = m.Field(
            description="Unique name identifying the rule.",
        )
        type: c.Quality.RuleType = m.Field(
            description=(
                "Category of quality rule (e.g. content, style, link, accessibility)."
            ),
        )
        description: str = m.Field(
            description="Human-readable explanation of what the rule checks.",
        )
        pattern: str | None = m.Field(
            default=None,
            description=(
                "Optional regular expression pattern the rule matches against, "
                "when applicable."
            ),
        )
        action: str = m.Field(
            description=(
                "Action to take when the rule matches (e.g. flag as error or warning)."
            ),
        )
        enabled: bool = m.Field(
            default=True,
            description="Whether this rule is active during validation runs.",
        )

    class Issue(m.ManagedModel):
        """Canonical issue model for documentation tooling."""

        type: Annotated[
            str,
            m.Field(
                description=("Issue type identifier"),
            ),
        ]
        severity: Annotated[
            str,
            m.Field(description="Severity level identifier"),
        ]
        file: Annotated[
            str,
            m.Field(description="File path where issue was found"),
        ]
        line: Annotated[
            int | None,
            m.Field(
                description="Issue line number",
            ),
        ] = None
        description: Annotated[
            str,
            m.Field(
                description="Issue description",
            ),
        ] = ""
        recommendation: Annotated[
            str,
            m.Field(description="Recommended fix"),
        ] = ""
        context: Annotated[
            Mapping[str, t.Primitives | None] | None,
            m.Field(
                default=None,
                description=(
                    "Optional structured context data associated with the issue."
                ),
            ),
        ]

    class ValidationResult(m.ManagedModel):
        """Canonical validation result for documentation tooling."""

        total_items: int = m.Field(
            default=0,
            description="Total number of items evaluated by the validation run.",
        )
        valid_items: int = m.Field(
            default=0,
            description="Number of items that passed validation.",
        )
        invalid_items: int = m.Field(
            default=0,
            description="Number of items that failed validation.",
        )
        issues: MutableSequence[FlextQualityModelsValidation.Issue] = m.Field(
            default_factory=list["FlextQualityModelsValidation.Issue"],
            description="Issues found during the validation run.",
        )
        warnings: MutableSequence[str] = m.Field(
            default_factory=list[str],
            description=(
                "Non-fatal warning messages produced during the validation run."
            ),
        )
        errors: MutableSequence[str] = m.Field(
            default_factory=list[str],
            description="Fatal error messages produced during the validation run.",
        )
        metadata: MutableMapping[str, t.Primitives] = m.Field(
            default_factory=dict[str, t.Primitives],
            description="Additional metadata describing the validation run.",
        )

    class FileMetadata(m.ManagedModel):
        """Metadata about a documentation file."""

        path: str = m.Field(
            description="Filesystem path of the documentation file.",
        )
        size: int = m.Field(default=0, description="File size in bytes.")
        modified_time: float = m.Field(
            default=0.0,
            description="Last modification time of the file, as a Unix timestamp.",
        )
        extension: str = m.Field(
            default="",
            description="File extension, including the leading dot (e.g. '.md').",
        )
        is_markdown: bool = m.Field(
            default=False,
            description="Whether the file is a Markdown document.",
        )
        lines: int = m.Field(
            default=0,
            description="Number of lines in the file.",
        )
        words: int = m.Field(
            default=0,
            description="Number of words in the file.",
        )


__all__: list[str] = ["FlextQualityModelsValidation"]
