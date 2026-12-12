# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Quality. Constants package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_quality._constants.base import FlextQualityConstantsBase
    from flext_quality._constants.enums import FlextQualityConstantsEnums
    from flext_quality._constants.values import FlextQualityConstantsValues


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextQualityConstantsBase": ".base",
    "FlextQualityConstantsEnums": ".enums",
    "FlextQualityConstantsValues": ".values",
}
__all__ = (
    "FlextQualityConstantsBase",
    "FlextQualityConstantsEnums",
    "FlextQualityConstantsValues",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
