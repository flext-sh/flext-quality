"""Scheduled maintenance models for flext-quality.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import MutableMapping, MutableSequence, Sequence
from typing import Annotated

from flext_web import m

from flext_quality import t


class FlextQualityModelsMaintenance:
    """Own the scheduled maintenance models of ``m.Quality``."""

    class ScheduleTaskConfig(m.ManagedModel):
        """Task configuration for scheduled documentation maintenance."""

        description: str = m.Field(
            description=("Human-readable description of what the scheduled task does."),
        )
        command: str = m.Field(
            description="Shell command executed when the scheduled task runs.",
        )
        timeout: Annotated[
            t.PositiveInt,
            m.Field(
                default=300,
                description=(
                    "Maximum time, in seconds, the task command may run before "
                    "being terminated."
                ),
            ),
        ]

    class ScheduleEntry(m.ManagedModel):
        """Single schedule entry definition."""

        enabled: bool = m.Field(
            default=True,
            description="Whether this schedule entry is active.",
        )
        time: str = m.Field(
            description="Time of day at which the scheduled tasks should run.",
        )
        tasks: Sequence[str] = m.Field(
            default_factory=tuple,
            description="Names of the tasks executed by this schedule entry.",
        )
        day: str | None = m.Field(
            default=None,
            description=(
                "Optional day of the week this schedule entry applies to; None "
                "means every day."
            ),
        )

    class ErrorHandlingConfig(m.ManagedModel):
        """Error handling settings for scheduled maintenance."""

        max_retries: Annotated[
            t.NonNegativeInt,
            m.Field(
                default=3,
                description=(
                    "Maximum number of times a failed scheduled task is retried."
                ),
            ),
        ]
        retry_delay: Annotated[
            t.NonNegativeInt,
            m.Field(
                default=60,
                description=(
                    "Delay, in seconds, between retry attempts for a failed "
                    "scheduled task."
                ),
            ),
        ]
        fail_fast: bool = m.Field(
            default=False,
            description=(
                "Whether to stop scheduled maintenance immediately on the first "
                "task failure."
            ),
        )
        notify_on_failure: bool = m.Field(
            default=True,
            description=("Whether to send a notification when a scheduled task fails."),
        )

    class LoggingConfig(m.ManagedModel):
        """Logging configuration for scheduled maintenance."""

        enabled: bool = m.Field(
            default=True,
            description=("Whether logging is enabled for scheduled maintenance runs."),
        )
        log_file: str = m.Field(
            description=(
                "Filesystem path of the log file written by scheduled maintenance."
            ),
        )
        max_log_size: str = m.Field(
            default="10MB",
            description=(
                "Maximum size the log file may reach before rotation (e.g. '10MB')."
            ),
        )
        retention_days: Annotated[
            t.PositiveInt,
            m.Field(
                default=30,
                description=(
                    "Number of days rotated log files are retained before deletion."
                ),
            ),
        ]

    class MaintenanceConfig(m.ManagedModel):
        """Root configuration for scheduled documentation maintenance."""

        enabled: bool = m.Field(
            default=True,
            description="Whether scheduled documentation maintenance is enabled.",
        )
        reports_dir: str = m.Field(
            description="Directory where maintenance reports are written.",
        )
        backup_dir: str = m.Field(
            description=(
                "Directory where backups created during maintenance are stored."
            ),
        )
        schedules: MutableMapping[
            str,
            FlextQualityModelsMaintenance.ScheduleEntry,
        ] = m.Field(
            default_factory=dict[str, "FlextQualityModelsMaintenance.ScheduleEntry"],
            description=(
                "Named schedule entries controlling when maintenance tasks run."
            ),
        )
        tasks: MutableMapping[
            str,
            FlextQualityModelsMaintenance.ScheduleTaskConfig,
        ] = m.Field(
            default_factory=dict[
                str, "FlextQualityModelsMaintenance.ScheduleTaskConfig"
            ],
            description=(
                "Named task definitions available to be run by schedule entries."
            ),
        )
        error_handling: FlextQualityModelsMaintenance.ErrorHandlingConfig = m.Field(
            description=(
                "Error handling policy applied to scheduled maintenance task failures."
            ),
        )
        logging: FlextQualityModelsMaintenance.LoggingConfig = m.Field(
            description=(
                "Logging configuration applied to scheduled maintenance runs."
            ),
        )

    class ScheduleResults(m.ManagedModel):
        """Execution summary for scheduled maintenance runs."""

        start_time: str = m.Field(
            description="Timestamp at which the scheduled maintenance run started.",
        )
        tasks_completed: int = m.Field(
            default=0,
            description="Number of scheduled tasks that completed successfully.",
        )
        errors: MutableSequence[str] = m.Field(
            default_factory=list[str],
            description="Error messages produced by failed scheduled tasks.",
        )
        warnings: MutableSequence[str] = m.Field(
            default_factory=list[str],
            description=(
                "Warning messages produced during the scheduled maintenance run."
            ),
        )
        end_time: str = m.Field(
            default="",
            description="Timestamp at which the scheduled maintenance run ended.",
        )
        duration_seconds: int = m.Field(
            default=0,
            description=(
                "Total duration of the scheduled maintenance run, in seconds."
            ),
        )


__all__: list[str] = ["FlextQualityModelsMaintenance"]
