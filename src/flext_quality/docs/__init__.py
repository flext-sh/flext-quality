# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Quality.docs package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_quality.docs.dashboard import FlextQualityDocumentationDashboard
    from flext_quality.docs.notifications import FlextQualityDocumentationNotifier
    from flext_quality.docs.scheduled_maintenance import (
        FlextQualityScheduledMaintenance,
    )


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextQualityDocumentationDashboard": ".dashboard",
    "FlextQualityDocumentationNotifier": ".notifications",
    "FlextQualityScheduledMaintenance": ".scheduled_maintenance",
}
__all__ = (
    "FlextQualityDocumentationDashboard",
    "FlextQualityDocumentationNotifier",
    "FlextQualityScheduledMaintenance",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
