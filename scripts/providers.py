"""CLI adapters. No prompts on the command line, no guessed sessions or model substitution."""

import json
import os
from pathlib import Path
import subprocess

SESSION_ENV = {
    "codex": "CODEX_THREAD_ID",
    "claude": "CLAUDE_CODE_SESSION_ID",
    "agy": "ANTIGRAVITY_CONVERSATION_ID",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def environment():
    # Use the local client's login. Do not pass API keys or parent session IDs.
    home = Path.home()
    paths = [
        str(home / ".local/bin"),
        "/opt/homebrew/bin",
        "/usr/local/bin",
        "/usr/bin",
        "/bin",
    ]
    paths.extend(x for x in os.get_exec_path() if os.path.isabs(x))
    return dict(
        HOME=str(home),
        USER=home.name,
        PATH=os.pathsep.join(dict.fromkeys(paths)),
        LANG="en_US.UTF-8",
        DISABLE_AUTOUPDATER="1",
        AGENT_COLLAB_WORKER="1",
    )


def login(client, cwd):
    if client == "agy":
        path = Path.home() / ".gemini/antigravity-cli/settings.json"
        prefs = json.loads(path.read_text()) if path.is_file() else {}
        require(
            not any(
                prefs.get(k) for k in ("modelProvider", "customModelsConfig", "gcp")
            ),
            "Unsupported AGY provider configuration.",
        )
        return
    cmd = (
        ["codex", "login", "status"]
        if client == "codex"
        else ["claude", "auth", "status", "--json"]
    )
    result = subprocess.run(
        cmd,
        cwd=cwd,
        env=environment(),
        input="",
        text=True,
        capture_output=True,
        timeout=20,
    )
    require(result.returncode == 0, "Check the client's local login.")
    if client == "codex":
        require(
            "Logged in using ChatGPT" in result.stdout + result.stderr,
            "Expected ChatGPT login.",
        )
    else:
        auth = json.loads(result.stdout)
        require(
            auth.get("authMethod") == "claude.ai"
            and auth.get("apiProvider") == "firstParty",
            "Expected a first-party Claude login.",
        )


def build(
    client, route, prompt, transfer=False, edit=False, resume=None, extra=None, git=True
):
    require(
        not (edit and not transfer) and not (transfer and resume),
        "Invalid session mode.",
    )
    model, effort = route["model"], route["effort"]
    flags = ["--model", model, "--effort", effort]
    additional = ["--add-dir", str(extra)] if extra else []
    if client == "codex":
        cmd = [
            "codex",
            "exec",
            "--sandbox",
            "workspace-write" if edit else "read-only",
            "-c",
            'approval_policy="never"',
            "-c",
            'web_search="disabled"',
            "--model",
            model,
            "-c",
            f'model_reasoning_effort="{effort}"',
        ]
        if not git or not transfer:
            cmd += ["--skip-git-repo-check"]
        disabled = ["multi_agent", "apps", "hooks", "plugins", "image_generation"]
        if not transfer:
            cmd += ["--ignore-user-config", "--enable", "skip_host_skill_discovery"]
            disabled += ["shell_tool", "view_image"]
        else:
            cmd += ["--json", "--ignore-user-config"]
        for flag in disabled:
            cmd += ["--disable", flag]
        if resume:
            cmd += ["resume", resume]
        return cmd + ["-"], prompt
    if client == "claude":
        tools = "Read,Grep,Glob,Edit,Write" if edit else "Read,Grep,Glob"
        cmd = [
            "claude",
            *additional,
            *flags,
            "--strict-mcp-config",
            "--output-format",
            "json",
            "--permission-mode",
            "acceptEdits" if edit else "plan",
        ]
        if resume:
            cmd += ["--resume", resume]
        if not transfer:
            cmd += ["--safe-mode", "--restricted"]
        return cmd + ["-p", "--tools", tools if transfer else ""], prompt
    require(client == "agy", "Unsupported provider.")
    deny = ["command", "mcp", "read_url", "execute_url"]
    if not edit:
        deny.append("write_file")
    if not transfer:
        deny.append("read_file")
    settings = dict(
        useG1Credits=False,
        allowNonWorkspaceAccess=False,
        permissions=dict(deny=[name + "(*)" for name in deny]),
    )
    if not transfer:
        settings["toolPermission"] = "request-review"
    cmd = [
        "agy",
        *additional,
        *flags,
        "--no-server",
        "--mode",
        "accept-edits" if edit else "plan",
        "--sandbox",
        "--settings",
        json.dumps(settings),
        "--input-format",
        "stream-json",
        "--output-format",
        "stream-json",
    ]
    if resume:
        cmd += ["--conversation", resume]
    return cmd, json.dumps({"event": "user", "message": {"content": prompt}}) + "\n"


def parse(client, route, proc, transfer, resume):
    require(
        proc.returncode == 0,
        f"{client} exited {proc.returncode}. Check login, limits and model.",
    )
    model = route["model"]
    if client == "claude":
        data = json.loads(proc.stdout)
        require(
            not data.get("is_error") and list(data["modelUsage"]) == [model],
            "Unexpected Claude model or failed response.",
        )
        return data["session_id"], data["result"]
    if client == "codex" and not transfer:
        # Plain exec reports the effective route and sandbox in its startup banner.
        header = proc.stderr.partition("\nuser\n")[0].splitlines()
        require(
            {
                f"model: {model}",
                "provider: openai",
                "approval: never",
                "sandbox: read-only",
                "reasoning effort: " + route["effort"],
            }.issubset(header),
            "Codex did not confirm the requested read-only configuration.",
        )
        sessions = [
            line.split(": ", 1)[1] for line in header if line.startswith("session id: ")
        ]
        require(len(sessions) == 1, "Missing or ambiguous Codex session.")
        return sessions[0], proc.stdout
    events = [json.loads(line) for line in proc.stdout.splitlines() if line.strip()]
    if client == "codex":
        sessions = [e["thread_id"] for e in events if e.get("type") == "thread.started"]
        messages = [
            e["item"]["text"]
            for e in events
            if e.get("type") == "item.completed"
            and e["item"]["type"] == "agent_message"
        ]
        require(
            len(sessions) == 1 and messages and events[-1]["type"] == "turn.completed",
            "Incomplete Codex turn.",
        )
        return sessions[0], messages[-1]
    start, final = events[0], events[-1]["result"]
    require(
        start["init"]["model"] == model
        and start["conversation_id"] == final["conversation_id"]
        and final["status"] == "SUCCESS"
        and not final.get("denied_actions"),
        "AGY did not confirm model, session and successful execution.",
    )
    if not transfer:
        require(
            start["init"].get("permission_mode") == "request-review"
            and (final["num_turns"] > 1 if resume else final["num_turns"] == 1)
            and not any(
                e.get("step_update", {}).get("step_type") in ("tool", "subagent")
                for e in events
            ),
            "Unexpected AGY tools or conversation state.",
        )
    return final["conversation_id"], final["response"]


def launch(
    client,
    route,
    prompt,
    cwd,
    *,
    transfer=False,
    edit=False,
    resume=None,
    extra=None,
    git=True,
):
    login(client, cwd)
    argv, data = build(client, route, prompt, transfer, edit, resume, extra, git)
    proc = subprocess.run(
        argv,
        env=environment(),
        cwd=cwd,
        input=data,
        text=True,
        capture_output=True,
        timeout=900 if transfer else 300,
    )
    return parse(client, route, proc, transfer, resume)


def resume_command(client, sid):
    return [
        client,
        {"claude": "--resume", "codex": "resume", "agy": "--conversation"}[client],
        sid,
    ]
