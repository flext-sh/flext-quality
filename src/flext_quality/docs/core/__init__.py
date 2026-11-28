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


__all__: tuple[str, ...] = ("FlextQualityConfigManager",)

install_lazy_exports(
    __name__,
    globals(),
    {"FlextQualityConfigManager": ".maintenance"},
    public_exports=__all__,
)
