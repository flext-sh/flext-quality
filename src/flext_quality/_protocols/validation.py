# AUTO-GENERATED FILE — Regenerate with: make check
"""Source-derived structural model contracts.

Copyright (c) 2026 FLEXT Team. All rights reserved.
src/flext_quality/_protocols/validation
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Mapping, MutableMapping, MutableSequence, Sequence
from typing import TYPE_CHECKING, Protocol, runtime_checkable

from flext_web import FlextWebProtocols

if TYPE_CHECKING:
    from flext_quality import c, t


class FlextQualityProtocolsValidation:
    """Own the structural contracts declared by its model source."""

    @runtime_checkable
    class RuleDefinition(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        name: str
        type: c.Quality.RuleType
        description: str
        pattern: str | None
        action: str
        enabled: bool

    @runtime_checkable
    class Issue(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        type: str
        severity: str
        file: str
        line: int | None
        description: str
        recommendation: str
        context: Mapping[str, t.Primitives | None] | None

    @runtime_checkable
    class ValidationResult(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        total_items: int
        valid_items: int
        invalid_items: int

        @property
        def issues(self) -> Sequence[FlextQualityProtocolsValidation.Issue]:
            """Issues found during the validation run."""
            ...

        warnings: MutableSequence[str]
        errors: MutableSequence[str]
        metadata: MutableMapping[str, t.Primitives]

    @runtime_checkable
    class FileMetadata(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        path: str
        size: int
        modified_time: float
        extension: str
        is_markdown: bool
        lines: int
        words: int


__all__: list[str] = [
    "FlextQualityProtocolsValidation",
]
