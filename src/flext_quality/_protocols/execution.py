# AUTO-GENERATED FILE — Regenerate with: make check
"""Source-derived structural model contracts.

Copyright (c) 2026 FLEXT Team. All rights reserved.
src/flext_quality/_protocols/execution
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import TYPE_CHECKING, Protocol, runtime_checkable

from flext_web import FlextWebProtocols

if TYPE_CHECKING:
    from flext_quality import t


class FlextQualityProtocolsExecution:
    """Own the structural contracts declared by its model source."""

    @runtime_checkable
    class ExecutionRequest(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        script_path: Path
        runtime: str
        args: Sequence[str]
        timeout_ms: int

    @runtime_checkable
    class ExecutionResult(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        success: bool
        exit_code: int
        stdout: str
        stderr: str

    @runtime_checkable
    class McpToolCall(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        server: str
        tool: str
        params: t.JsonMapping

    @runtime_checkable
    class McpToolResult(FlextWebProtocols.BaseModel, Protocol):
        """Structural data contract projected from the owning model."""

        success: bool
        data: Mapping[str, str] | None
        error: str | None


__all__: list[str] = [
    "FlextQualityProtocolsExecution",
]
