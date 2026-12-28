"""Script and tool execution models for flext-quality.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

# Why: mro-fix-27vfb — `Path` backs a real Pydantic model field
# (ExecutionRequest.script_path) and must resolve at runtime; a
# TYPE_CHECKING-only import leaves that field unresolved and the model
# unbuildable at first instantiation (model_rebuild() is prohibited).
from pathlib import Path
from types import MappingProxyType

from flext_web import m

from flext_quality import t


class FlextQualityModelsExecution:
    """Own the script and tool execution models of ``m.Quality``."""

    class ExecutionRequest(m.ManagedModel):
        """Request payload for a deferred command execution."""

        script_path: Path = m.Field(
            description="Filesystem path of the script to execute.",
        )
        runtime: str = m.Field(
            description=(
                "Runtime used to execute the script (e.g. python, typescript, "
                "ruff, pyrefly)."
            ),
        )
        args: Sequence[str] = m.Field(
            default_factory=tuple,
            description="Command-line arguments passed to the script.",
        )
        timeout_ms: int = m.Field(
            description=(
                "Maximum time, in milliseconds, the execution may run before "
                "being terminated."
            ),
        )

    class ExecutionResult(m.ManagedModel):
        """Structured result payload from a command execution."""

        success: bool = m.Field(
            description="Whether the executed command completed successfully.",
        )
        exit_code: int = m.Field(
            description="Process exit code returned by the executed command.",
        )
        stdout: str = m.Field(
            default="",
            description="Standard output captured from the executed command.",
        )
        stderr: str = m.Field(
            default="",
            description="Standard error output captured from the executed command.",
        )

    class McpToolCall(m.ManagedModel):
        """MCP tool invocation request contract."""

        server: str = m.Field(
            description="Identifier of the MCP server hosting the tool to invoke.",
        )
        tool: str = m.Field(
            description="Name of the MCP tool to invoke on the server.",
        )
        params: t.JsonMapping = m.Field(
            default_factory=lambda: MappingProxyType[str, t.JsonValue]({}),
            description="Parameters passed to the invoked MCP tool.",
        )

    class McpToolResult(m.ManagedModel):
        """MCP tool invocation response contract."""

        success: bool = m.Field(
            description="Whether the MCP tool invocation completed successfully.",
        )
        data: Mapping[str, str] | None = m.Field(
            default=None,
            description="Data payload returned by the MCP tool invocation.",
        )
        error: str | None = m.Field(
            default=None,
            description=(
                "Error message returned by the MCP tool invocation, when applicable."
            ),
        )


__all__: list[str] = ["FlextQualityModelsExecution"]
