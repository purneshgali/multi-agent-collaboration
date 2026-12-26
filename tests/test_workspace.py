"""Exercise the kit offline with throwaway homes and local Git repositories."""
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import plistlib
import subprocess
import sys
import tempfile
import unittest

KIT = Path(__file__).resolve().parents[1]
SCRIPT = KIT / "scripts/workspace.py"
WORKTREE = KIT / "skills/workspace-task/scripts/worktree.py"


class Sandbox(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.home = self.root / "test home"
        self.home.mkdir()
        self.repo = self.root / "pilot repo"
        self.repo.mkdir()
        self.env = dict(HOME=str(self.home), PATH=os.environ["PATH"], GIT_CONFIG_NOSYSTEM="1",
                        GIT_TERMINAL_PROMPT="0", LANG="C")
        self.call("git", "init", "-q", "-b", "main")
        self.call("git", "-c", "user.name=Example", "-c", "user.email=test@example.invalid",
                  "commit", "-q", "--allow-empty", "-m", "initial")
        self.opts = ["--clients", "codex", "claude", "agy", "--project", self.repo,
                     "--collaboration"]
        self.shared = self.home / ".agents"
        self.claude = self.home / ".claude"

    def call(self, *cmd, cwd=None, fail=False):
        p = subprocess.run(cmd, env=self.env, cwd=cwd or self.repo, capture_output=True,
                           text=True, timeout=20)
        self.assertEqual(p.returncode != 0, fail, (cmd, p.stdout, p.stderr))
        self.assertNotIn("Traceback", p.stderr)
        return p.stdout + p.stderr

    def setup_cmd(self, *cmd, **kw):
        return self.call(sys.executable, "-I", SCRIPT, *cmd, **kw)

    def tree(self, *cmd, **kw):
        return self.call(sys.executable, "-I", WORKTREE, *cmd, **kw)

    def test_install_discover_and_repeat(self):
        self.assertIn("LINK", self.setup_cmd("plan", *self.opts))
        self.assertFalse(list(self.home.iterdir()))
        self.assertFalse((self.repo / ".agents").exists())
        self.setup_cmd("apply", *self.opts)
        for entry in [".codex/AGENTS.md", ".claude/CLAUDE.md", ".gemini/GEMINI.md"]:
            self.assertTrue((self.home / entry).samefile(self.shared / "AGENTS.md"))
        self.assertEqual((self.repo / "CLAUDE.md").read_text(), "@AGENTS.md\n")
        self.assertTrue((self.repo / ".claude/skills").samefile(self.repo / ".agents/skills"))
        for name in ("workspace-task", "workspace-consult", "workspace-handoff"):
            self.assertTrue((self.claude / "skills" / name).samefile(self.shared / "skills" / name))
        for action in ("doctor", "plan", "apply"):
            self.assertIn("No filesystem changes", self.setup_cmd(action, *self.opts))

    def test_conflict_is_non_destructive(self):
        self.claude.mkdir()
        target = self.claude / "CLAUDE.md"
        target.write_text("existing")
        self.assertIn("CONFLICT", self.setup_cmd("apply", *self.opts, fail=True))
        self.assertEqual(target.read_text(), "existing")
        self.assertFalse(self.shared.exists())
        self.assertFalse((self.repo / "AGENTS.md").exists())

    def test_reject_unsafe_parents_and_dangling_links(self):
        (self.home / ".codex").symlink_to(self.repo)
        self.setup_cmd("apply", *self.opts, fail=True)
        self.assertFalse((self.repo / "AGENTS.md").exists())
        (self.home / ".codex").unlink()
        (self.repo / "CLAUDE.md").symlink_to("absent")
        self.setup_cmd("apply", *self.opts, fail=True)
        self.assertTrue((self.repo / "CLAUDE.md").is_symlink())

    def test_sync_and_name_conflict(self):
        self.setup_cmd("apply", *self.opts)
        src = self.shared / "skills"
        dest = self.claude / "skills"
        for name in ("new-skill", "synced", ".hidden", "native"):
            (src / name).mkdir()
        (dest / "native").mkdir()
        (src / "unsafe").symlink_to(self.repo)
        self.setup_cmd("doctor", fail=True)
        self.setup_cmd("sync", fail=True)
        self.assertTrue((dest / "new-skill").samefile(src / "new-skill"))
        self.assertFalse((dest / "native").is_symlink())
        for name in ("unsafe", ".hidden", "synced"):
            self.assertFalse(os.path.lexists(dest / name))
        (src / "native").rmdir()
        (src / "new-skill").rename(src / "renamed")
        self.setup_cmd("sync")
        self.assertFalse(os.path.lexists(dest / "new-skill"))
        self.assertTrue((dest / "renamed").samefile(src / "renamed"))

    def test_keep_existing_canonical_and_modified_files(self):
        self.shared.mkdir()
        source = self.shared / "AGENTS.md"
        source.write_text("already owned")
        self.setup_cmd("apply", *self.opts)
        custom = self.repo / "CLAUDE.md"
        custom.write_text("edited")
        self.setup_cmd("doctor", fail=True)
        self.setup_cmd("uninstall")
        self.assertTrue((self.home / ".codex/AGENTS.md").is_symlink())
        self.setup_cmd("uninstall", "--confirm")
        self.assertEqual(source.read_text(), "already owned")
        self.assertEqual(custom.read_text(), "edited")
        self.assertFalse(os.path.lexists(self.home / ".codex/AGENTS.md"))
        self.assertFalse((self.repo / ".agents").exists())

    def test_missing_root_preserves_links(self):
        self.setup_cmd("apply", *self.opts)
        (self.shared / "skills").rename(self.shared / "offline")
        self.setup_cmd("sync", fail=True)
        self.assertTrue((self.claude / "skills/workspace-task").is_symlink())

    def test_alternative_home_fails_before_writes(self):
        self.env["CLAUDE_CONFIG_DIR"] = str(self.home / "alternative")
        self.setup_cmd("apply", *self.opts, fail=True)
        self.assertFalse(self.shared.exists())

    def test_core_only(self):
        self.setup_cmd("apply", "--clients", "codex")
        self.assertFalse(self.claude.exists())
        self.assertFalse((self.shared / "skills/workspace-consult").exists())
        self.assertFalse((self.repo / "AGENTS.md").exists())
        self.assertFalse((self.home / "Library").exists())
        self.setup_cmd("uninstall", "--confirm")
        self.assertFalse((self.shared / ".workspace").exists())

    @unittest.skipUnless(sys.platform == "darwin", "macOS plist only")
    def test_watch_program_without_registering_a_service(self):
        self.setup_cmd("apply", *self.opts, "--watch-claude")
        plist, = (self.home / "Library/LaunchAgents").glob("*.plist")
        cfg = plistlib.loads(plist.read_bytes())
        self.assertEqual(cfg["WatchPaths"], [str(self.shared / "skills")])
        (self.shared / "skills/after-install").mkdir()
        self.call(*cfg["ProgramArguments"])
        self.assertTrue((self.claude / "skills/after-install").is_symlink())

    def test_worktree_continuation_keeps_edits(self):
        info = json.loads(self.tree("new", "feat/sample", "--base", "main"))
        path = Path(info["path"])
        self.assertEqual(path, self.root / "pilot repo-worktrees/feat--sample")
        self.assertEqual(info["head"], self.call("git", "rev-parse", "HEAD").strip())
        (path / "note").write_text("staged")
        self.call("git", "add", "note", cwd=path)
        (path / "note").write_text("unstaged")
        (path / "draft").write_text("untracked")
        before = self.call("git", "status", "--porcelain", cwd=path)
        for loc in (path, self.repo):
            result = json.loads(self.tree("continue", "feat/sample", cwd=loc))
            self.assertTrue(result["dirty"])
            self.assertEqual(result["path"], str(path))
        self.assertEqual(before, self.call("git", "status", "--porcelain", cwd=path))
        self.assertEqual((path / "note").read_text(), "unstaged")
        self.assertEqual(self.call("git", "branch", "--show-current").strip(), "main")

    def test_concurrent_attachment_and_collisions(self):
        self.call("git", "branch", "existing")
        with ThreadPoolExecutor(3) as pool:
            results = list(pool.map(lambda _: json.loads(self.tree("continue", "existing")), range(3)))
        self.assertEqual(len({r["path"] for r in results}), 1)
        self.assertEqual(sum(r["state"] == "attached" for r in results), 1)
        self.tree("new", "existing", "--base", "main", fail=True)
        self.tree("new", "../bad", "--base", "main", fail=True)
        self.tree("new", "unsafe", "--root", self.repo / "inside", "--base", "main", fail=True)
        self.tree("new", "unknown", "--base", "absent", fail=True)
        self.tree("continue", "unknown", fail=True)


if __name__ == "__main__":
    unittest.main()
