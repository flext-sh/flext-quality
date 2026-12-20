"""Public API facade for flext-quality.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path
from typing import override

from flext_quality import (
    FlextQualityServiceBase,
    FlextQualitySettings,
    c,
    m,
    p,
    r,
    t,
    u,
)
from flext_quality.hooks import FlextQualityHookManager
from flext_quality.rules import FlextQualityRulesLoader


class FlextQuality(FlextQualityServiceBase[t.JsonMapping]):
    """Coordinate quality operations through the canonical facade instance."""

    _hooks: FlextQualityHookManager = m.PrivateAttr(
        default_factory=FlextQualityHookManager,
    )
    _rules_loader: FlextQualityRulesLoader = m.PrivateAttr(
        default_factory=FlextQualityRulesLoader,
    )

    @override
    def execute(self) -> p.Result[t.JsonMapping]:
        """Execute the default quality runtime operation.

        Returns:
            The resulting ``p.Result[t.JsonMapping]``.

        """
        return self.fetch_status()

    def execute_hook(
        self,
        event: str,
        input_data: t.JsonMapping,
    ) -> p.Result[t.JsonMapping]:
        """Execute hooks registered for an event.

        Args:
            event: Hook event name (for example ``"PreToolUse"``).
            input_data: Hook input payload forwarded to the registered hooks.

        Returns:
            The hook execution result, or a failure result.

        """
        return self._hooks.execute(event, input_data)

    @staticmethod
    def format_hook_output(
        *,
        continue_exec: bool = True,
        message: str | None = None,
        blocked_reason: str | None = None,
    ) -> p.Result[str]:
        """Format hook output for Claude Code as JSON string.

        Args:
            continue_exec: Whether Claude Code may continue after the hook.
            message: Optional message surfaced to the model.
            blocked_reason: Optional reason emitted when the hook blocks.

        Returns:
            The resulting ``p.Result[str]``.

        """
        return r[str].ok(
            u.Quality.format_hook_output(
                continue_exec=continue_exec,
                message=message,
                blocked_reason=blocked_reason,
            ),
        )

    def fetch_hook_config_json(self) -> p.Result[str]:
        """Return hooks configuration as JSON string."""
        return r[str].ok(self._hooks.fetch_config_json())

    def fetch_status(self) -> p.Result[t.JsonMapping]:
        """Return quality service status snapshot."""
        settings = FlextQualitySettings.fetch_global()
        return r[t.JsonMapping].ok({
            "name": c.Quality.MCP_SERVER_NAME,
            "version": c.Quality.MCP_SERVER_VERSION,
            "settings": {
                "hook_timeout_ms": settings.Quality.hook_timeout_ms,
                "rule_timeout_seconds": settings.Quality.rule_timeout_seconds,
                "cache_enabled": settings.Quality.cache_enabled,
                "mcp_server_port": settings.Quality.mcp_server_port,
            },
            "hooks_registered": len(self._hooks.fetch_config()),
        })

    def load_rules(self, path: Path) -> p.Result[Sequence[p.Quality.RuleDefinition]]:
        """Load rules from a YAML file.

        Args:
            path: Path to the rules YAML file.

        Returns:
            The rule definitions, or a failure result.

        """
        return self._rules_loader.load(path)

    def load_rules_from_config(self) -> p.Result[Sequence[p.Quality.RuleDefinition]]:
        """Load rules from the configured rules directory.

        Returns:
            The rule definitions, or a failure result.

        """
        settings = FlextQualitySettings.fetch_global()
        rules_path = Path(settings.Quality.rules_dir)
        if not rules_path.exists():
            return r[Sequence[p.Quality.RuleDefinition]].fail(
                f"Rules directory not found: {rules_path}",
            )
        yaml_files = list(rules_path.glob("*.yaml")) + list(rules_path.glob("*.yml"))
        if not yaml_files:
            return r[Sequence[p.Quality.RuleDefinition]].ok([])
        return self._rules_loader.load_multiple(yaml_files)

    def process_stdin_hook(self) -> p.Result[t.JsonMapping]:
        """Process hook input from stdin (for Claude Code hooks).

        Returns:
            The hook execution result, or a failure result.

        """
        stdin_result = u.Quality.read_stdin()
        if stdin_result.failure:
            return r[t.JsonMapping].from_failure(stdin_result)
        parse_result = u.Quality.parse_hook_input(stdin_result.value)
        if parse_result.failure:
            return r[t.JsonMapping].from_failure(parse_result)
        input_data = parse_result.value
        event = str(input_data.get(c.HandlerType.EVENT, ""))
        if not event:
            return r[t.JsonMapping].ok({"continue": True})
        return self.execute_hook(event, input_data)

    @staticmethod
    def validate_configuration() -> p.Result[bool]:
        """Validate the current configuration.

        Threshold invariants are enforced at settings construction time, so a
        constructed settings instance is always valid.

        Returns:
            Successful result when the configuration is valid; a failure result
            otherwise.

        """
        return r[bool].ok(value=True)


quality: FlextQuality
"""The process-wide quality facade singleton; resolved on first read."""


def __getattr__(name: str) -> FlextQuality:
    """Resolve the quality singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "quality":
        return FlextQuality.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextQuality", "quality"]
