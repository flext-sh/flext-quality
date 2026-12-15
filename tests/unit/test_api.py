"""Behavioral tests for the FlextQuality public API facade.

Every test exercises the observable public contract of ``FlextQuality`` and its
shared ``quality`` alias: the ``r[T]`` outcome of fallible operations, returned
values, and public configuration state. No private attributes, internal
collaborators, or implementation details are touched.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import io
import sys
import tempfile
from collections.abc import Iterator
from pathlib import Path

import flext_infra

from flext_quality import FlextQuality, FlextQualitySettings
from tests import c, m, p, quality, t, tm, u


class TestsFlextQualityApi:
    """Behavioral contract for the FlextQuality facade."""

    pytestmark = flext_infra.FlextInfraTestRunner.nodes.mark.usefixtures(
        "_restore_settings"
    )

    @flext_infra.FlextInfraTestRunner.nodes.fixture
    @staticmethod
    def _restore_settings() -> Iterator[None]:
        """Snapshot and restore shared settings mutated by behavioral tests."""
        settings = FlextQualitySettings.fetch_global()
        rules_dir = settings.Quality.rules_dir
        max_function_length = settings.Quality.max_function_length
        max_class_length = settings.Quality.max_class_length
        yield
        settings.Quality.rules_dir = rules_dir
        settings.Quality.max_function_length = max_function_length
        settings.Quality.max_class_length = max_class_length

    # -- construction / status -------------------------------------------

    @staticmethod
    def test_facade_constructs_without_arguments() -> None:
        """FlextQuality() instantiates and reports a successful status."""
        result = FlextQuality().fetch_status()
        tm.ok(result.success)
        tm.that(result.value, has="name")

    @staticmethod
    def test_quality_alias_is_a_ready_facade() -> None:
        """The shared ``quality`` alias exposes the same status contract."""
        result = quality.fetch_status()
        tm.ok(result.success)
        tm.that(result.value, has="name")

    @staticmethod
    def test_fetch_status_exposes_full_snapshot_contract() -> None:
        """fetch_status returns a mapping with the promised public keys."""
        status = FlextQuality().fetch_status().value
        tm.that(status, is_=dict)
        tm.that(status, has="name")
        tm.that(status, has="version")
        tm.that(status, has="settings")
        tm.that(status, has="hooks_registered")

    @staticmethod
    def test_fetch_status_is_idempotent() -> None:
        """Repeated status snapshots report the same name and version."""
        service = FlextQuality()
        first = service.fetch_status().value
        second = service.fetch_status().value
        tm.that(first["name"], eq=second["name"])
        tm.that(first["version"], eq=second["version"])

    @staticmethod
    def test_execute_delegates_to_status() -> None:
        """The default execute() operation yields the status snapshot."""
        result = FlextQuality().execute()
        tm.ok(result.success)
        tm.that(result.value, has="name")

    # -- configuration validation ----------------------------------------

    @staticmethod
    def test_validate_configuration_succeeds_with_defaults() -> None:
        """Default thresholds validate successfully to True."""
        result = FlextQuality().validate_configuration()
        tm.ok(result.success)
        tm.ok(result.value)

    @staticmethod
    def test_validate_configuration_fails_when_function_exceeds_class_limit() -> None:
        """max_function_length greater than max_class_length is rejected.

        The invariant is enforced at settings construction time (ADR-005), so
        an invalid threshold pair must raise ValidationError on the public
        settings model instead of passing through ``validate_configuration``.
        """
        with flext_infra.FlextInfraTestRunner.nodes.raises(
            m.ValidationError, match="max_function_length"
        ):
            FlextQualitySettings.model_validate({
                "Quality": {"max_function_length": 500, "max_class_length": 100},
            })

    # -- rule loading -----------------------------------------------------

    @staticmethod
    def test_load_rules_parses_definitions_from_yaml_file() -> None:
        """load_rules returns the rule definitions declared in a YAML file."""
        rules_yaml = (
            "\nrules:\n  - name: test-rule\n    type: warning\n"
            '    description: Test rule\n    pattern: "test"\n    enabled: true\n'
        )
        with tempfile.NamedTemporaryFile(
            encoding="utf-8",
            mode="w",
            suffix=".yaml",
            delete=False,
        ) as handle:
            handle.write(rules_yaml)
            rules_path = Path(handle.name)
        try:
            result = FlextQuality().load_rules(rules_path)
            tm.ok(result.success)
            tm.that(len(result.value), eq=1)
            tm.that(result.value[0].name, eq="test-rule")
        finally:
            rules_path.unlink()

    @staticmethod
    def test_load_rules_fails_for_missing_file() -> None:
        """load_rules reports a not-found failure for a nonexistent path."""
        result = FlextQuality().load_rules(Path("/nonexistent/rules.yaml"))
        tm.ok(result.failure)
        tm.that((result.error or "").lower(), has="not found")

    @staticmethod
    def test_load_rules_from_config_returns_empty_for_empty_directory() -> None:
        """A configured but empty rules directory yields an empty rule list."""
        service = FlextQuality()
        with tempfile.TemporaryDirectory() as tmpdir:
            FlextQualitySettings.fetch_global().Quality.rules_dir = tmpdir
            result = service.load_rules_from_config()
        tm.ok(result.success)
        tm.that(len(result.value), eq=0)

    @staticmethod
    def test_load_rules_from_config_loads_every_yaml_and_yml_file() -> None:
        """load_rules_from_config aggregates rules across .yaml and .yml files."""
        service = FlextQuality()
        with tempfile.TemporaryDirectory() as tmpdir:
            rules_dir = Path(tmpdir)
            (rules_dir / "rules1.yaml").write_text(
                "\nrules:\n  - name: rule-one\n    type: warning\n"
                '    description: First rule\n    pattern: "one"\n    enabled: true\n',
            )
            (rules_dir / "rules2.yml").write_text(
                "\nrules:\n  - name: rule-two\n    type: blocking\n"
                '    description: Second rule\n    pattern: "two"\n    enabled: true\n',
            )
            FlextQualitySettings.fetch_global().Quality.rules_dir = str(rules_dir)
            result = service.load_rules_from_config()
        tm.ok(result.success)
        tm.that(len(result.value), eq=2)

    @staticmethod
    def test_load_rules_from_config_fails_for_missing_directory() -> None:
        """A configured rules directory that does not exist yields a failure."""
        service = FlextQuality()
        FlextQualitySettings.fetch_global().Quality.rules_dir = "/nonexistent/rules/dir"
        result = service.load_rules_from_config()
        tm.ok(result.failure)


class TestsFlextQualityApiHooks:
    """Behavioral contract for FlextQuality hook integration points."""

    # -- hook output formatting ------------------------------------------

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.parametrize(
        ("continue_exec", "expected"),
        [(True, '"continue":true'), (False, '"continue":false')],
    )
    def test_format_hook_output_encodes_continue_flag(
        *,
        continue_exec: bool,
        expected: str,
    ) -> None:
        """The continue flag is serialized into the JSON output string."""
        output = FlextQuality().format_hook_output(continue_exec=continue_exec).value
        tm.that(output, is_=str)
        tm.that(output, has=expected)

    @staticmethod
    def test_format_hook_output_includes_message() -> None:
        """A provided message is embedded in the formatted output."""
        output = (
            FlextQuality()
            .format_hook_output(continue_exec=True, message="Test message")
            .value
        )
        tm.that(output, has='"continue":true')
        tm.that(output, has="Test message")

    @staticmethod
    def test_format_hook_output_includes_blocked_reason() -> None:
        """A blocked reason is emitted with continue disabled."""
        output = (
            FlextQuality()
            .format_hook_output(
                continue_exec=False,
                blocked_reason="Blocked for testing",
            )
            .value
        )
        tm.that(output, has='"continue":false')
        tm.that(output, has="Blocked for testing")

    @staticmethod
    def test_fetch_hook_config_json_returns_empty_object() -> None:
        """With no hooks configured the config JSON is an empty object."""
        result = FlextQuality().fetch_hook_config_json()
        tm.ok(result.success)
        tm.that(result.value, is_=str)
        tm.that(result.value, eq="{}")

    # -- hook execution ---------------------------------------------------

    @staticmethod
    def test_execute_hook_succeeds_for_known_event() -> None:
        """A known event with no registered hooks continues execution."""
        result = FlextQuality().execute_hook("PreToolUse", {"tool_name": "Edit"})
        tm.ok(result.success)
        tm.that(result.value.get("continue"), eq=True)

    @staticmethod
    def test_execute_hook_fails_for_unknown_event() -> None:
        """An unknown event name yields a failure describing the problem."""
        result = FlextQuality().execute_hook("UnknownEvent", {})
        tm.ok(result.failure)
        tm.that(result.error or "", has="Unknown event: UnknownEvent")

    # -- stdin hook processing (external boundary: sys.stdin) ------------

    @staticmethod
    def _run_with_stdin(payload: str) -> p.Result[t.JsonMapping]:
        service = FlextQuality()
        original_stdin = sys.stdin
        sys.stdin = io.StringIO(payload)
        try:
            return service.process_stdin_hook()
        finally:
            sys.stdin = original_stdin

    def test_process_stdin_hook_executes_known_event(self) -> None:
        """A well-formed known event on stdin is executed successfully."""
        result = self._run_with_stdin(
            u
            .json_mapping_adapter()
            .dump_json({
                c.HandlerType.EVENT: c.Quality.HookEvent.PRE_TOOL_USE.value,
                "tool_name": "Edit",
            })
            .decode(c.DEFAULT_ENCODING),
        )
        _ = tm.ok(result)
        tm.that(result.value.get("continue"), eq=True)

    def test_process_stdin_hook_continues_when_event_absent(self) -> None:
        """Input without an event continues execution by default."""
        result = self._run_with_stdin('{"tool_name": "Edit"}')
        tm.ok(result.success)
        tm.that(result.value.get("continue"), eq=True)

    def test_process_stdin_hook_fails_on_invalid_json(self) -> None:
        """Malformed JSON on stdin produces a parse/invalid failure."""
        result = self._run_with_stdin("not valid json")
        tm.ok(result.failure)
        error = (result.error or "").lower()
        tm.ok("parse" in error or "invalid" in error)

    def test_process_stdin_hook_fails_for_unknown_event(self) -> None:
        """An unknown event supplied via stdin fails with a clear error."""
        result = self._run_with_stdin(
            u
            .json_mapping_adapter()
            .dump_json({c.HandlerType.EVENT: "UnknownEvent"})
            .decode(c.DEFAULT_ENCODING),
        )
        tm.ok(result.failure)
        tm.that(result.error or "", has="Unknown event")
