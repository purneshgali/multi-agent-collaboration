"""Optional read-only adapters for known local message formats. No bulk directory exports."""

from contextlib import closing, contextmanager
import hashlib
from itertools import islice
import json
from pathlib import Path
import sqlite3
import tempfile


def database(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError("Missing local history.")
    # Closed WAL databases can have no sidecars.
    mode = (
        "?mode=ro"
        if path.with_name(path.name + "-wal").exists()
        else "?mode=ro&immutable=1"
    )
    return closing(sqlite3.connect(path.as_uri() + mode, uri=True, timeout=2))


def desktop_reply(home, record):
    # Queue IDs and user message IDs differ. Match our exact request, then stay
    # inside that turn. Never substitute the thread's most recent answer.
    path = home / ".codex/thread_history_1.sqlite"
    with database(path) as db:
        rows = db.execute(
            "SELECT turn_id, item_json FROM thread_items WHERE thread_id=? "
            "AND item_type='userMessage' AND instr(item_json, ?) > 0",
            (record["session"], record["handle"]),
        )
        matches = []
        for turn, raw in rows:
            parts = json.loads(raw)["content"]
            if len(parts) == 1 and parts[0]["type"] == "text":
                digest = hashlib.sha256(parts[0]["text"].encode()).hexdigest()
                if digest == record["request_hash"]:
                    matches.append(turn)
        if not matches:
            return None
        if len(matches) != 1 or not matches[0]:
            raise ValueError("Ambiguous desktop request. Check the chat.")
        rows = db.execute(
            "SELECT item_type, item_json FROM thread_items WHERE thread_id=? "
            "AND turn_id=? AND item_type IN ('userMessage','agentMessage') "
            "ORDER BY rollout_ordinal",
            (record["session"], matches[0]),
        )
        answers = []
        users = 0
        for kind, raw in rows:
            item = json.loads(raw)
            if kind == "userMessage":
                users += 1
            elif item.get("phase") == "final_answer":
                answers.append(item["text"])
        if users != 1 or len(answers) > 1:
            raise ValueError("Mixed desktop turn. Read it in the app.")
        return answers[0] if answers else None


def codex(home, sid):
    with database(home / ".codex/thread_history_1.sqlite") as db:
        query = """SELECT item_type, item_json FROM thread_items
                   WHERE thread_id=? AND item_type IN ('userMessage','agentMessage')
                   ORDER BY rollout_ordinal"""
        for kind, raw in db.execute(query, (sid,)):
            item = json.loads(raw)
            if kind == "userMessage":
                yield "user", "\n".join(
                    c["text"] for c in item["content"] if c["type"] == "text"
                )
            elif item.get("phase") == "final_answer":
                yield "assistant", item["text"]


def claude(home, sid):
    (path,) = (home / ".claude/projects").glob("*/" + sid + ".jsonl")
    if path.is_symlink() or path.parent.is_symlink():
        raise ValueError("Unexpected history link.")
    with path.open(encoding="utf-8") as log:
        for line in log:
            item = json.loads(line)
            role = item.get("type")
            if role not in ("user", "assistant") or item.get("sessionId") != sid:
                continue
            if any(
                item.get(k)
                for k in (
                    "isMeta",
                    "isSidechain",
                    "isCompactSummary",
                    "sourceToolUseID",
                    "toolUseResult",
                )
            ):
                continue
            message = item["message"]
            if message.get("role") != role:
                continue
            parts = message["content"]
            if isinstance(parts, str):
                yield role, parts
            elif all(p["type"] == "text" for p in parts):
                yield role, "\n".join(p["text"] for p in parts)


def field(blob, wanted):
    # Only decode the selected length-delimited protobuf field. Never search opaque bytes.
    pos = 0

    def number():
        nonlocal pos
        n = 0
        for shift in range(0, 70, 7):
            b = blob[pos]
            pos += 1
            n |= (b & 127) << shift
            if not b & 128:
                return n
        raise ValueError("Invalid number.")

    while pos < len(blob):
        key = number()
        wire = key & 7
        if wire == 0:
            number()
            continue
        size = number() if wire == 2 else {1: 8, 5: 4}[wire]
        if size > len(blob) - pos:
            raise ValueError("Short message.")
        if wire == 2 and key >> 3 == wanted:
            return blob[pos : pos + size]
        pos += size
    return b""


def agy(home, sid):
    path = home / ".gemini/antigravity-cli/conversations" / (sid + ".db")
    with database(path) as db:
        if not db.execute(
            "SELECT 1 FROM trajectory_meta WHERE cascade_id=?", (sid,)
        ).fetchone():
            raise ValueError("Mismatched conversation.")
        query = """SELECT step_type, step_payload FROM steps
                   WHERE step_type IN (14,15) AND status=3 AND step_format=0 ORDER BY idx"""
        for step, raw in db.execute(query):
            # AGY CLI 1.6 local user input and displayed response.
            role, outer, inner = ("user", 19, 2) if step == 14 else ("assistant", 20, 8)
            value = field(field(raw, outer), inner)
            if value:
                yield role, value.decode("utf-8")


def snapshot(record, sensitive, limit=None):
    src = record["source"]
    stream = {"codex": codex, "claude": claude, "agy": agy}[src["client"]](
        Path.home(), src["session"]
    )
    rows = []
    total = 0
    with closing(stream):
        for role, text in islice(stream, limit):
            if (
                not text.strip()
                or sensitive.search(text)
                or text.lstrip().startswith(
                    (
                        "<system-reminder",
                        "<local-command",
                        "<command-",
                        "# AGENTS.md instructions",
                        "Local collaboration request",
                        "/plan Local collaboration request",
                        "/plan Local task transfer",
                        "Local task transfer",
                    )
                )
            ):
                text = "[withheld]"
            line = (
                json.dumps(
                    dict(index=len(rows) + 1, role=role, text=text), ensure_ascii=False
                )
                + "\n"
            )
            total += len(line.encode())
            if total > 512000:
                raise ValueError("History too large. Use a brief.")
            rows.append(line)
    if not rows:
        raise ValueError("No messages.")
    content = "".join(rows)
    return content, dict(
        count=len(rows), digest=hashlib.sha256(content.encode()).hexdigest()
    )


@contextmanager
def share(record, sensitive, enabled):
    if enabled:
        try:
            content, proof = snapshot(record, sensitive)
        except (
            OSError,
            sqlite3.Error,
            LookupError,
            ValueError,
            TypeError,
            AttributeError,
            RuntimeError,
            OverflowError,
        ):
            pass  # Unknown format, missing source or oversized data. Send only the brief.
        else:
            with tempfile.TemporaryDirectory(prefix="agent-history-") as folder:
                path = Path(folder).resolve() / (record["source"]["session"] + ".jsonl")
                path.write_text(content, encoding="utf-8")
                path.chmod(0o400)
                record["history"] = proof
                yield path
            return
    yield None


def lookup(record, sensitive, query, before):
    proof = record["history"]
    text, actual = snapshot(record, sensitive, proof["count"])
    if proof != actual:
        raise ValueError("History changed.")
    rows = [json.loads(line) for line in text.split("\n") if line]
    matches = [
        r
        for r in rows
        if (before is None or r["index"] < before)
        and query.casefold() in r["text"].casefold()
    ]
    return dict(messages=matches[-8:], more=len(matches) > 8)
