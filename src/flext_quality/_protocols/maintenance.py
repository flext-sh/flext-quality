# AUTO-GENERATED FILE — Regenerate with: make check
"""Source-derived structural model contracts.

Copyright (c) 2026 FLEXT Team. All rights reserved.
src/flext_quality/_protocols/maintenance
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Mapping, MutableSequence, Sequence
from typing import TYPE_CHECKING, Protocol, runtime_checkable

from flext_web import FlextWebProtocols

if TYPE_CHECKING:
    from flext_quality import t


class FlextQualityProtocolsMaintenance:
    """Own the structural contracts declared by its model source."""

    @runtime_checkable
    class ScheduleTaskConfig(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        description: str
        command: str
        timeout: t.PositiveInt

    @runtime_checkable
    class ScheduleEntry(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        enabled: bool
        time: str
        tasks: Sequence[str]
        day: str | None

    @runtime_checkable
    class ErrorHandlingConfig(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        max_retries: t.NonNegativeInt
        retry_delay: t.NonNegativeInt
        fail_fast: bool
        notify_on_failure: bool

    @runtime_checkable
    class LoggingConfig(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        enabled: bool
        log_file: str
        max_log_size: str
        retention_days: t.PositiveInt

    @runtime_checkable
    class MaintenanceConfig(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        enabled: bool
        reports_dir: str
        backup_dir: str

        @property
        def schedules(
            self,
        ) -> Mapping[str, FlextQualityProtocolsMaintenance.ScheduleEntry]:
            """Named schedule entries controlling when maintenance tasks run."""
            ...

        @property
        def tasks(
            self,
        ) -> Mapping[str, FlextQualityProtocolsMaintenance.ScheduleTaskConfig]:
            """Named task definitions available to be run by schedule entries."""
            ...

        @property
        def error_handling(
            self,
        ) -> FlextQualityProtocolsMaintenance.ErrorHandlingConfig:
            """Structural member projected from the owning model.

            Error handling policy applied to scheduled maintenance task failures.
            """
            ...

        @property
        def logging(self) -> FlextQualityProtocolsMaintenance.LoggingConfig:
            """Logging configuration applied to scheduled maintenance runs."""
            ...

    @runtime_checkable
    class ScheduleResults(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        start_time: str
        tasks_completed: int
        errors: MutableSequence[str]
        warnings: MutableSequence[str]
        end_time: str
        duration_seconds: int


__all__: list[str] = [
    "FlextQualityProtocolsMaintenance",
]
