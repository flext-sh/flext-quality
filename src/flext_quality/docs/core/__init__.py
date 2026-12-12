# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Quality.docs.core package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_quality.docs.core.maintenance import FlextQualityConfigManager


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextQualityConfigManager": ".maintenance",
}
__all__ = ("FlextQualityConfigManager",)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
