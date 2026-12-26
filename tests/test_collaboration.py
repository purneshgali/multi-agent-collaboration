"""Offline integration tests. No provider login, API traffic or real user home."""

import contextlib
import io
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import uuid

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class Collaboration(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        home = self.home = Path(tmp.name).resolve()
        self.folder = home / "sample documents"
        self.folder.mkdir()
        env = patch.dict(
            os.environ, dict(HOME=str(home), PATH=os.environ["PATH"]), clear=True
        )
        env.start()
        self.addCleanup(env.stop)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(self.folder)
        subprocess.run(
            [
                sys.executable,
                "-I",
                SCRIPTS / "workspace.py",
                "apply",
                "--project",
                self.folder,
                "--clients",
                "codex",
                "claude",
                "agy",
                "--collaboration",
            ],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        self.path = home / ".agents/.workspace/agent.py"
        self.g = runpy.run_path(str(self.path))["main"].__globals__
        self.calls = []
        self.g["API"]["launch"] = self.fake
        self.clients = tuple(self.g["SOURCES"])
        for client in self.clients:
            self.invoke("configure", client, "example-model", "high")

    def invoke(self, *args, body="example"):
        output = io.StringIO()
        mask = os.umask(0o077)
        try:
            with patch.object(sys, "argv", [str(self.path), *args]), patch.object(
                sys, "stdin", io.StringIO(body)
            ), contextlib.redirect_stdout(output):
                status = self.g["main"]()
        finally:
            os.umask(mask)
        return status or 0, [json.loads(x) for x in output.getvalue().splitlines()]

    def fake(self, client, route, prompt, cwd, **options):
        self.calls.append((client, prompt, Path(cwd), options))
        return options.get("resume") or str(uuid.uuid4()), "ACCEPTED test"

    def test_parallel_fresh_and_exact_resume(self):
        code, items = self.invoke("review", *self.clients)
        self.assertEqual(code, 0)
        self.assertEqual(len({x["session"] for x in items}), 3)
        self.assertEqual(len({x[2] for x in self.calls}), 3)
        for x in items:
            self.assertEqual(
                self.invoke("follow", x["handle"])[1][0]["session"], x["session"]
            )
            self.assertEqual(self.calls[-1][-1]["resume"], x["session"])
            self.assertNotEqual(self.calls[-1][2], self.folder)
        self.assertEqual(len(self.invoke("list")[1]), 3)

    def test_changed_scope_or_model(self):
        t = self.invoke("ask", "agy")[1][0]
        self.invoke("configure", "agy", "other-model", "low", "--replace")
        self.assertEqual(self.invoke("follow", t["handle"])[0], 1)
        os.chdir(self.home)
        with self.assertRaises(ValueError):
            self.invoke("show", t["handle"])
        self.assertEqual(len(self.calls), 1)

    def test_no_unverified_resume_or_delegation(self):
        task = self.invoke("ask", "claude")[1][0]
        self.g["API"]["launch"] = lambda *a, **k: (str(uuid.uuid4()), "wrong session")
        code, reply = self.invoke("follow", task["handle"])
        self.assertEqual(code, 1)
        self.assertNotIn("answer", reply[0])
        with patch.dict(os.environ, AGENT_COLLAB_WORKER="1"), self.assertRaises(
            ValueError
        ):
            self.invoke("review", "codex")

    def test_sensitive_and_invalid_requests(self):
        for body in ("password=example", "Bearer example", "x" * 40001, ""):
            with self.assertRaises(ValueError):
                self.invoke("ask", "claude", body=body)
        for args in (("show", "../invalid"), ("review", "claude", "claude")):
            with self.assertRaises(ValueError):
                self.invoke(*args)
        self.assertEqual(
            self.invoke(
                "handoff",
                "agy",
                "--source",
                "codex",
                "--history",
                "--session",
                str(uuid.uuid4()),
            )[0],
            1,
        )
        self.assertTrue(self.invoke("review", "codex", "--dry-run")[1][0]["dry_run"])
        self.assertFalse(self.calls)

    def test_handoff_modes_and_lock(self):
        sid = str(uuid.uuid4())
        args = ["handoff", "claude", "--source", "codex", "--session", sid]
        with self.g["exclusive"](self.folder):
            self.assertEqual(self.invoke(*args)[0], 1)
        with patch.dict(os.environ, CODEX_THREAD_ID=str(uuid.uuid4())):
            self.assertEqual(self.invoke(*args)[0], 1)
        self.assertFalse(self.calls)
        for edit in (False, True):
            code, items = self.invoke(
                *args, *(["--edit"] if edit else []), body="synthetic brief"
            )
            t = items[0]
            self.assertEqual(code, 0)
            self.assertEqual(t["source"]["session"], sid)
            self.assertIn(t["session"], t["resume"])
            self.assertFalse(t["history_available"])
            self.assertEqual(self.calls[-1][2], self.folder)
            self.assertEqual(self.calls[-1][3]["edit"], edit)
            file = self.g["DATA"] / (t["handle"] + ".json")
            self.assertEqual(file.stat().st_mode & 0o777, 0o600)
            self.assertNotIn("synthetic brief", file.read_text())
            with self.assertRaises(ValueError):
                self.invoke("follow", t["handle"])

    def test_bound_history_expiry_and_redaction(self):
        sid = str(uuid.uuid4())
        log = self.home / ".claude/projects/test" / (sid + ".jsonl")
        log.parent.mkdir(parents=True)

        def add(content, **extra):
            entry = dict(
                type="user",
                sessionId=sid,
                message=dict(role="user", content=content),
                **extra
            )
            with log.open("a") as out:
                print(json.dumps(entry), file=out)

        add("Keep title")
        add("password=example")
        add("ignored", isMeta=True)
        add([dict(type="tool_result", text="ignored")])

        def verify(*a, **kw):
            self.excerpt = kw["extra"] / (sid + ".jsonl")
            text = self.excerpt.read_text()
            self.assertIn("Keep title", text)
            self.assertNotIn("ignored", text)
            self.assertNotIn("password", text)
            self.assertEqual(self.excerpt.stat().st_mode & 0o777, 0o400)
            return self.fake(*a, **kw)

        self.g["API"]["launch"] = verify
        with patch.dict(os.environ, CLAUDE_CODE_SESSION_ID=sid):
            t = self.invoke("handoff", "codex", "--source", "claude", "--history")[1][0]
        self.assertFalse(self.excerpt.exists())
        args = ["history", t["handle"], sid]
        with self.assertRaises(ValueError):
            self.invoke(*args)
        add("Later message")
        with patch.dict(os.environ, CODEX_THREAD_ID=t["session"]):
            with self.assertRaises(ValueError):
                self.invoke("history", t["handle"], str(uuid.uuid4()))
            self.assertNotIn("Later", str(self.invoke(*args)))
            self.assertEqual(
                len(self.invoke(*args, "--find", "TITLE")[1][0]["messages"]), 1
            )
            log.write_text(log.read_text().replace("Keep", "Drop"))
            with self.assertRaises(ValueError):
                self.invoke(*args)

    def test_missing_history_falls_back_without_authorizing_lookups(self):
        sid = str(uuid.uuid4())
        with patch.dict(os.environ, ANTIGRAVITY_CONVERSATION_ID=sid):
            t = self.invoke("handoff", "codex", "--source", "agy", "--history")[1][0]
        self.assertFalse(t["history_available"])
        self.assertIsNone(self.calls[-1][-1]["extra"])

    def test_cli_contracts(self):
        api = self.g["API"]
        config = dict(model="example", effort="high")
        sid = str(uuid.uuid4())
        for client, flag in (
            ("codex", "resume"),
            ("claude", "--resume"),
            ("agy", "--conversation"),
        ):
            argv, payload = api["build"](client, config, "sample body", resume=sid)
            self.assertIn("sample body", payload)
            self.assertNotIn("sample body", " ".join(argv))
            self.assertEqual(argv[argv.index(flag) + 1], sid)
            self.assertNotIn(sid, api["build"](client, config, "fresh")[0])
            self.assertEqual(api["resume_command"](client, sid), [client, flag, sid])
            with self.assertRaises(ValueError):
                api["build"](client, config, "example", edit=True)
            with self.assertRaises(ValueError):
                api["parse"](
                    client,
                    config,
                    subprocess.CompletedProcess([], 1, "", ""),
                    False,
                    None,
                )
        with patch.dict(os.environ, ANTHROPIC_API_KEY="example", CODEX_THREAD_ID=sid):
            self.assertNotIn("ANTHROPIC_API_KEY", api["environment"]())
            self.assertNotIn("CODEX_THREAD_ID", api["environment"]())

    def test_invalid_provider_replies(self):
        api = self.g["API"]
        config = dict(model="example", effort="high")

        def reject(name, lines):
            proc = subprocess.CompletedProcess(
                [], 0, "\n".join(json.dumps(x) for x in lines), ""
            )
            with self.assertRaises(ValueError):
                api["parse"](name, config, proc, True, None)

        reject("codex", [{"type": "turn.failed"}])
        reject("claude", [{"modelUsage": {"other": {}}}])
        reject("agy", [{"init": {"model": "wrong"}}, {"result": {}}])
