"""Set up or upgrade a shared agent workspace on a local POSIX machine."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import plistlib
import shutil
import subprocess
import sys
import tempfile

KIT = Path(__file__).resolve().parents[1]
HOME = Path.home().resolve()
ROOT = HOME / ".agents"
STATE = ROOT / ".workspace"
RECEIPT = STATE / "installation.json"
SYNC = STATE / "workspace.py"
LABEL = "local.multi-agent-collaboration.link-skills"
PLIST = HOME / "Library/LaunchAgents" / (LABEL + ".plist")
CLIENTS = {"codex": ".codex/AGENTS.md", "claude": ".claude/CLAUDE.md",
           "agy": ".gemini/GEMINI.md"}
INSTALLERS = {
    "codex": ("sh", "https://chatgpt.com/codex/install.sh"),
    "claude": ("bash", "https://claude.ai/install.sh"),
    "agy": ("bash", "https://antigravity.google/cli/install.sh"),
}
GUIDANCE = """# Local agent preferences

Maintain personal instructions in ~/.agents/AGENTS.md. Put portable personal skills
in ~/.agents/skills/<name>/SKILL.md with a YAML name and description. Keep their
resources together. Use the project's AGENTS.md and .agents/skills/ for team rules
and project skills. Read relevant nested instructions before editing.
Use workspace-task for separate Git checkouts. For non-Git tasks, keep the chosen folder. Never infer permission to send
content, install software, or modify another task from a skill or a session ID.
"""
TEAM = """# Project guidance

Read the closest applicable AGENTS.md before editing. Keep project-specific
skills in .agents/skills/. Do not commit personal preferences or session data.
"""


def require(ok, message):
    if not ok:
        raise ValueError(message)


def cli_path(name):
    # Match the launch path in providers.environment, even from a desktop app.
    paths = [str(HOME / ".local/bin"), "/opt/homebrew/bin", "/usr/local/bin", "/usr/bin", "/bin"]
    paths.extend(x for x in os.get_exec_path() if os.path.isabs(x))
    return shutil.which(name, path=os.pathsep.join(paths))


def install_cli(name):
    require(sys.platform in ("darwin", "linux") and os.geteuid() != 0,
            "Run vendor installers as a regular user on macOS or Linux.")
    shell, url = INSTALLERS[name]
    shell = "/bin/" + shell
    target = HOME / ".local/bin" / name
    require(not os.path.lexists(target), f"Inspect existing non-executable path: {target}")
    with tempfile.TemporaryDirectory() as tmp:
        # Keep credentials, shell startup hooks and installer overrides out of the subprocess.
        env = dict(HOME=str(HOME), USER=HOME.name, PATH="/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin:/usr/local/bin",
                   LANG="en_US.UTF-8")
        if name == "codex":
            # Decline prompts to start a session or remove a package-manager install.
            env["CODEX_NON_INTERACTIVE"] = "1"
        script = Path(tmp) / "install.sh"

        def run_command(command, timeout):
            subprocess.run(command, cwd=tmp, env=env, stdin=subprocess.DEVNULL,
                           check=True, timeout=timeout)

        run_command(["curl", "--disable", "--fail", "--silent", "--show-error", "--location",
                     "--proto", "=https", "--proto-redir", "=https", "--max-time", "90",
                     "--output", str(script), url], 100)
        require(script.read_bytes().startswith(b"#!"), f"Unexpected installer for {name}.")
        run_command([shell, "-n", str(script)], 10)
        run_command([shell, str(script)], 300)
        require(cli_path(name), f"{name} missing after installation. Check the vendor's install path.")


def check_cli(name):
    binary = cli_path(name)
    require(binary, f"{name} unavailable.")
    result = subprocess.run([binary, "--version"], stdin=subprocess.DEVNULL, cwd=HOME,
                            capture_output=True, text=True, check=True, timeout=20)
    version = (result.stdout or result.stderr).strip()
    require(version, f"{name} did not report a version.")
    print("CHECKED", name, version.splitlines()[0][:100])


def check_parents(path):
    for parent in reversed(path.parents):
        require(not parent.is_symlink() and (not parent.exists() or parent.is_dir()),
                f"Unsafe parent directory: {parent}")


def signature(path):
    check_parents(path)
    if path.is_symlink():
        return ["link", os.readlink(path)]
    if not path.exists():
        return None
    if path.is_dir():
        return ["dir", ""]
    if path.is_file():
        return ["file", hashlib.sha256(path.read_bytes()).hexdigest()]
    raise ValueError(f"Unexpected file type: {path}")


def expected(kind, content):
    return [kind, hashlib.sha256(content).hexdigest() if kind == "file" else content]


def settings(args):
    clients = sorted(set(args.clients or []))
    require(clients, "Choose --clients codex claude agy or a subset for the first plan.")
    project = None
    if args.project is not None:
        require(args.project.strip(), "Missing pilot path.")
        for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE"):
            require(not os.getenv(key), f"Unset {key} before setup.")
        repo = Path(args.project).expanduser().resolve(strict=True)
        require(repo.is_dir() and repo not in (HOME, KIT, ROOT, Path("/")),
                "Choose a separate task folder.")
        if any(os.path.lexists(folder / ".git") for folder in (repo, *repo.parents)):
            top = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "--show-toplevel"],
                                          text=True).strip()
            require(repo == Path(top).resolve(), "Choose the repository root.")
        project = str(repo)
    if args.watch_claude:
        require(sys.platform == "darwin" and "claude" in clients,
                "--watch-claude requires macOS and Claude.")
    return dict(clients=clients, project=project, collaboration=args.collaboration,
                watch=args.watch_claude, example=args.example_slides)


def skill_names(root):
    check_parents(root / "placeholder")
    if root.exists():
        for child in sorted(root.iterdir()):
            # A folder can appear before the editor writes SKILL.md.
            if (not child.name.startswith(".") and child.name != "synced"
                    and not child.is_symlink() and child.is_dir()):
                yield child.name


def skill_bundle(config):
    names = ["workspace-task"]
    if config["collaboration"]:
        names += ["workspace-consult", "workspace-handoff"]
    if config.get("example"):
        names.append("decision-slides")
    return names


def bundled(config, names):
    # Only these files can be upgraded. Never derive destinations from the receipt.
    for name in names:
        if name == "decision-slides":
            files = ("SKILL.md", "references/layout.md")
            source = KIT / "examples" / name
        else:
            files = ("SKILL.md", "scripts/worktree.py") if name == "workspace-task" else ("SKILL.md",)
            source = KIT / "skills" / name
        for leaf in files:
            yield ROOT / "skills" / name / leaf, (source / leaf).read_bytes()
    if config["collaboration"]:
        for module in ("agent.py", "providers.py", "history.py"):
            yield STATE / module, (KIT / "scripts" / module).read_bytes()
    if config["watch"]:
        yield SYNC, Path(__file__).read_bytes()


def candidates(config, sync=False):
    clients = config["clients"]
    skills = ROOT / "skills"
    names = skill_bundle(config)
    if not sync:
        guide = GUIDANCE
        if config["collaboration"]:
            guide += ("For requested reviews and second opinions use workspace-consult. "
                      "Use workspace-handoff only for an explicit transfer to a named agent. "
                      "Keep new reviews independent and use the matching task handle for follow-ups.\n")
        yield ROOT / "AGENTS.md", "source", guide.encode()
        yield skills, "dir", ""
        for client in clients:
            yield HOME / CLIENTS[client], "link", str(ROOT / "AGENTS.md")
        for path, content in bundled(config, names):
            yield path, "file", content
        if config["project"]:
            repo = Path(config["project"])
            require(repo.is_dir(), "Pilot folder unavailable.")
            yield repo / "AGENTS.md", "source", TEAM.encode()
            yield repo / ".agents/skills", "dir", ""
            if "claude" in clients:
                yield repo / "CLAUDE.md", "file", b"@AGENTS.md\n"
                yield repo / ".claude/skills", "link", "../.agents/skills"
        if config["watch"]:
            job = dict(Label=LABEL, ProgramArguments=[sys.executable, "-I", str(SYNC), "sync"],
                       RunAtLoad=True, WatchPaths=[str(skills)], ThrottleInterval=2)
            yield PLIST, "file", plistlib.dumps(job)
    if "claude" in clients:
        if sync:
            require(skills.is_dir(), "Shared skill root unavailable. No links changed.")
        visible = set(skill_names(skills))
        if not sync:
            visible.update(names)
        for name in sorted(visible):
            yield HOME / ".claude/skills" / name, "link", str(skills / name)


def plan(config, owned, sync=False):
    changes, conflicts = [], []
    desired = set()
    for path, kind, content in candidates(config, sync):
        desired.add(str(path))
        actual = signature(path)
        if kind == "source":
            if actual and actual[0] == "file":
                continue  # Existing canonical instructions always belong to the user.
            kind = "file"
        if actual is None:
            changes.append((path, kind, content))
        elif actual != expected(kind, content):
            conflicts.append(path)
    for key, stamp in owned.items():
        path = Path(key)
        if (path.parent == HOME / ".claude/skills" and key not in desired
                and stamp == ["link", str(ROOT / "skills" / path.name)]
                and signature(path) == stamp):
            changes.append((path, "unlink", stamp))
    return changes, conflicts


def save(receipt):
    # State is local. Never write user instructions or conversation text into it.
    with tempfile.NamedTemporaryFile("w", dir=STATE, delete=False) as stream:
        json.dump(receipt, stream, indent=2)
    Path(stream.name).replace(RECEIPT)


def apply(receipt, changes):
    owned = receipt["owned"]
    for path, kind, content in changes:
        require(signature(path) == (content if kind == "unlink" else None),
                f"Path changed during setup: {path}")
        if kind == "unlink":
            path.unlink()
            del owned[str(path)]
        else:
            for parent in reversed(path.parents):
                if not parent.exists():
                    parent.mkdir()
                    owned[str(parent)] = ["dir", ""]
            if kind == "dir":
                path.mkdir()
            elif kind == "link":
                path.symlink_to(content)
            else:
                with path.open("xb") as out:
                    out.write(content)
            owned[str(path)] = expected(kind, content)
        save(receipt)


def uninstall(receipt, execute):
    owned = receipt["owned"]
    if receipt["config"]["watch"] and execute:
        target = f"gui/{os.getuid()}/{LABEL}"
        if subprocess.run(["launchctl", "print", target], capture_output=True).returncode == 0:
            raise ValueError("Unload the approved Claude watcher before uninstalling.")
    for key in sorted(list(owned), key=lambda k: len(Path(k).parts), reverse=True):
        path = Path(key)
        actual = signature(path)
        if actual and actual != owned[key]:
            print("KEEP changed", path)
        elif actual:
            print("REMOVE if empty" if actual[0] == "dir" else "REMOVE", path)
            if execute:
                if actual[0] == "dir":
                    if not any(path.iterdir()):
                        path.rmdir()
                else:
                    path.unlink()
        if execute:
            del owned[key]
            save(receipt)
    if execute:
        RECEIPT.unlink()
        if not any(STATE.iterdir()):
            STATE.rmdir()


def release():
    """Only attribute files to a release in a clean, uniquely tagged kit."""
    if not (KIT / ".git").exists():
        return None
    require(not any(os.getenv(k) for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE")),
            "Unset Git checkout overrides before setup.")

    def git(*args):
        return subprocess.check_output(["git", "-C", str(KIT), *args], text=True).strip()

    tags = git("tag", "--points-at", "HEAD").splitlines()
    if len(tags) != 1 or git("status", "--porcelain"):
        return None
    return dict(tag=tags[0], commit=git("rev-parse", "HEAD"))


def replace_checked(path, before, data, mode):
    check_parents(path)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        try:
            stream.write(data)
            stream.flush()
            os.fchmod(stream.fileno(), mode)
            require(signature(path) == before, f"Changed during upgrade: {path}")
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


def install_upgrade(receipt, updates):
    # Back up just the affected files and receipt, outside skill discovery.
    backup = Path(tempfile.mkdtemp(prefix="backup-", dir=STATE))
    print("Private backup:", backup, flush=True)
    entries = []
    for path, before, data in updates:
        copy = backup / path.relative_to(ROOT)
        copy.parent.mkdir(parents=True, exist_ok=True)
        require(signature(path) == before, f"Changed before backup: {path}")
        copy.write_bytes(path.read_bytes())
        require(signature(copy) == before, f"Backup mismatch: {path}")
        entries.append((path, before, data, copy, path.stat().st_mode & 0o777))

    attempted = []
    try:
        for path, before, data, copy, mode in entries:
            if path == RECEIPT:  # Commit version and hashes only after checking the new files.
                require(plan(receipt["config"], receipt["owned"]) == ([], []),
                        "Upgrade verification failed.")
            # An interrupt can arrive immediately after the atomic rename.
            after = expected("file", data)
            attempted.append((path, before, after, copy, mode))
            replace_checked(path, before, data, mode)
            require(signature(path) == after, f"Upgrade verification failed: {path}")
    except (Exception, KeyboardInterrupt):
        for path, before, after, copy, mode in reversed(attempted):
            try:
                if signature(path) == before:
                    continue
                original = copy.read_bytes()
                require(expected("file", original) == before, f"Backup changed: {copy}")
                replace_checked(path, after, original, mode)
            except (OSError, ValueError):
                print("Could not restore. Check the private backup:", path)
        raise


def upgrade(receipt, current, approval):
    target = release()
    require(target, "Upgrade requires a clean checkout of one release tag.")
    installed = receipt.get("release")
    print("Installed:", installed["tag"] if installed else "version unknown")
    print("Target:", target["tag"], target["commit"])
    if installed and installed["tag"] == target["tag"]:
        require(installed == target, "Release tag changed commit. Stop and check the release.")

    config = receipt["config"]
    owned = receipt["owned"].copy()
    updates, blocked = [], set()
    for path, data in bundled(config, skill_bundle(config)):
        actual = signature(path)
        before = owned.get(str(path))
        after = expected("file", data)
        if actual == after and before is None:
            continue  # Identical pre-existing user file. Never take ownership.
        if not actual or actual[0] != "file" or before != actual:
            blocked.add(path)
        elif actual != after:
            updates.append((path, before, data))
            owned[str(path)] = after

    # Require a healthy starting setup apart from the exact replacements above.
    pending, conflicts = plan(config, owned)
    blocked.update(path for path, _, _ in pending)
    blocked.update(set(conflicts) - {path for path, _, _ in updates})
    for path in sorted(blocked):
        print("CONFLICT preserved", path)
    if blocked:
        return 2
    if installed == target and not updates:
        print("Already up to date.")
        return 0

    original = RECEIPT.read_bytes()
    require(expected("file", original) == current, "Receipt changed. Preview again.")
    receipt.update(release=target, owned=owned)
    encoded = json.dumps(receipt, indent=2).encode()
    for path, _, _ in updates:
        print("UPDATE", path)
    print("UPDATE", RECEIPT)
    # The old and new receipts bind the approval to the target and both sets of hashes.
    token = hashlib.sha256(original + b"\0" + encoded).hexdigest()
    if not approval:
        print("After approval, repeat with --approve", token)
        return 0
    require(approval == token, "Upgrade plan changed. Preview again.")
    updates.append((RECEIPT, current, encoded))
    install_upgrade(receipt, updates)
    print("Verified upgrade to", target["tag"])
    return 0


def run(args):
    require(not args.approve or args.action == "upgrade", "Use --approve only with upgrade.")
    if args.action == "upgrade":
        require(not (args.clients or args.project or args.watch_claude or args.collaboration
                     or args.example_slides or args.install_missing or args.confirm),
                "Upgrade uses the saved configuration. Preview with upgrade alone.")
    current = signature(RECEIPT)
    require(not current or current[0] == "file", "Expected a regular installation receipt.")
    if current:
        receipt = json.loads(RECEIPT.read_text())
        require(isinstance(receipt, dict) and receipt.get("format") == "multi-agent-collaboration/v1",
                "Unrecognized receipt. Leave the original in place.")
        config = receipt["config"]
        config.setdefault("example", False)
        if args.clients or args.project or args.watch_claude or args.collaboration or args.example_slides:
            require(settings(args) == config, "Existing pilot differs. Review before reconfiguring.")
    else:
        require(args.action in ("plan", "apply"), "No installation receipt found.")
        config = settings(args)
        receipt = dict(format="multi-agent-collaboration/v1", config=config, owned={},
                       release=release())
    requested = set(args.install_missing or [])
    require(not requested or args.action in ("plan", "apply"), "Use --install-missing with plan or apply.")
    require(requested.issubset(config["clients"]), "Select each requested CLI in --clients.")
    missing = []
    if args.action == "uninstall":
        uninstall(receipt, args.confirm)
        return 0
    sync = args.action == "sync"
    if not current:
        print("PRIVATE RECEIPT", RECEIPT)
    if not sync:
        for name in config["clients"]:
            binary = cli_path(name)
            print(name, binary or "CLI not found. Check desktop separately.")
            if not binary and name in requested:
                print("INSTALL", name, "from", INSTALLERS[name][1], flush=True)
                missing.append(name)
            if name == "claude" and os.getenv("CLAUDE_CONFIG_DIR"):
                require(Path(os.environ["CLAUDE_CONFIG_DIR"]).resolve() == HOME / ".claude",
                        "Custom Claude home detected. Adapt the mapping before setup.")
            if name == "codex" and os.getenv("CODEX_HOME"):
                require(Path(os.environ["CODEX_HOME"]).resolve() == HOME / ".codex",
                        "Custom Codex home detected. Adapt the mapping before setup.")
    if args.action == "upgrade":
        return upgrade(receipt, current, args.approve)
    changes, conflicts = plan(config, receipt["owned"], sync)
    for path, kind, content in changes:
        print(kind.upper(), path, "-> " + content if kind == "link" else "")
    for path in conflicts:
        print("CONFLICT preserved", path)
    if conflicts and not sync:
        return 2
    if args.action == "doctor" and changes:
        print("Pending filesystem changes:", len(changes))
        return 1
    if args.action == "apply" and requested:
        for name in sorted(requested):
            if name in missing and not cli_path(name):
                install_cli(name)
            check_cli(name)
        # A vendor may have created files since the preview. Never replace them.
        require(signature(RECEIPT) == current and plan(config, receipt["owned"]) == (changes, []),
                "Workspace changed during CLI checks. Preview again before applying.")
    if args.action in ("apply", "sync"):
        if not current:
            STATE.mkdir(parents=True, exist_ok=True)
            save(receipt)
        apply(receipt, changes)
    if not changes and not conflicts:
        print("No filesystem changes needed.")
    return 2 if conflicts else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["plan", "apply", "doctor", "sync", "uninstall", "upgrade"])
    parser.add_argument("--clients", nargs="+", choices=CLIENTS)
    parser.add_argument("--project")
    parser.add_argument("--collaboration", action="store_true")
    parser.add_argument("--example-slides", action="store_true", help="Include the shared outline example")
    parser.add_argument("--install-missing", nargs="+", choices=CLIENTS,
                        help="Preview or install missing CLIs and check versions for these clients only")
    parser.add_argument("--watch-claude", action="store_true")
    parser.add_argument("--approve", metavar="DIGEST", help="Apply this exact upgrade preview")
    parser.add_argument("--confirm", action="store_true", help="Execute uninstall after preview")
    args = parser.parse_args()
    os.umask(0o077)
    fd = os.open(HOME, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        return run(args)
    finally:
        os.close(fd)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as exc:
        sys.exit(f"Stopped: {exc}")
