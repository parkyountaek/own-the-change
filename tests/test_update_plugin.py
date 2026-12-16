"""Exercise host updates without touching user profiles or the network."""

from contextlib import redirect_stdout
import io
import subprocess
import unittest
from unittest.mock import call, patch

from scripts import update_plugin as plugin


class UpdateTests(unittest.TestCase):
    def setUp(self):
        self.enterContext(redirect_stdout(io.StringIO()))
        self.installed = self.enterContext(patch.object(plugin, "installed"))
        self.catalog_version = self.enterContext(patch.object(plugin, "catalog_version"))
        self.command = self.enterContext(patch.object(subprocess, "run"))
        self.installed.return_value = {"version": "0.3.9", "enabled": True}
        self.catalog_version.return_value = "0.3.10"

    def test_check_reports_pending_without_writes(self):
        self.assertEqual(plugin.update("codex", "user", True), 1)
        self.command.assert_not_called()

    def test_refresh_can_leave_disabled_current_package_untouched(self):
        self.installed.return_value["enabled"] = False
        self.catalog_version.return_value = "0.3.9"
        self.assertEqual(plugin.update("codex", "user", False), 0)
        self.command.assert_called_once_with(["codex", "plugin", "marketplace", "upgrade", plugin.NAME], check=True)

    def test_update_uses_refreshed_version_and_host_scope(self):
        for host, action, command in (
            ("claude", "update", ["claude", "plugin", "update", plugin.PLUGIN, "--scope", "project"]),
            ("codex", "upgrade", ["codex", "plugin", "add", plugin.PLUGIN]),
        ):
            with self.subTest(host=host):
                self.command.reset_mock()
                self.catalog_version.side_effect = ["0.3.9", "0.3.10"]
                self.installed.side_effect = [self.installed.return_value, {"version": "0.3.10", "enabled": True}]
                self.assertEqual(plugin.update(host, "project", False), 0)
                self.assertEqual(self.command.call_args_list, [
                    call([host, "plugin", "marketplace", action, plugin.NAME], check=True),
                    call(command, check=True),
                ])

    def test_failed_refresh_stops_installation(self):
        self.command.side_effect = subprocess.CalledProcessError(1, "refresh")
        with self.assertRaises(subprocess.CalledProcessError):
            plugin.update("claude", "user", False)
        self.assertEqual(self.command.call_count, 1)

    def test_disabled_codex_is_never_reinstalled(self):
        self.installed.return_value["enabled"] = False
        with self.assertRaisesRegex(ValueError, "disabled"):
            plugin.update("codex", "user", False)
        self.assertEqual(self.command.call_count, 1)

    def test_rejects_downgrade(self):
        self.catalog_version.return_value = "0.3.8"
        with self.assertRaisesRegex(ValueError, "downgrade"):
            plugin.update("claude", "user", False)
        self.assertEqual(self.command.call_count, 1)

    def test_successful_command_with_stale_installation_fails(self):
        with self.assertRaisesRegex(ValueError, "Unexpected installation"):
            plugin.update("codex", "user", False)


class DiscoveryTests(unittest.TestCase):
    @patch.object(plugin, "query")
    def test_local_marketplace_is_rejected_before_refresh(self, query):
        query.return_value = [{"name": plugin.NAME, "source": "directory", "installLocation": "."}]
        with self.assertRaisesRegex(ValueError, "GitHub marketplace"):
            plugin.catalog_version("claude")

    @patch.object(plugin, "query")
    def test_wrong_scope_is_not_an_installation(self, query):
        query.return_value = [{"id": plugin.PLUGIN, "scope": "user"}]
        with self.assertRaisesRegex(ValueError, "found 0"):
            plugin.installed("claude", "project")
