# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Quality. Utilities package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_quality._utilities.quality import FlextQualityUtilitiesQuality


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextQualityUtilitiesQuality": ".quality",
}
__all__ = ("FlextQualityUtilitiesQuality",)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
