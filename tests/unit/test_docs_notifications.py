"""Behavioral tests for ``FlextQualityDocumentationNotifier``.

Exercises real config loading/overriding, real threshold/formatting logic,
and the real HTTP client against a loopback peer and an invalid URL — no mocks, no
patched collaborators.
Email credential preflight is tested without delivery: production opens a
real blocking SMTP socket with no timeout, which is unsafe to exercise in a
sandboxed, possibly network-restricted test run.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import json
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from typing import TYPE_CHECKING, override

from flext_infra import FlextInfraTestRunner

from tests import FlextQualityDocumentationNotifier, config, t, tm

if TYPE_CHECKING:
    from collections.abc import Generator
    from pathlib import Path


class TestsFlextQualityDocumentationNotifier:
    """Contract tests for the documentation notification system."""

    @staticmethod
    @FlextInfraTestRunner.nodes.mark.parametrize("password", [None, ""])
    def test_email_requires_password_before_delivery(
        tmp_path: Path,
        password: str | None,
    ) -> None:
        """Selecting email with absent credentials fails before opening SMTP."""
        declared = "null" if password is None else repr(password)
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            f"channels:\n  email:\n    enabled: true\nemail:\n  password: {declared}\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        with FlextInfraTestRunner.nodes.raises(
            ValueError, match="non-empty SMTP password"
        ):
            notifier.send_notification("title", "message")

    @staticmethod
    def test_packaged_policy_is_the_default() -> None:
        """Without an override the notifier uses ``config.Quality.notifications``."""
        tm.that(
            FlextQualityDocumentationNotifier().config,
            eq=config.Quality.notifications,
        )

    @staticmethod
    def test_missing_override_file_fails_loud(tmp_path: Path) -> None:
        """A declared override file that does not exist fails at construction."""
        with FlextInfraTestRunner.nodes.raises(
            RuntimeError, match="YAML file not found"
        ):
            FlextQualityDocumentationNotifier(str(tmp_path / "absent.yaml"))

    @staticmethod
    def test_yaml_overrides_channel_toggles(tmp_path: Path) -> None:
        """A real YAML config file overrides channel enablement flags."""
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            "enabled: false\n"
            "channels:\n"
            "  console:\n    enabled: false\n"
            "  slack:\n    enabled: true\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        tm.fail(notifier.config.enabled)
        tm.fail(notifier.config.channels.console.enabled)
        tm.ok(notifier.config.channels.slack.enabled)

    @staticmethod
    def test_yaml_overrides_alert_thresholds(tmp_path: Path) -> None:
        """A real YAML config file overrides alert enablement and thresholds."""
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            "alerts:\n"
            "  critical_issues:\n    enabled: false\n    threshold: 9\n"
            "  weekly_report:\n    enabled: false\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        tm.fail(notifier.config.alerts.critical_issues.enabled)
        tm.that(notifier.config.alerts.critical_issues.threshold, eq=9)
        tm.fail(notifier.config.alerts.weekly_report.enabled)

    @staticmethod
    def test_yaml_overrides_slack_and_webhook_sections(tmp_path: Path) -> None:
        """A real YAML config file overrides slack and webhook settings."""
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            "slack:\n"
            "  webhook_url: ''\n"
            "  channel: '#other-channel'\n"
            "  username: CustomBot\n"
            "webhook:\n"
            "  url: ''\n"
            "  timeout: 5\n"
            "  headers:\n    X-Custom: value\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        tm.that(notifier.config.slack.channel, eq="#other-channel")
        tm.that(notifier.config.slack.username, eq="CustomBot")
        tm.that(notifier.config.webhook.timeout, eq=5)
        tm.that(notifier.config.webhook.headers.get("X-Custom"), eq="value")

    @staticmethod
    def test_notify_critical_issues_skips_when_alert_disabled(
        tmp_path: Path,
    ) -> None:
        """A disabled critical-issues alert always reports success without sending."""
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            "alerts:\n  critical_issues:\n    enabled: false\n    threshold: 1\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        tm.ok(notifier.notify_critical_issues({}))

    @staticmethod
    def test_notify_critical_issues_below_threshold_is_noop(
        alerting_policy_file: Path,
    ) -> None:
        """A critical count under threshold reports success without sending."""
        notifier = FlextQualityDocumentationNotifier(str(alerting_policy_file))
        audit_data: t.JsonMapping = {"metrics": {"severity_breakdown": {"critical": 0}}}
        tm.ok(notifier.notify_critical_issues(audit_data))
        tm.that(notifier.results.notifications_sent, eq=0)

    @staticmethod
    def test_notify_critical_issues_at_threshold_sends_console_notification(
        alerting_policy_file: Path,
    ) -> None:
        """Meeting the critical threshold sends through the default console channel."""
        notifier = FlextQualityDocumentationNotifier(str(alerting_policy_file))
        audit_data: t.JsonMapping = {
            "metrics": {
                "severity_breakdown": {"critical": 2, "high": 1},
                "quality_score": 40,
                "total_issues": 3,
            },
            "files_analyzed": 10,
            "issues": [
                {
                    "severity": "critical",
                    "type": "broken_link",
                    "file": "a.md",
                    "description": "bad link",
                },
            ],
        }
        tm.ok(notifier.notify_critical_issues(audit_data))
        tm.that(notifier.results.notifications_sent, eq=1)

    @staticmethod
    def test_notify_quality_drop_skips_when_alert_disabled(
        tmp_path: Path,
    ) -> None:
        """A disabled quality-drop alert always reports success without sending."""
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            "alerts:\n  quality_drop:\n    enabled: false\n    threshold: 10\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        tm.ok(notifier.notify_quality_drop(50.0, 90.0))

    @staticmethod
    def test_notify_quality_drop_below_threshold_is_noop(
        alerting_policy_file: Path,
    ) -> None:
        """A drop smaller than the configured threshold sends nothing."""
        notifier = FlextQualityDocumentationNotifier(str(alerting_policy_file))
        tm.ok(notifier.notify_quality_drop(85.0, 90.0))
        tm.that(notifier.results.notifications_sent, eq=0)

    @staticmethod
    def test_notify_quality_drop_at_threshold_sends_notification(
        alerting_policy_file: Path,
    ) -> None:
        """Meeting the drop threshold sends a real console notification."""
        notifier = FlextQualityDocumentationNotifier(str(alerting_policy_file))
        tm.ok(notifier.notify_quality_drop(50.0, 90.0))
        tm.that(notifier.results.notifications_sent, eq=1)

    @staticmethod
    def test_notify_broken_links_skips_when_alert_disabled(
        tmp_path: Path,
    ) -> None:
        """A disabled broken-links alert always reports success without sending."""
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            "alerts:\n  broken_links:\n    enabled: false\n    threshold: 1\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        tm.ok(notifier.notify_broken_links([{"url": "x"}]))

    @staticmethod
    def test_notify_broken_links_below_threshold_is_noop(
        alerting_policy_file: Path,
    ) -> None:
        """Fewer broken links than the threshold sends nothing."""
        notifier = FlextQualityDocumentationNotifier(str(alerting_policy_file))
        tm.ok(notifier.notify_broken_links([]))
        tm.that(notifier.results.notifications_sent, eq=0)

    @staticmethod
    def test_notify_broken_links_at_threshold_formats_and_sends(
        tmp_path: Path,
    ) -> None:
        """Meeting the broken-links threshold formats and sends a real message."""
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            "alerts:\n  broken_links:\n    enabled: true\n    threshold: 2\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        broken_links: t.JsonList = [
            {"url": "http://a", "file": "a.md", "error": "404"},
            {"url": "http://b", "file": "b.md", "error": "timeout"},
        ]
        tm.ok(notifier.notify_broken_links(broken_links))
        tm.that(notifier.results.notifications_sent, eq=1)

    @staticmethod
    def test_notify_broken_links_handles_more_links_than_the_display_cap(
        alerting_policy_file: Path,
    ) -> None:
        """More broken links than the display cap still sends one notification."""
        notifier = FlextQualityDocumentationNotifier(str(alerting_policy_file))
        many_links: t.JsonList = [{"url": f"http://x{i}"} for i in range(15)]
        tm.ok(notifier.notify_broken_links(many_links))
        tm.that(notifier.results.notifications_sent, eq=1)

    @staticmethod
    def test_notify_weekly_report_skips_when_alert_disabled(
        tmp_path: Path,
    ) -> None:
        """A disabled weekly-report alert always reports success without sending."""
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            "alerts:\n  weekly_report:\n    enabled: false\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        tm.ok(notifier.notify_weekly_report({}))
        tm.that(notifier.results.notifications_sent, eq=0)

    @staticmethod
    def test_notify_weekly_report_enabled_sends_notification(
        alerting_policy_file: Path,
    ) -> None:
        """An enabled weekly-report alert sends a real console notification."""
        notifier = FlextQualityDocumentationNotifier(str(alerting_policy_file))
        tm.ok(notifier.notify_weekly_report({}))
        tm.that(notifier.results.notifications_sent, eq=1)

    @staticmethod
    def test_notify_monthly_report_skips_when_alert_disabled(
        tmp_path: Path,
    ) -> None:
        """A disabled monthly-report alert always reports success without sending."""
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            "alerts:\n  monthly_report:\n    enabled: false\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        tm.ok(notifier.notify_monthly_report({}))
        tm.that(notifier.results.notifications_sent, eq=0)

    @staticmethod
    def test_notify_monthly_report_enabled_sends_notification(
        alerting_policy_file: Path,
    ) -> None:
        """An enabled monthly-report alert sends a real console notification."""
        notifier = FlextQualityDocumentationNotifier(str(alerting_policy_file))
        tm.ok(notifier.notify_monthly_report({}))
        tm.that(notifier.results.notifications_sent, eq=1)


class TestsFlextQualityDocumentationNotifierDelivery:
    """Delivery and CLI-run contract tests for the notification system."""

    @staticmethod
    def test_send_notification_slack_rejects_non_allowlisted_target(
        tmp_path: Path,
    ) -> None:
        """A non-allowlisted slack webhook target fails closed before any request."""
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            "channels:\n  slack:\n    enabled: true\n"
            "slack:\n  webhook_url: ''\n  channel: '#x'\n  username: bot\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        with FlextInfraTestRunner.nodes.raises(
            ValueError, match="webhook target is not allowlisted"
        ):
            notifier.send_notification("title", "message")
        tm.that(notifier.results.notifications_sent, eq=0)

    @staticmethod
    def test_send_notification_webhook_failure_is_recorded(
        tmp_path: Path,
    ) -> None:
        """A real (schemeless) webhook URL fails and is recorded as an error."""
        config_path = tmp_path / "notify.yaml"
        config_path.write_text(
            "channels:\n  webhook:\n    enabled: true\n"
            "webhook:\n  url: ''\n  timeout: 3\n",
            encoding="utf-8",
        )
        notifier = FlextQualityDocumentationNotifier(str(config_path))
        success = notifier.send_notification("title", "message")
        tm.fail(success)
        tm.that(notifier.results.errors[0], has="Webhook notification failed")

    @staticmethod
    @contextmanager
    def _peer(status: int, seen: list[tuple[t.StrMapping, bytes]]) -> Generator[str]:
        """Answer every POST with ``status`` on a loopback port.

        Yields:
            The URL of the peer.

        """

        class Handler(BaseHTTPRequestHandler):
            def do_POST(self) -> None:
                """Record the call; a redirect points back to the same peer."""
                size = int(self.headers.get("Content-Length", "0"))
                seen.append((dict(self.headers.items()), self.rfile.read(size)))
                self.send_response(status)
                self.send_header("Location", "/elsewhere")
                self.send_header("Content-Length", "0")
                self.end_headers()

            @override
            def log_message(self, format: str, *args: t.JsonValue) -> None:
                """Keep the test output quiet."""

        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/hook/private-token"
        finally:
            server.shutdown()
            server.server_close()

    @staticmethod
    @FlextInfraTestRunner.nodes.mark.parametrize(
        ("status", "delivered"), [(204, True), (302, False), (500, False)]
    )
    def test_webhook_delivers_json_once_and_reports_the_status(
        tmp_path: Path, status: int, *, delivered: bool
    ) -> None:
        """Only 2xx counts; a redirect is not followed and the URL is hidden."""
        seen: list[tuple[t.StrMapping, bytes]] = []
        with TestsFlextQualityDocumentationNotifierDelivery._peer(status, seen) as url:
            config_path = tmp_path / "notify.yaml"
            config_path.write_text(
                "channels:\n  webhook:\n    enabled: true\n"
                f"webhook:\n  url: {url}\n  timeout: 3\n"
                "  headers:\n    X-Custom: value\n",
                encoding="utf-8",
            )
            notifier = FlextQualityDocumentationNotifier(str(config_path))
            tm.that(notifier.send_notification("title", "message"), eq=delivered)
        tm.that(len(seen), eq=1)
        headers, body = seen[0]
        lowered = {key.lower(): value for key, value in headers.items()}
        tm.that(lowered["x-custom"], eq="value")
        tm.that(lowered["content-type"], eq="application/json")
        tm.that(json.loads(body)["title"], eq="title")
        expected = [] if delivered else [f"Webhook notification failed: HTTP {status}"]
        tm.that(list(notifier.results.errors), eq=expected)

    @staticmethod
    def test_run_execute_sends_a_test_notification(alerting_policy_file: Path) -> None:
        """``Run.execute()`` with ``test=True`` sends a real test notification."""
        command = FlextQualityDocumentationNotifier.Run(
            settings_path=str(alerting_policy_file),
            test=True,
        )
        result = command.execute()
        tm.ok(result.success)
        tm.ok(result.value)

    @staticmethod
    def test_run_execute_processes_audit_data_file(
        tmp_path: Path,
        alerting_policy_file: Path,
    ) -> None:
        """``Run.execute()`` reads a real audit-data JSON file and notifies."""
        audit_path = tmp_path / "audit.json"
        audit_path.write_text(
            '{"metrics": {"severity_breakdown": {"critical": 0}}, '
            '"issues": [{"type": "broken_link"}]}',
            encoding="utf-8",
        )
        command = FlextQualityDocumentationNotifier.Run(
            settings_path=str(alerting_policy_file),
            audit_data=str(audit_path),
        )
        result = command.execute()
        tm.ok(result.success)

    @staticmethod
    def test_run_execute_fails_for_missing_audit_data_file(
        tmp_path: Path,
        alerting_policy_file: Path,
    ) -> None:
        """``Run.execute()`` reports a failure for an unreadable audit-data path."""
        command = FlextQualityDocumentationNotifier.Run(
            settings_path=str(alerting_policy_file),
            audit_data=str(tmp_path / "missing.json"),
        )
        result = command.execute()
        tm.ok(result.failure)

    @staticmethod
    def test_run_execute_processes_weekly_report_file(
        tmp_path: Path,
        alerting_policy_file: Path,
    ) -> None:
        """``Run.execute()`` reads a real weekly-report JSON file and notifies."""
        report_path = tmp_path / "weekly.json"
        report_path.write_text("{}", encoding="utf-8")
        command = FlextQualityDocumentationNotifier.Run(
            settings_path=str(alerting_policy_file),
            weekly_report=str(report_path),
        )
        result = command.execute()
        tm.ok(result.success)

    @staticmethod
    def test_run_execute_processes_monthly_report_file(
        tmp_path: Path,
        alerting_policy_file: Path,
    ) -> None:
        """``Run.execute()`` reads a real monthly-report JSON file and notifies."""
        report_path = tmp_path / "monthly.json"
        report_path.write_text("{}", encoding="utf-8")
        command = FlextQualityDocumentationNotifier.Run(
            settings_path=str(alerting_policy_file),
            monthly_report=str(report_path),
        )
        result = command.execute()
        tm.ok(result.success)

    @staticmethod
    def test_run_execute_fails_when_no_action_selected(
        alerting_policy_file: Path,
    ) -> None:
        """``Run.execute()`` fails when no action flag is provided."""
        command = FlextQualityDocumentationNotifier.Run(
            settings_path=str(alerting_policy_file),
        )
        result = command.execute()
        tm.ok(result.failure)
        tm.that(result.error or "", has="No action selected")
