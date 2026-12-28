"""Notification models for flext-quality.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import MutableSequence

from flext_web import m


class FlextQualityModelsNotification:
    """Own the notification models of ``m.Quality``."""

    class ChannelConfig(m.ManagedModel):
        """Notification channel toggle configuration."""

        enabled: bool = m.Field(
            default=True,
            description="Whether this notification channel is active.",
        )

    class NotifierResults(m.ManagedModel):
        """Results for documentation notification runs."""

        notifications_sent: int = m.Field(
            default=0,
            description="Number of notifications successfully sent.",
        )
        errors: MutableSequence[str] = m.Field(
            default_factory=list[str],
            description="Error messages produced while sending notifications.",
        )
        timestamp: str = m.Field(
            description="Timestamp at which the notification run was executed.",
        )


__all__: list[str] = ["FlextQualityModelsNotification"]
