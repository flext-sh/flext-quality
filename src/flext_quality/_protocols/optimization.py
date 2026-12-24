# AUTO-GENERATED FILE — Regenerate with: make check
"""Source-derived structural model contracts.

Copyright (c) 2026 FLEXT Team. All rights reserved.
src/flext_quality/_protocols/optimization
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import MutableSequence
from typing import TYPE_CHECKING, Protocol, runtime_checkable

from flext_web import FlextWebProtocols

if TYPE_CHECKING:
    from flext_quality import t


class FlextQualityProtocolsOptimization:
    """Own the structural contracts declared by its model source."""

    @runtime_checkable
    class OptimizerResults(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        timestamp: str
        files_processed: int
        changes_made: int
        backups_created: MutableSequence[str]
        optimizations: MutableSequence[t.MutableStrMapping]


__all__: list[str] = [
    "FlextQualityProtocolsOptimization",
]
