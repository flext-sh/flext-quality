# AUTO-GENERATED FILE — Regenerate with: make check
"""Pydantic models for flext-quality.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from flext_web import FlextWebModels

from flext_quality._models import (
    FlextQualityModelsArguments,
    FlextQualityModelsAudit,
    FlextQualityModelsBase,
    FlextQualityModelsContent,
    FlextQualityModelsExecution,
    FlextQualityModelsLinks,
    FlextQualityModelsMaintenance,
    FlextQualityModelsNotification,
    FlextQualityModelsOptimization,
    FlextQualityModelsStyle,
    FlextQualityModelsValidation,
)


class FlextQualityModels(FlextWebModels):
    """Namespace for flext-quality models."""

    class Quality(
        FlextQualityModelsArguments,
        FlextQualityModelsAudit,
        FlextQualityModelsBase,
        FlextQualityModelsContent,
        FlextQualityModelsExecution,
        FlextQualityModelsLinks,
        FlextQualityModelsMaintenance,
        FlextQualityModelsNotification,
        FlextQualityModelsOptimization,
        FlextQualityModelsStyle,
        FlextQualityModelsValidation,
    ):
        """Quality-specific models namespace."""


m = FlextQualityModels
__all__: list[str] = ["FlextQualityModels", "m"]
