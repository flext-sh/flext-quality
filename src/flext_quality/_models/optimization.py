"""Content optimization models for flext-quality.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import MutableSequence

from flext_web import m

from flext_quality import t


class FlextQualityModelsOptimization:
    """Own the content optimization models of ``m.Quality``."""

    class OptimizerResults(m.ManagedModel):
        """Results of a documentation optimization run."""

        timestamp: str = m.Field(
            description=(
                "Timestamp at which the documentation optimization run was executed."
            ),
        )
        files_processed: int = m.Field(
            default=0,
            description="Number of documentation files processed during the run.",
        )
        changes_made: int = m.Field(
            default=0,
            description=(
                "Number of changes applied to documentation files during the run."
            ),
        )
        backups_created: MutableSequence[str] = m.Field(
            default_factory=list[str],
            description=(
                "Paths of backup files created before modifying documentation."
            ),
        )
        optimizations: MutableSequence[t.MutableStrMapping] = m.Field(
            default_factory=list[t.MutableStrMapping],
            description=(
                "Records describing each optimization applied during the run."
            ),
        )


__all__: list[str] = ["FlextQualityModelsOptimization"]
