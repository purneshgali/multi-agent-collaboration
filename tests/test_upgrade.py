"""Exercise upgrades using disposable local tags, without network or installed agents."""
import contextlib
import io
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

KIT = Path(__file__).resolve().parents[1]


class Upgrade(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name).resolve()
        self.home, self.project, self.kit = root / "home", root / "pilot", root / "release"
        self.home.mkdir()
        self.project.mkdir()
        self.env = dict(HOME=str(self.home), PATH=os.environ["PATH"], GIT_CONFIG_NOSYSTEM="1",
                        GIT_TERMINAL_PROMPT="0", LANG="C")
        for folder in ("scripts", "skills", "examples"):
            shutil.copytree(KIT / folder, self.kit / folder, ignore=shutil.ignore_patterns("__pycache__"))
        self.script = self.kit / "scripts/workspace.py"
        self.shared = self.home / ".agents"
        self.state = self.shared / ".workspace"
        self.receipt = self.state / "installation.json"
        self.skill = self.shared / "skills/workspace-task/SKILL.md"
        self.options = ["--clients", "codex", "claude", "agy", "--collaboration",
                        "--project", self.project, "--example-slides"]

    def call(self, *args, status=0):
        result = subprocess.run(args, env=self.env, cwd=self.kit, capture_output=True,
                                text=True, timeout=20)
        self.assertEqual(result.returncode, status, result.stderr + result.stdout)
        return result.stdout

    def cmd(self, *args, **kw):
        return self.call(sys.executable, "-I", "-B", self.script, *args, **kw)

    def publish(self, tag):
        self.call("git", "init", "-q")
        self.call("git", "add", ".")
        self.call("git", "-c", "user.name=Example", "-c", "user.email=test@example.invalid",
                  "commit", "-qm", tag, "--allow-empty")
        self.call("git", "-c", "user.name=Example", "-c", "user.email=test@example.invalid",
                  "tag", "-a", tag, "-m", tag)
        return self.call("git", "rev-parse", "HEAD").strip()

    def legacy(self):
        self.cmd("apply", *self.options)
        receipt = json.loads(self.receipt.read_text())
        receipt.pop("release")
        self.receipt.write_text(json.dumps(receipt))
        for leaf in ("skills/workspace-task/SKILL.md", "scripts/providers.py",
                     "examples/decision-slides/references/layout.md"):
            with (self.kit / leaf).open("a") as stream:
                stream.write("\n# New release\n")
        return self.publish("v0.2.0")

    def snapshot(self):
        return {p: os.readlink(p) if p.is_symlink() else (p.read_bytes(), p.stat().st_mode)
                if p.is_file() else None for root in (self.home, self.project)
                for p in root.rglob("*")}

    def preview(self):
        before = self.snapshot()
        result = self.cmd("upgrade")
        self.assertEqual(self.snapshot(), before)
        self.assertIn("version unknown", result)
        self.assertIn("--approve", result)
        return result.split()[-1]

    def test_legacy_upgrade_preserves_personal_files_and_updates_uninstall(self):
        head = self.legacy()
        for path in [self.shared / "AGENTS.md", self.project / "AGENTS.md",
                     self.shared / "skills/custom/SKILL.md", self.project / ".agents/skills/custom/SKILL.md",
                     self.home / ".claude/settings.json", self.state / "sessions/claude.json",
                     self.state / "sessions/task.json", self.home / "worktrees/task/draft"]:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("personal")
        self.cmd("sync")
        old = self.snapshot()
        token = self.preview()
        self.cmd("upgrade", "--approve", token)
        changed = {self.skill, self.state / "providers.py", self.receipt,
                   self.shared / "skills/decision-slides/references/layout.md"}
        new = self.snapshot()
        self.assertEqual({p for p in old if old[p] != new[p]}, changed)
        backup, = self.state.glob("backup-*")
        self.assertEqual(backup.stat().st_mode & 0o777, 0o700)
        for p in changed:
            self.assertEqual((backup / p.relative_to(self.shared)).read_bytes(), old[p][0])
        self.assertEqual(json.loads(self.receipt.read_text())["release"],
                         {"tag": "v0.2.0", "commit": head})
        self.assertIn("Already up to date", self.cmd("upgrade"))
        self.assertEqual(self.snapshot(), new)
        self.cmd("doctor")
        self.cmd("uninstall", "--confirm")
        self.assertFalse(self.skill.exists())
        self.assertEqual((self.shared / "AGENTS.md").read_text(), "personal")

    def test_tagged_setup_and_minimal_upgrade(self):
        head = self.publish("v0.2.0")
        self.cmd("apply", "--clients", "codex")
        self.assertEqual(json.loads(self.receipt.read_text())["release"]["commit"], head)
        self.publish("v0.3.0")
        token = self.cmd("upgrade").split()[-1]
        self.cmd("upgrade", "--approve", token)
        self.assertFalse((self.state / "providers.py").exists())
        self.assertFalse((self.home / ".claude").exists())
        self.cmd("doctor")

    def test_stale_preview_and_dirty_release(self):
        self.legacy()
        token = self.preview()
        self.receipt.write_text(self.receipt.read_text() + "\n")
        before = self.snapshot()
        self.cmd("upgrade", "--approve", token, status=1)
        self.assertEqual(before, self.snapshot())
        token = self.preview()
        self.publish("v0.3.0")
        self.cmd("upgrade", "--approve", token, status=1)
        self.script.write_text(self.script.read_text() + "\n")
        self.cmd("upgrade", status=1)
        self.assertEqual(before, self.snapshot())

    def test_edited_missing_or_unowned_files_block_all_changes(self):
        self.legacy()
        token = self.preview()
        self.skill.write_text("edited")
        (self.state / "providers.py").unlink()
        receipt = json.loads(self.receipt.read_text())
        layout = self.shared / "skills/decision-slides/references/layout.md"
        del receipt["owned"][str(layout)]
        self.receipt.write_text(json.dumps(receipt))
        before = self.snapshot()
        output = self.cmd("upgrade", "--approve", token, status=2)
        self.assertEqual(output.count("CONFLICT preserved"), 3)
        self.assertEqual(before, self.snapshot())

    def test_reject_link_to_another_file(self):
        self.legacy()
        token = self.preview()
        other = self.home / "private"
        self.skill.rename(other)
        self.skill.symlink_to(other)
        before = self.snapshot()
        self.cmd("upgrade", "--approve", token, status=2)
        self.assertEqual(self.snapshot(), before)

    def test_interrupt_after_replace_restores_skill_and_receipt(self):
        self.legacy()
        replace = Path.replace
        with patch.dict(os.environ, self.env, clear=True), contextlib.redirect_stdout(io.StringIO()):
            api = runpy.run_path(str(self.script))
            for destination in (self.skill, self.receipt):
                token = self.preview()
                before = self.snapshot()
                interrupted = False

                def interrupt(path, target):
                    nonlocal interrupted
                    result = replace(path, target)
                    if target == destination and not interrupted:
                        interrupted = True
                        raise KeyboardInterrupt
                    return result

                with patch.object(Path, "replace", interrupt), self.assertRaises(KeyboardInterrupt):
                    api["upgrade"](json.loads(self.receipt.read_text()),
                                   api["signature"](self.receipt), token)
                after = self.snapshot()
                for p, value in before.items():
                    self.assertEqual(after[p], value, p)
                self.assertEqual(self.preview(), token)

    def test_verification_failure_restores_files_and_keeps_new_edits(self):
        self.legacy()
        self.skill.chmod(0o640)
        with patch.dict(os.environ, self.env, clear=True), contextlib.redirect_stdout(io.StringIO()):
            api = runpy.run_path(str(self.script))
            original = api["plan"]
            for concurrent in (False, True):
                token = self.preview()
                before = self.snapshot()

                def fail_check(*args):
                    if self.skill.read_bytes() == before[self.skill][0]:
                        return original(*args)
                    if concurrent:
                        self.skill.write_text("concurrent edit")
                    return [], [self.skill]

                with patch.dict(api["upgrade"].__globals__, plan=fail_check):
                    with self.assertRaisesRegex(ValueError, "verification failed"):
                        api["upgrade"](json.loads(self.receipt.read_text()),
                                       api["signature"](self.receipt), token)
                after = self.snapshot()
                for p, value in before.items():
                    if concurrent and p == self.skill:
                        self.assertEqual(after[p][0], b"concurrent edit")
                    else:
                        self.assertEqual(after[p], value)


if __name__ == "__main__":
    unittest.main()
