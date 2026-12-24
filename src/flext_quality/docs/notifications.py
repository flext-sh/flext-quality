"""FLEXT Quality Documentation Notification System.

Automated notification system for documentation quality alerts,
reports, and maintenance updates. Supports multiple notification channels
including email, Slack, webhooks, and project management tools.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import ipaddress
import smtplib
import socket
from collections.abc import Callable, Mapping, MutableSequence, Sequence
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path
from typing import Annotated, Final, override
from urllib.parse import urlparse

from flext_api import FlextApi, settings as api_settings
from flext_cli import cli

from flext_quality import c, config, m, p, r, s, t, u


class FlextQualityDocumentationNotifier:
    """Automated notification system for documentation quality alerts."""

    _WEBHOOK_SECURE_SCHEMES: Final[frozenset[str]] = frozenset({"https"})
    _SLACK_WEBHOOK_HOSTS: Final[frozenset[str]] = frozenset({"hooks.slack.com"})

    @staticmethod
    def _validate_outbound_webhook(url: str, allowed_hosts: frozenset[str]) -> None:
        """Fail closed unless the webhook is an allowlisted public HTTPS host.

        Resolves the host and rejects any non-global address so a forged target
        cannot redirect a server-side request at internal, loopback, or
        link-local services.

        Raises:
            ValueError: If webhook target is not allowlisted; or if webhook host
                resolves to a non-public address.

        """
        parsed = urlparse(url)
        host = parsed.hostname or ""
        if (
            parsed.scheme
            not in FlextQualityDocumentationNotifier._WEBHOOK_SECURE_SCHEMES
            or host not in allowed_hosts
        ):
            msg = f"webhook target is not allowlisted: {host or 'no host'}"
            raise ValueError(msg)
        for *_, sockaddr in socket.getaddrinfo(host, 443):
            address = ipaddress.ip_address(sockaddr[0])
            if not address.is_global:
                msg = f"webhook host resolves to a non-public address: {host}"
                raise ValueError(msg)

    def __init__(self, config_path: str | None = None) -> None:
        """Bind the notifier to the packaged notification policy.

        Args:
            config_path: Optional YAML file whose keys override
                ``config.Quality.notifications``; when given it must exist.

        """
        policy = config.Quality.notifications
        if config_path is not None:
            overrides = u.Cli.yaml_load_mapping(Path(config_path))
            merged = u.merge_mappings(
                policy.model_dump(mode="json"), overrides
            ).unwrap()
            policy = policy.model_validate(merged)
        self.config = policy
        self.results: p.Quality.NotifierResults = m.Quality.NotifierResults(
            timestamp=u.now().isoformat(),
        )

    def notify_critical_issues(self, audit_data: t.JsonMapping) -> bool:
        """Send notification for critical documentation issues.

        Args:
            audit_data: Audit payload whose critical issues are reported.

        Returns:
            The resulting ``bool``.

        """
        if not self.config.alerts.critical_issues.enabled:
            return True

        metrics_val = audit_data.get("metrics")
        metrics: t.JsonMapping = (
            u.Quality.RELAXED_CONTAINER_MAPPING_ADAPTER.validate_python(metrics_val)
            if isinstance(metrics_val, Mapping)
            else {}
        )
        severity_val = metrics.get("severity_breakdown")
        severity = (
            u.Quality.RELAXED_CONTAINER_MAPPING_ADAPTER.validate_python(severity_val)
            if isinstance(severity_val, Mapping)
            else {}
        )
        severity_breakdown: t.MutableIntMapping = {}
        for key_name in ("critical", "high", "medium", "low"):
            kv = severity.get(key_name, 0)
            severity_breakdown[key_name] = kv if isinstance(kv, int) else 0
        critical_count: int = severity_breakdown.get("critical", 0)
        threshold = self.config.alerts.critical_issues.threshold

        if critical_count >= threshold:
            title = f"🚨 CRITICAL: {critical_count} Critical Documentation Issues Found"
            message = self._format_critical_issues_message(audit_data)
            return self.send_notification(
                title,
                message,
                c.Quality.NotificationPriority.CRITICAL.value,
            )

        return True

    def notify_quality_drop(self, current_score: float, previous_score: float) -> bool:
        """Send notification for significant quality score drops.

        Args:
            current_score: Latest documentation quality score.
            previous_score: Score of the previous audit run.

        Returns:
            The resulting ``bool``.

        """
        if not self.config.alerts.quality_drop.enabled:
            return True

        threshold = self.config.alerts.quality_drop.threshold
        drop = previous_score - current_score

        if drop >= threshold:
            title = f"📉 Quality Alert: Score dropped by {drop:.1f} points"
            message = f"""
Quality Score Drop Detected
• Current Score: {current_score:.1f}/100
• Previous Score: {previous_score:.1f}/100
• Drop Amount: {drop:.1f} points
• Threshold: {threshold} points

This represents a significant degradation in documentation quality.
Please review recent changes and address any identified issues.
            """.strip()
            return self.send_notification(
                title,
                message,
                c.Quality.NotificationPriority.WARNING.value,
            )

        return True

    def notify_broken_links(self, broken_links: t.JsonList) -> bool:
        """Send notification for broken links.

        Args:
            broken_links: Broken link entries collected by the audit.

        Returns:
            The resulting ``bool``.

        """
        if not self.config.alerts.broken_links.enabled:
            return True

        threshold = self.config.alerts.broken_links.threshold

        if len(broken_links) >= threshold:
            title = f"🔗 Link Alert: {len(broken_links)} Broken Links Detected"
            message = self._format_broken_links_message(broken_links)
            return self.send_notification(
                title,
                message,
                c.Quality.NotificationPriority.WARNING.value,
            )

        return True

    def notify_weekly_report(self, report_data: t.JsonMapping) -> bool:
        """Send weekly quality report notification.

        Args:
            report_data: Report payload summarized in the notification.

        Returns:
            The resulting ``bool``.

        """
        if not self.config.alerts.weekly_report.enabled:
            return True

        title = "📊 Weekly Documentation Quality Report"
        message = self._format_weekly_report_message(report_data)
        return self.send_notification(
            title,
            message,
            c.Quality.NotificationPriority.INFO.value,
        )

    def notify_monthly_report(self, report_data: t.JsonMapping) -> bool:
        """Send monthly comprehensive report notification.

        Args:
            report_data: Report payload summarized in the notification.

        Returns:
            The resulting ``bool``.

        """
        if not self.config.alerts.monthly_report.enabled:
            return True

        title = "📈 Monthly Documentation Quality Report"
        message = self._format_monthly_report_message(report_data)
        return self.send_notification(
            title,
            message,
            c.Quality.NotificationPriority.INFO.value,
        )

    def send_notification(
        self,
        title: str,
        message: str,
        priority: str = c.Quality.NotificationPriority.INFO.value,
    ) -> bool:
        """Send notification through all enabled channels.

        Args:
            title: Notification title.
            message: Notification body text.
            priority: Notification priority level.

        Returns:
            The resulting ``bool``.

        """
        success = True

        # Console notification (always enabled)
        if self.config.channels.console.enabled:
            self._send_console_notification()

        # Email notification
        if self.config.channels.email.enabled:
            try:
                self._send_email_notification(title, message, priority)
            except (smtplib.SMTPException, ConnectionError, OSError) as e:
                self.results.errors.append(f"Email notification failed: {e}")
                success = False

        # Slack notification
        if self.config.channels.slack.enabled:
            sent = self._send_slack_notification(title, message, priority)
            if sent.failure:
                self.results.errors.append(f"Slack notification failed: {sent.error}")
                success = False

        # Webhook notification
        if self.config.channels.webhook.enabled:
            sent = self._send_webhook_notification(title, message, priority)
            if sent.failure:
                self.results.errors.append(f"Webhook notification failed: {sent.error}")
                success = False

        if success:
            self.results.notifications_sent += 1

        return success

    def _send_console_notification(self) -> None:
        """Send notification to console."""
        # For now, console notifications are disabled to avoid T201 violations
        # In the future, this could be implemented with proper logging

    def _send_email_notification(self, title: str, message: str, priority: str) -> None:
        """Send notification via email.

        Raises:
            ValueError: If Email notification requires a non-empty SMTP password.

        """
        email_config = self.config.email
        password = email_config.password
        if not password:
            error_message = "Email notification requires a non-empty SMTP password"
            raise ValueError(error_message)

        msg = MIMEMultipart()
        msg["From"] = email_config.from_address
        msg["To"] = ", ".join(x for x in (email_config.to_addresses or []))
        msg["Subject"] = f"[{priority.upper()}] {title}"

        body = f"""
FLEXT Quality Documentation Alert

{title}

{message}

---
This is an automated notification from the FLEXT Quality Documentation
Maintenance System.
Timestamp: {u.now().isoformat()}
        """.strip()

        msg.attach(MIMEText(body, "plain"))

        server = smtplib.SMTP(email_config.smtp_server, email_config.smtp_port)
        server.starttls()
        server.login(email_config.username, password)
        text = msg.as_string()
        server.sendmail(
            email_config.from_address,
            list(email_config.to_addresses or []),
            text,
        )
        server.quit()

    @staticmethod
    def _post_json(
        url: str,
        payload: t.JsonDict,
        headers: t.StrMapping,
        timeout: float,
    ) -> p.Result[bool]:
        """Deliver one JSON payload; anything but a 2xx answer is a failure.

        A redirect is not followed, so the payload never leaves the declared target.

        Returns:
            The resulting ``p.Result[bool]``.

        """
        return (
            FlextApi(runtime_settings=api_settings.clone(Api={"base_url": ""}))
            .post(
                url,
                data=payload,
                headers={**headers, "Content-Type": "application/json"},
                request_kwargs={"timeout": timeout},
            )
            .flat_map(
                lambda response: (
                    r[bool].ok(value=True)
                    if response.success
                    else r[bool].fail(f"HTTP {response.status_code}")
                )
            )
        )

    def _send_slack_notification(
        self, title: str, message: str, priority: str
    ) -> p.Result[bool]:
        """Send notification to Slack.

        Returns:
            The resulting ``p.Result[bool]``.

        """
        slack_config = self.config.slack

        color = {
            c.Quality.NotificationPriority.CRITICAL.value: "danger",
            c.Quality.NotificationPriority.WARNING.value: "warning",
            c.Quality.NotificationPriority.INFO.value: "good",
        }.get(priority, "good")

        payload: t.JsonDict = {
            "channel": slack_config.channel,
            "username": slack_config.username,
            "attachments": [
                {
                    "color": color,
                    "title": title,
                    "text": message,
                    "footer": "FLEXT Quality Documentation System",
                    "ts": u.now().timestamp(),
                },
            ],
        }

        try:
            self._validate_outbound_webhook(
                slack_config.webhook_url, self._SLACK_WEBHOOK_HOSTS
            )
        except OSError as exc:
            return r[bool].fail(f"cannot resolve the webhook host: {exc}")
        return self._post_json(slack_config.webhook_url, payload, {}, 10)

    def _send_webhook_notification(
        self,
        title: str,
        message: str,
        priority: str,
    ) -> p.Result[bool]:
        """Send notification via webhook.

        Returns:
            The resulting ``p.Result[bool]``.

        """
        webhook_config = self.config.webhook

        payload: t.JsonDict = {
            "title": title,
            "message": message,
            "priority": priority,
            "timestamp": u.now().isoformat(),
            "source": "FLEXT Quality Documentation System",
        }

        return self._post_json(
            webhook_config.url, payload, webhook_config.headers, webhook_config.timeout
        )

    @staticmethod
    def _relaxed_mapping(value: t.JsonValue) -> t.JsonMapping:
        """Coerce an untrusted JSON value into a relaxed JSON mapping.

        Returns:
            The resulting ``t.JsonMapping``.

        """
        if isinstance(value, Mapping):
            return u.Quality.RELAXED_CONTAINER_MAPPING_ADAPTER.validate_python(value)
        return {}

    @staticmethod
    def _severity_breakdown(severity: t.JsonMapping) -> t.MutableIntMapping:
        """Normalize the severity breakdown counts from audit metrics.

        Returns:
            The resulting ``t.MutableIntMapping``.

        """
        breakdown: t.MutableIntMapping = {}
        for key_name in ("critical", "high", "medium", "low"):
            kv = severity.get(key_name, 0)
            breakdown[key_name] = kv if isinstance(kv, int) else 0
        return breakdown

    @staticmethod
    def _critical_issue_sample(
        issues_val: t.JsonValue,
    ) -> MutableSequence[t.JsonMapping]:
        """Collect up to five critical issues from the raw audit issues list.

        Returns:
            The resulting ``MutableSequence[t.JsonMapping]``.

        """
        critical_issues: MutableSequence[t.JsonMapping] = []
        if not isinstance(issues_val, list):
            return critical_issues
        issues_seq: Sequence[t.JsonMapping] = (
            u.Quality.RELAXED_CONTAINER_MAPPING_SEQUENCE_ADAPTER.validate_python(
                issues_val,
            )
        )
        for i_m in issues_seq:
            sev = i_m.get("severity")
            if sev == c.Quality.NotificationPriority.CRITICAL.value:
                critical_issues.append(i_m)
                if (
                    len(
                        critical_issues,
                    )
                    >= c.Quality.THRESHOLD_MAX_CRITICAL_ISSUES_TO_SHOW
                ):
                    break
        return critical_issues

    @staticmethod
    def _int_of(value: t.JsonValue) -> int:
        """Coerce an untrusted JSON value into a non-negative int (default 0).

        Returns:
            The resulting ``int``.

        """
        return value if isinstance(value, int) else 0

    @staticmethod
    def _format_critical_issues_message(audit_data: t.JsonMapping) -> str:
        """Format message for critical issues notification.

        Returns:
            The resulting ``str``.

        """
        metrics = FlextQualityDocumentationNotifier._relaxed_mapping(
            audit_data.get("metrics"),
        )
        severity = FlextQualityDocumentationNotifier._relaxed_mapping(
            metrics.get("severity_breakdown"),
        )
        severity_breakdown = FlextQualityDocumentationNotifier._severity_breakdown(
            severity,
        )
        critical_issues = FlextQualityDocumentationNotifier._critical_issue_sample(
            audit_data.get("issues"),
        )
        quality_score: int = FlextQualityDocumentationNotifier._int_of(
            metrics.get("quality_score", 0),
        )
        files_analyzed: int = FlextQualityDocumentationNotifier._int_of(
            audit_data.get("files_analyzed", 0),
        )
        total_issues: int = FlextQualityDocumentationNotifier._int_of(
            metrics.get("total_issues", 0),
        )

        message = f"""
CRITICAL DOCUMENTATION ISSUES DETECTED

Quality Score: {quality_score}/100
Files Analyzed: {files_analyzed}
Total Issues: {total_issues}

Severity Breakdown:
\u2022 Critical: {severity_breakdown.get("critical", 0)}
\u2022 High: {severity_breakdown.get("high", 0)}
\u2022 Medium: {severity_breakdown.get("medium", 0)}
\u2022 Low: {severity_breakdown.get("low", 0)}

Top Critical Issues:
"""

        for i, issue in enumerate(critical_issues, 1):
            type_v = issue.get("type", "unknown")
            file_v = issue.get("file", "unknown")
            desc_v = issue.get("description", "No description")
            message += f"{i}. {str(type_v).replace('_', ' ').title()}\n"
            message += f"   File: {file_v}\n"
            message += f"   Description: {desc_v}\n\n"

        message += (
            "\nIMMEDIATE ACTION REQUIRED: Please review and fix critical issues "
            "immediately."
        )

        return message.strip()

    @staticmethod
    def _format_broken_links_message(broken_links: t.JsonList) -> str:
        """Format message for broken links notification.

        Returns:
            The resulting ``str``.

        """
        message = f"""
BROKEN LINKS DETECTED

Found {len(broken_links)} broken links that need attention:

"""

        for i, link in enumerate(
            broken_links[: c.Quality.THRESHOLD_MAX_BROKEN_LINKS_TO_SHOW],
            1,
        ):  # Show first MAX_BROKEN_LINKS
            if isinstance(link, Mapping):
                url_v = link.get("url", "unknown")
                file_v = link.get("file", "unknown")
                err_v = link.get("error", "Unknown error")
            else:
                url_v, file_v, err_v = "unknown", "unknown", "Unknown error"
            message += f"{i}. {url_v}\n"
            message += f"   File: {file_v}\n"
            message += f"   Error: {err_v}\n\n"

        if len(broken_links) > c.Quality.THRESHOLD_MAX_BROKEN_LINKS_TO_SHOW:
            remaining_links = (
                len(broken_links) - c.Quality.THRESHOLD_MAX_BROKEN_LINKS_TO_SHOW
            )
            message += f"... and {remaining_links} more broken links.\n\n"

        message += (
            "Please update or fix these broken links to maintain documentation quality."
        )

        return message.strip()

    @staticmethod
    def _format_weekly_report_message(report_data: t.JsonMapping) -> str:
        """Format message for weekly report notification.

        Returns:
            The resulting ``str``.

        """
        return (
            "Weekly documentation quality report is now available. Check the reports "
            "dashboard for detailed metrics and trends. "
            f"Summary: {report_data!r}"
        )

    @staticmethod
    def _format_monthly_report_message(report_data: t.JsonMapping) -> str:
        """Format message for monthly report notification.

        Returns:
            The resulting ``str``.

        """
        return (
            "Monthly comprehensive documentation quality report is now available. "
            "Review trends and plan improvements for the next month. "
            f"Summary: {report_data!r}"
        )

    class Run(s[bool]):
        """CLI command for FLEXT Quality documentation notifications."""

        settings_path: Annotated[
            str | None,
            m.Field(
                alias="settings",
                description="YAML file overriding the packaged notification policy",
                validate_default=True,
            ),
        ] = None
        test: bool = m.Field(
            default=False,
            description="Send a test notification",
            validate_default=True,
        )
        audit_data: str | None = m.Field(
            None,
            description="Audit data JSON file",
            validate_default=True,
        )
        weekly_report: str | None = m.Field(
            None,
            description="Weekly report JSON file",
            validate_default=True,
        )
        monthly_report: str | None = m.Field(
            None,
            description="Monthly report JSON file",
            validate_default=True,
        )

        @override
        def execute(self) -> p.Result[bool]:
            """Dispatch to the appropriate notification action.

            Returns:
                The resulting ``p.Result[bool]``.

            """
            notifier = FlextQualityDocumentationNotifier(self.settings_path)
            if self.test:
                return self._execute_test(notifier)
            audit_data_path = self.audit_data
            if audit_data_path:
                return self._execute_audit(notifier, Path(audit_data_path))
            if self.weekly_report:
                return self._execute_report(
                    Path(self.weekly_report),
                    notifier.notify_weekly_report,
                )
            if self.monthly_report:
                return self._execute_report(
                    Path(self.monthly_report),
                    notifier.notify_monthly_report,
                )
            return r[bool].fail(
                (
                    "No action selected (use --test, --audit-data, --weekly-report or "
                    "--monthly-report)"
                ),
            )

        @staticmethod
        def _execute_test(
            notifier: FlextQualityDocumentationNotifier,
        ) -> p.Result[bool]:
            """Send the built-in test notification.

            Returns:
                The resulting ``p.Result[bool]``.

            """
            notifier.send_notification(
                "Test Notification",
                (
                    "This is a test notification from the FLEXT Quality "
                    "Documentation System.\n\nIf you received this, the "
                    "notification system is working correctly."
                ),
                c.Quality.NotificationPriority.INFO.value,
            )
            return r[bool].ok(value=True)

        def _execute_audit(
            self,
            notifier: FlextQualityDocumentationNotifier,
            audit_path: Path,
        ) -> p.Result[bool]:
            """Run the audit-data notification pipeline.

            Returns:
                The resulting ``p.Result[bool]``.

            """
            audit_read = u.Cli.files_read_text(audit_path)
            if audit_read.failure:
                return r[bool].from_failure(audit_read)
            audit_data = u.Quality.RELAXED_CONTAINER_MAPPING_ADAPTER.validate_json(
                audit_read.value,
            )
            _ = notifier.notify_critical_issues(audit_data)
            broken_links = self._collect_broken_links(audit_data)
            if broken_links:
                _ = notifier.notify_broken_links(broken_links)
            return r[bool].ok(value=True)

        @staticmethod
        def _collect_broken_links(
            audit_data: t.JsonMapping,
        ) -> MutableSequence[t.JsonValue]:
            """Collect broken-link issues from audit data.

            Returns:
                The resulting ``MutableSequence[t.JsonValue]``.

            """
            broken_links: MutableSequence[t.JsonValue] = []
            issues_raw = audit_data.get("issues")
            if not isinstance(issues_raw, (list, tuple)):
                return broken_links
            issues_seq: Sequence[t.JsonValue] = issues_raw
            for i_raw in issues_seq:
                if isinstance(i_raw, Mapping):
                    type_val = i_raw.get("type", "")
                    if "broken" in str(type_val).lower():
                        broken_links.append(dict(i_raw))
            return broken_links

        @staticmethod
        def _execute_report(
            report_path: Path,
            notify: Callable[[t.JsonMapping], bool],
        ) -> p.Result[bool]:
            """Load a report JSON file and dispatch its notification.

            Returns:
                The resulting ``p.Result[bool]``.

            """
            report_read = u.Cli.files_read_text(report_path)
            if report_read.failure:
                return r[bool].from_failure(report_read)
            report_data = u.Quality.RELAXED_CONTAINER_MAPPING_ADAPTER.validate_json(
                report_read.value,
            )
            _ = notify(report_data)
            return r[bool].ok(value=True)

    @staticmethod
    def main(args: Sequence[str] | None = None) -> int:
        """Run the notification system via the canonical cli facade.

        Args:
            args: Command-line arguments; defaults to ``sys.argv[1:]`` when
                ``None``.

        Returns:
            The process exit code.

        """
        exit_code: int = u.Quality.execute_run_command(
            args=args,
            app_name="flext-quality-notifications",
            app_help="FLEXT Quality Documentation Notifications",
            route_help="Send a documentation notification",
            model_cls=FlextQualityDocumentationNotifier.Run,
        )
        return exit_code


# Why: declare public ABI so the flext-infra lazy-init generator can derive
# this submodule's package __init__.py exports (flext-1wjg1.16.32).


if __name__ == "__main__":
    cli.exit(FlextQualityDocumentationNotifier.main())

__all__: list[str] = ["FlextQualityDocumentationNotifier"]
