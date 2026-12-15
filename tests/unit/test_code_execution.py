"""Behavioral tests for ``FlextQualityCodeExecutionBridge``.

Exercises command-building and request-creation against real files on
``tmp_path`` — no mocks, no patched collaborators, and no real subprocess
execution (this bridge only builds command sequences).

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import flext_infra

from flext_quality.integrations import FlextQualityCodeExecutionBridge
from tests import tm

if TYPE_CHECKING:
    from pathlib import Path


class TestsFlextQualityCodeExecutionBridge:
    """Contract tests for the code execution command-building bridge."""

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.parametrize(
        "target_name", ("quality target", "quality target.py")
    )
    def test_build_typecheck_command_preserves_pyrefly_json_contract(
        tmp_path: Path,
        target_name: str,
    ) -> None:
        """The Pyrefly command preserves the target and JSON diagnostic contract."""
        target_path = tmp_path / target_name
        bridge = FlextQualityCodeExecutionBridge()
        result = bridge.build_typecheck_command(target_path)
        tm.ok(result.success)
        tm.that(
            result.value,
            eq=[
                "pyrefly",
                "check",
                str(target_path.resolve()),
                "--output-format",
                "json",
                "--min-severity",
                "warn",
                "--summary=none",
            ],
        )

    @staticmethod
    def test_build_python_command_fails_for_missing_script(
        tmp_path: Path,
    ) -> None:
        """Building a Python command for a nonexistent script fails."""
        bridge = FlextQualityCodeExecutionBridge()
        result = bridge.build_python_command(tmp_path / "missing.py")
        tm.ok(result.failure)

    @staticmethod
    def test_build_python_command_succeeds_for_real_script(
        tmp_path: Path,
    ) -> None:
        """Building a Python command for a real script includes its path."""
        script = tmp_path / "script.py"
        script.write_text("print('hi')\n", encoding="utf-8")
        bridge = FlextQualityCodeExecutionBridge()
        result = bridge.build_python_command(script)
        tm.ok(result.success)
        tm.that(result.value, eq=["python", str(script)])

    @staticmethod
    def test_build_python_command_appends_extra_args(tmp_path: Path) -> None:
        """Extra positional args are appended after the script path."""
        script = tmp_path / "script.py"
        script.write_text("print('hi')\n", encoding="utf-8")
        bridge = FlextQualityCodeExecutionBridge()
        result = bridge.build_python_command(script, args=["--flag", "value"])
        tm.that(result.value, eq=["python", str(script), "--flag", "value"])

    @staticmethod
    def test_build_ruff_command_defaults_to_json_output(tmp_path: Path) -> None:
        """The ruff command defaults to JSON output without a fix flag."""
        bridge = FlextQualityCodeExecutionBridge()
        result = bridge.build_ruff_command(tmp_path)
        tm.ok(result.success)
        tm.that(
            result.value,
            eq=["ruff", "check", str(tmp_path), "--output-format=json"],
        )

    @staticmethod
    def test_build_ruff_command_honors_fix_and_output_format(
        tmp_path: Path,
    ) -> None:
        """An explicit fix flag and output format are reflected in the command."""
        bridge = FlextQualityCodeExecutionBridge()
        result = bridge.build_ruff_command(tmp_path, fix=True, output_format="text")
        tm.that(result.value[-1], eq="--fix")
        tm.that(result.value, has="--output-format=text")

    @staticmethod
    def test_build_typescript_command_fails_for_missing_script(
        tmp_path: Path,
    ) -> None:
        """Building a TypeScript command for a nonexistent script fails."""
        bridge = FlextQualityCodeExecutionBridge()
        result = bridge.build_typescript_command(tmp_path / "missing.ts")
        tm.ok(result.failure)

    @staticmethod
    def test_build_typescript_command_succeeds_for_real_script(
        tmp_path: Path,
    ) -> None:
        """Building a TypeScript command for a real script uses ``npx tsx``."""
        script = tmp_path / "script.ts"
        script.write_text("console.log('hi');\n", encoding="utf-8")
        bridge = FlextQualityCodeExecutionBridge()
        result = bridge.build_typescript_command(script, args=["--verbose"])
        tm.that(result.value, eq=["npx", "tsx", str(script), "--verbose"])

    @staticmethod
    def test_create_execution_request_fails_for_unknown_runtime(
        tmp_path: Path,
    ) -> None:
        """An unrecognized runtime name is rejected before request construction."""
        bridge = FlextQualityCodeExecutionBridge()
        result = bridge.create_execution_request(tmp_path / "x.py", "cobol")
        tm.ok(result.failure)
        tm.that(result.error or "", has="Unknown runtime")

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.parametrize(
        "runtime", ("python", "typescript", "ruff", "pyrefly")
    )
    def test_create_execution_request_succeeds_for_known_runtime(
        tmp_path: Path,
        runtime: str,
    ) -> None:
        """A supported runtime yields a fully populated execution request."""
        bridge = FlextQualityCodeExecutionBridge(timeout_ms=5000)
        result = bridge.create_execution_request(
            tmp_path / "x.py",
            runtime,
            args=["--fast"],
        )
        tm.ok(result.success)
        tm.that(result.value.runtime, eq=runtime)
        tm.that(result.value.timeout_ms, eq=5000)
        tm.that(list(result.value.args), eq=["--fast"])

    @staticmethod
    def test_health_check_reports_working_dir_and_supported_runtimes(
        tmp_path: Path,
    ) -> None:
        """Health check reports the configured working directory and runtimes."""
        bridge = FlextQualityCodeExecutionBridge(working_dir=tmp_path)
        result = bridge.health_check()
        tm.ok(result.success)
        tm.that(result.value.get("working_dir"), eq=str(tmp_path))
        tm.that(result.value.get("available"), eq=True)
        tm.that(result.value.get("supported_runtimes"), has="ruff")
        tm.that(result.value.get("supported_runtimes"), has="pyrefly")

    @staticmethod
    def test_health_check_defaults_working_dir_to_cwd() -> None:
        """Omitting ``working_dir`` defaults the bridge to the current directory."""
        bridge = FlextQualityCodeExecutionBridge()
        result = bridge.health_check()
        tm.that(result.value.get("working_dir"), is_=str)
