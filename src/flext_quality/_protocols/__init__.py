# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Quality. Protocols package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_quality._protocols.arguments import FlextQualityProtocolsArguments
    from flext_quality._protocols.audit import FlextQualityProtocolsAudit
    from flext_quality._protocols.base import FlextQualityProtocolsBase
    from flext_quality._protocols.content import FlextQualityProtocolsContent
    from flext_quality._protocols.execution import FlextQualityProtocolsExecution
    from flext_quality._protocols.links import FlextQualityProtocolsLinks
    from flext_quality._protocols.maintenance import FlextQualityProtocolsMaintenance
    from flext_quality._protocols.notification import FlextQualityProtocolsNotification
    from flext_quality._protocols.optimization import FlextQualityProtocolsOptimization
    from flext_quality._protocols.quality import FlextQualityProtocolsQuality
    from flext_quality._protocols.style import FlextQualityProtocolsStyle
    from flext_quality._protocols.validation import FlextQualityProtocolsValidation


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextQualityProtocolsArguments": ".arguments",
    "FlextQualityProtocolsAudit": ".audit",
    "FlextQualityProtocolsBase": ".base",
    "FlextQualityProtocolsContent": ".content",
    "FlextQualityProtocolsExecution": ".execution",
    "FlextQualityProtocolsLinks": ".links",
    "FlextQualityProtocolsMaintenance": ".maintenance",
    "FlextQualityProtocolsNotification": ".notification",
    "FlextQualityProtocolsOptimization": ".optimization",
    "FlextQualityProtocolsQuality": ".quality",
    "FlextQualityProtocolsStyle": ".style",
    "FlextQualityProtocolsValidation": ".validation",
}
__all__ = (
    "FlextQualityProtocolsArguments",
    "FlextQualityProtocolsAudit",
    "FlextQualityProtocolsBase",
    "FlextQualityProtocolsContent",
    "FlextQualityProtocolsExecution",
    "FlextQualityProtocolsLinks",
    "FlextQualityProtocolsMaintenance",
    "FlextQualityProtocolsNotification",
    "FlextQualityProtocolsOptimization",
    "FlextQualityProtocolsQuality",
    "FlextQualityProtocolsStyle",
    "FlextQualityProtocolsValidation",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
