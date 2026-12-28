# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Quality. Models package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_quality._models.arguments import FlextQualityModelsArguments
    from flext_quality._models.audit import FlextQualityModelsAudit
    from flext_quality._models.base import FlextQualityModelsBase
    from flext_quality._models.content import FlextQualityModelsContent
    from flext_quality._models.execution import FlextQualityModelsExecution
    from flext_quality._models.links import FlextQualityModelsLinks
    from flext_quality._models.maintenance import FlextQualityModelsMaintenance
    from flext_quality._models.notification import FlextQualityModelsNotification
    from flext_quality._models.optimization import FlextQualityModelsOptimization
    from flext_quality._models.style import FlextQualityModelsStyle
    from flext_quality._models.validation import FlextQualityModelsValidation


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextQualityModelsArguments": ".arguments",
    "FlextQualityModelsAudit": ".audit",
    "FlextQualityModelsBase": ".base",
    "FlextQualityModelsContent": ".content",
    "FlextQualityModelsExecution": ".execution",
    "FlextQualityModelsLinks": ".links",
    "FlextQualityModelsMaintenance": ".maintenance",
    "FlextQualityModelsNotification": ".notification",
    "FlextQualityModelsOptimization": ".optimization",
    "FlextQualityModelsStyle": ".style",
    "FlextQualityModelsValidation": ".validation",
}
__all__ = (
    "FlextQualityModelsArguments",
    "FlextQualityModelsAudit",
    "FlextQualityModelsBase",
    "FlextQualityModelsContent",
    "FlextQualityModelsExecution",
    "FlextQualityModelsLinks",
    "FlextQualityModelsMaintenance",
    "FlextQualityModelsNotification",
    "FlextQualityModelsOptimization",
    "FlextQualityModelsStyle",
    "FlextQualityModelsValidation",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
