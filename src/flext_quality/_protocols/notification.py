# AUTO-GENERATED FILE — Regenerate with: make check
"""Source-derived structural model contracts.

Copyright (c) 2026 FLEXT Team. All rights reserved.
src/flext_quality/_protocols/notification
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import MutableSequence
from typing import Protocol, runtime_checkable

from flext_web import FlextWebProtocols


class FlextQualityProtocolsNotification:
    """Own the structural contracts declared by its model source."""

    @runtime_checkable
    class ChannelConfig(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        enabled: bool

    @runtime_checkable
    class NotifierResults(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        notifications_sent: int
        errors: MutableSequence[str]
        timestamp: str


__all__: list[str] = [
    "FlextQualityProtocolsNotification",
]
