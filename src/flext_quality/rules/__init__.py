# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Quality.rules package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_quality.rules.engine import FlextQualityRulesEngine
    from flext_quality.rules.loader import FlextQualityRulesLoader
    from flext_quality.rules.validators import FlextQualityValidators


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextQualityRulesEngine": ".engine",
    "FlextQualityRulesLoader": ".loader",
    "FlextQualityValidators": ".validators",
}
__all__ = (
    "FlextQualityRulesEngine",
    "FlextQualityRulesLoader",
    "FlextQualityValidators",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
