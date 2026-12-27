"""Offline integration tests. No provider login, API traffic or real user home."""

import contextlib
import io
import json
import os
from pathlib import Path
import runpy
import sqlite3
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

    def desktop_db(self):
        dbfile = self.home / ".codex/thread_history_1.sqlite"
        db = sqlite3.connect(dbfile)
        self.addCleanup(db.close)
        db.execute(
            "CREATE TABLE thread_items(thread_id, turn_id, item_type, item_json, rollout_ordinal, item_id)"
        )
        sid = str(uuid.uuid4())

        def add(turn, kind, item, thread=sid):
            db.execute(
                "INSERT INTO thread_items VALUES (?,?,?,?,?,?)",
                (
                    thread,
                    turn,
                    kind,
                    json.dumps(item),
                    db.total_changes,
                    str(uuid.uuid4()),
                ),
            )
            db.commit()

        add("old", "agentMessage", {"phase": "final_answer", "text": "unrelated"})
        return sid, add

    @patch.object(sys, "platform", "darwin")
    def test_register_once_and_wait_for_matching_replies(self):
        sid, add = self.desktop_db()
        add("setup", "userMessage", {"text": "register this chat"})
        with patch.dict(os.environ, CODEX_THREAD_ID=sid):
            for _ in range(2):
                self.assertEqual(self.invoke("desktop-setup")[1], [{"status": "saved"}])
            with self.assertRaises(ValueError):
                self.invoke("desktop", "--computer-use", "--confirm")
        config = self.g["DATA"] / "desktop.json"
        self.assertEqual(config.stat().st_mode & 0o777, 0o600)
        self.assertEqual(set(json.loads(config.read_text())), {"session", "anchor"})

        def queue(cmd, **kwargs):
            self.assertEqual(cmd[:-1], ["codex", "queue", "--thread", sid, "--message"])
            turn = str(uuid.uuid4())
            add(turn, "userMessage", {"content": [{"type": "text", "text": cmd[-1]}]})
            add(
                turn, "agentMessage", {"phase": "final_answer", "text": Path.cwd().name}
            )
            return subprocess.CompletedProcess(cmd, 0, b"", b"")

        with patch("subprocess.run", side_effect=queue) as run:
            self.assertTrue(self.invoke("desktop", "--computer-use")[1][0]["preview"])
            run.assert_not_called()
            for folder in (self.folder, self.home):
                os.chdir(folder)
                _, (queued, reply) = self.invoke(
                    "desktop", "--computer-use", "--confirm", "--wait"
                )
                self.assertEqual(
                    reply,
                    dict(
                        status="answered", handle=queued["handle"], answer=folder.name
                    ),
                )
            self.assertEqual(run.call_count, 2)

    @patch.object(sys, "platform", "darwin")
    def test_saved_chat_never_guessed_or_silently_changed(self):
        sid, add = self.desktop_db()
        other = str(uuid.uuid4())
        for thread in (sid, other):
            add("setup", "userMessage", {}, thread)
        config = self.g["DATA"] / "desktop.json"
        with patch("subprocess.run") as run:
            with self.assertRaises(ValueError):
                self.invoke("desktop-setup")
            with self.assertRaises(ValueError):
                self.invoke("desktop", "--computer-use", "--confirm")
            with patch.dict(os.environ, CODEX_THREAD_ID=sid):
                self.invoke("desktop-setup")
            original = config.read_bytes()
            with patch.dict(os.environ, CODEX_THREAD_ID=other):
                with self.assertRaisesRegex(ValueError, "different chat"):
                    self.invoke("desktop-setup")
                self.assertEqual(config.read_bytes(), original)
                self.invoke("desktop-setup", "--replace")
            self.assertEqual(json.loads(config.read_text())["session"], other)
            for args in [
                ("--confirm",),
                ("--computer-use", "--confirm"),
                ("--draft", "--wait"),
            ]:
                with self.assertRaises(ValueError):
                    self.invoke("desktop", *args)
            self.assertEqual(
                self.invoke("desktop", "--thread", sid)[1][0]["thread"], sid
            )
            self.assertEqual(json.loads(config.read_text())["session"], other)
            config.write_text(json.dumps(dict(session=sid, anchor="wrong")))
            with self.assertRaisesRegex(ValueError, "unavailable"):
                self.invoke("desktop", "--computer-use", "--confirm")
            self.invoke("desktop-setup", "--clear")
            self.assertFalse(config.exists())
            config.symlink_to(self.path)
            with self.assertRaises(ValueError):
                self.invoke("desktop", "--computer-use", "--confirm")
            run.assert_not_called()

    def test_desktop_setup_requires_mac_and_private_settings(self):
        sid, add = self.desktop_db()
        with patch.dict(os.environ, CODEX_THREAD_ID=sid):
            with patch.object(sys, "platform", "linux"), self.assertRaisesRegex(
                ValueError, "macOS"
            ):
                self.invoke("desktop-setup")
            with patch.object(sys, "platform", "darwin"):
                with self.assertRaisesRegex(ValueError, "verify"):
                    self.invoke("desktop-setup")
                add("setup", "userMessage", {})
                self.invoke("desktop-setup")
        (self.g["DATA"] / "desktop.json").chmod(0o644)
        with patch.object(sys, "platform", "darwin"), patch("subprocess.run") as run:
            with self.assertRaisesRegex(ValueError, "private"):
                self.invoke("desktop", "--computer-use", "--confirm")
            run.assert_not_called()

    def test_desktop_draft_needs_confirmation_and_encodes_text(self):
        from urllib.parse import parse_qs, urlparse

        body = "Check A & B? #1 + café"
        with patch.object(sys, "platform", "darwin"), patch("subprocess.run") as run:
            # workspace() only invokes Git inside a repository.
            self.assertTrue(
                self.invoke("desktop", "--draft", body=body)[1][0]["preview"]
            )
            run.assert_not_called()
            run.return_value.returncode = 0
            reply = self.invoke("desktop", "--draft", "--confirm", body=body)[1][0]
            self.assertFalse(reply["sent"])
            url = urlparse(run.call_args.args[0][-1])
            self.assertEqual(
                (url.scheme, url.netloc, url.path), ("codex", "threads", "/new")
            )
            self.assertEqual(parse_qs(url.query), {"prompt": [body]})

    def test_desktop_matches_only_the_queued_turn(self):
        sid, add = self.desktop_db()
        with patch.object(sys, "platform", "darwin"), patch("subprocess.run") as run:
            args = ("desktop", "--thread", sid, "--computer-use")
            self.assertTrue(self.invoke(*args)[1][0]["preview"])
            run.assert_not_called()
            run.return_value = subprocess.CompletedProcess([], 0, b"Queued", b"warning")
            result = self.invoke(*args, "--confirm", body="Open demo")[1][0]
            self.assertEqual(result["status"], "queued")
            self.assertTrue(result["check_desktop"])
            argv = run.call_args.args[0]
            self.assertEqual(
                argv[:-1], ["codex", "queue", "--thread", sid, "--message"]
            )
            self.assertIn("Use Computer Use", argv[-1])
        handle = result["handle"]
        self.assertNotIn("Open demo", (self.g["DATA"] / (handle + ".json")).read_text())
        user = {"content": [{"type": "text", "text": argv[-1]}]}
        answer = {"phase": "final_answer", "text": "sample reply"}
        add("target", "userMessage", user, str(uuid.uuid4()))
        add("wrong", "userMessage", {"content": [{"type": "text", "text": handle}]})
        add("wrong", "agentMessage", answer)
        query = ("desktop-result", handle)
        self.assertEqual(self.invoke(*query)[1][0], {"status": "no_reply_yet"})
        add("target", "userMessage", user)
        add("target", "agentMessage", {"phase": "commentary", "text": "working"})
        add("other", "agentMessage", {"phase": "final_answer", "text": "private"})
        self.assertEqual(self.invoke(*query)[1][0], {"status": "no_reply_yet"})
        add("target", "agentMessage", answer)
        self.assertEqual(
            self.invoke(*query, "--wait")[1][0],
            {"status": "answered", "answer": "sample reply"},
        )
        with self.assertRaises(ValueError):
            self.invoke("follow", handle)
        add(
            "target",
            "userMessage",
            {"content": [{"type": "text", "text": "another user"}]},
        )
        with self.assertRaisesRegex(ValueError, "Mixed"):
            self.invoke(*query)

    def test_desktop_rejects_bad_targets_and_never_resends(self):
        sid, _ = self.desktop_db()
        with patch.object(sys, "platform", "darwin"), patch("subprocess.run") as run:
            for thread in ("latest", "", str(uuid.uuid4())):
                with self.assertRaises(ValueError):
                    self.invoke("desktop", "--thread", thread, "--confirm")
            with patch.dict(os.environ, CODEX_THREAD_ID=sid), self.assertRaises(
                ValueError
            ):
                self.invoke("desktop", "--thread", sid, "--confirm")
            with self.assertRaises(ValueError):
                self.invoke(
                    "desktop", "--thread", sid, "--confirm", body="password=example"
                )
            run.assert_not_called()
            run.side_effect = subprocess.TimeoutExpired("codex", 20)
            with self.assertRaisesRegex(ValueError, "Queue unconfirmed"):
                self.invoke("desktop", "--thread", sid, "--confirm")
            run.assert_called_once()

    def test_desktop_result_wait_and_sensitive_reply(self):
        task = {"kind": "desktop", "client": "codex"}
        with patch.dict(self.g["HISTORY"], desktop_reply=lambda *_: None), patch(
            "time.monotonic", side_effect=[0, 91]
        ):
            self.assertEqual(
                self.g["desktop_result"](task, True), {"status": "no_reply_yet"}
            )
        with patch.dict(self.g["HISTORY"], desktop_reply=lambda *_: "password=example"):
            with self.assertRaisesRegex(ValueError, "sensitive"):
                self.g["desktop_result"](task, False)

    def test_desktop_denied_history_does_not_queue(self):
        with patch.object(sys, "platform", "darwin"), patch("subprocess.run") as run:
            with patch.dict(
                self.g["HISTORY"],
                database=unittest.mock.Mock(side_effect=PermissionError),
            ):
                with self.assertRaisesRegex(
                    ValueError, "Cannot access local Codex data"
                ):
                    self.invoke("desktop", "--thread", str(uuid.uuid4()), "--confirm")
            run.assert_not_called()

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

    def test_single_request_and_list_read_each_record_once(self):
        reads = []
        original = self.g["read"]

        def track(path):
            if path.parent == self.g["DATA"]:
                reads.append(path.stem)
            return original(path)

        with patch.dict(self.g, read=track, ThreadPoolExecutor=None):
            task = self.invoke("ask", "claude")[1][0]
            self.assertEqual(reads, ["claude"])
            os.chdir(self.home)
            other = self.invoke("ask", "claude")[1][0]
            os.chdir(self.folder)
            reads.clear()
            listed = self.invoke("list")[1]
            self.assertEqual([r["handle"] for r in listed], [task["handle"]])
            self.assertCountEqual(reads, [task["handle"], other["handle"]])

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
