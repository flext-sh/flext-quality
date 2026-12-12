# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Quality.hooks package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_quality.hooks.base import FlextQualityBaseHook
    from flext_quality.hooks.manager import FlextQualityHookManager


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextQualityBaseHook": ".base",
    "FlextQualityHookManager": ".manager",
}
__all__ = ("FlextQualityBaseHook", "FlextQualityHookManager")

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
