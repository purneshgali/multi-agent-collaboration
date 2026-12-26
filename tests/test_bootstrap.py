"""Test the CLI bootstrap offline, with fake vendor scripts and a disposable home."""

import contextlib
import io
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

KIT = Path(__file__).resolve().parents[1]


class Bootstrap(unittest.TestCase):
    def setUp(self):
        stack = contextlib.ExitStack()
        self.addCleanup(stack.close)
        self.home = Path(stack.enter_context(tempfile.TemporaryDirectory())).resolve()
        stack.enter_context(
            patch.dict(
                os.environ,
                {"HOME": str(self.home), "PATH": "/usr/bin:/bin"},
                clear=True,
            )
        )
        self.api = runpy.run_path(str(KIT / "scripts/workspace.py"))
        self.downloads = []
        self.vendor = None
        self.bin = self.home / ".local/bin"
        self.shared = self.home / ".agents"
        self.args = [
            "--clients",
            "claude",
            "codex",
            "agy",
            "--collaboration",
            "--example-slides",
        ]
        original = subprocess.run

        def offline(cmd, **kw):
            if cmd[:3] == ["git", "-C", str(KIT)]:
                return original(cmd, **kw)
            if cmd[0] == "curl":
                self.assertIn("=https", cmd)
                self.assertIn("--fail", cmd)
                self.assertIn("--proto-redir", cmd)
                (name,) = [
                    k for k, v in self.api["INSTALLERS"].items() if v[1] == cmd[-1]
                ]
                if name == "codex":
                    self.assertEqual(kw["env"]["CODEX_NON_INTERACTIVE"], "1")
                self.downloads.append(name)
                Path(cmd[cmd.index("--output") + 1]).write_text(
                    self.vendor
                    or (
                        '#!/bin/sh\nset -eu\nmkdir -p "$HOME/.local/bin"\n'
                        f'file="$HOME/.local/bin/{name}"\n'
                        "printf '#!/bin/sh\\necho version-1\\n' > \"$file\"\n"
                        'chmod +x "$file"\n'
                    )
                )
                return subprocess.CompletedProcess(cmd, 0)
            self.assertIn(
                cmd[0],
                ["/bin/sh", "/bin/bash"]
                + [str(self.bin / k) for k in self.api["CLIENTS"]],
            )
            return original(cmd, **kw)

        stack.enter_context(patch("subprocess.run", side_effect=offline))
        stack.enter_context(patch("os.geteuid", return_value=501))
        import shutil

        which = shutil.which
        stack.enter_context(
            patch(
                "shutil.which",
                side_effect=lambda name, path: which(name, path=str(self.bin)),
            )
        )

    def setup_command(self, *args, expected=0):
        with patch.object(
            sys, "argv", ["workspace.py", *args]
        ), contextlib.redirect_stdout(io.StringIO()) as out:
            previous = os.umask(0o077)
            try:
                self.assertEqual(self.api["main"](), expected)
            finally:
                os.umask(previous)
        return out.getvalue()

    def test_preview_apply_and_uninstall(self):
        args = self.args + ["--install-missing", "codex", "claude", "agy"]
        preview = self.setup_command("plan", *args)
        for _, url in self.api["INSTALLERS"].values():
            self.assertIn(url, preview)
        self.assertFalse(self.downloads)
        self.assertFalse(list(self.home.iterdir()))
        self.assertEqual(self.setup_command("apply", *args).count("version-1"), 3)
        self.assertEqual(self.downloads, ["agy", "claude", "codex"])
        for leaf in ["SKILL.md", "references/layout.md"]:
            path = Path("decision-slides") / leaf
            actual = self.shared / "skills" / path
            self.assertTrue(actual.samefile(self.home / ".claude/skills" / path))
            self.assertEqual(
                actual.read_bytes(), (KIT / "examples" / path).read_bytes()
            )
        self.assertIn("No filesystem changes", self.setup_command("doctor"))
        self.assertEqual(self.setup_command("apply", *args).count("version-1"), 3)
        self.assertEqual(len(self.downloads), 3)
        self.setup_command("uninstall", "--confirm")
        self.assertFalse((self.shared / "skills/decision-slides").exists())
        self.assertEqual(len(list(self.bin.iterdir())), 3)

    def test_installs_only_requested_receivers(self):
        self.setup_command("apply", *self.args)
        self.assertFalse(self.downloads)
        self.setup_command("apply", "--install-missing", "claude")
        (self.bin / "claude").unlink()
        self.setup_command("doctor")
        self.setup_command("apply")
        self.assertEqual(self.downloads, ["claude"])
        with self.assertRaises(ValueError):
            self.setup_command("sync", "--install-missing", "agy")

    def test_conflict_or_disabled_client_blocks_download(self):
        with self.assertRaises(ValueError):
            self.setup_command(
                "apply", "--clients", "codex", "--install-missing", "agy"
            )
        target = self.home / ".claude/CLAUDE.md"
        target.parent.mkdir()
        target.write_text("preserve")
        self.setup_command(
            "apply", *self.args, "--install-missing", "claude", expected=2
        )
        self.assertFalse(self.downloads)
        self.assertFalse(self.shared.exists())

    def test_invalid_script_failure_and_missing_command(self):
        for vendor in ["<html>", "#!/bin/sh\nexit 1\n", "#!/bin/sh\nexit 0\n"]:
            with self.subTest(vendor=vendor), self.assertRaises(
                (ValueError, subprocess.CalledProcessError)
            ):
                self.vendor = vendor
                self.setup_command("apply", *self.args, "--install-missing", "codex")
            self.assertFalse(self.shared.exists())

    def test_files_created_by_installer_are_preserved(self):
        self.vendor = (
            '#!/bin/sh\nmkdir -p "$HOME/.local/bin" "$HOME/.codex"\n'
            'echo keep > "$HOME/.codex/AGENTS.md"\n'
            'ln -s /bin/echo "$HOME/.local/bin/codex"\n'
        )
        with self.assertRaisesRegex(ValueError, "Workspace changed"):
            self.setup_command("apply", *self.args, "--install-missing", "codex")
        self.assertFalse(self.shared.exists())
        self.assertEqual((self.home / ".codex/AGENTS.md").read_text(), "keep\n")
