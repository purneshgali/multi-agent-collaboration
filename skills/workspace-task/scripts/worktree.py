"""Find or create one checkout per branch. Use only local refs and explicit bases."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys


def git(*args, cwd=None, missing=False):
    proc = subprocess.run(["git", *args], cwd=cwd, text=True, capture_output=True)
    if missing and proc.returncode == 1:
        return None
    if proc.returncode:
        raise ValueError(f"git {args[0]} failed. Check the repository and refs.")
    return proc.stdout.rstrip("\n")


def check(ok, message):
    if not ok:
        raise ValueError(message)


def run(opts):
    branch = opts.branch
    check(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._/-]*", branch), "Invalid branch.")
    git("check-ref-format", "refs/heads/" + branch)
    git("status", "--short", "--branch")
    git("branch", "-a")
    raw = git("worktree", "list", "--porcelain", "-z")
    entries = [dict(line.partition(" ")[::2] for line in block.split("\0"))
               for block in raw.strip("\0").split("\0\0")]
    primary = Path(entries[0]["worktree"])
    check(primary.is_dir() and "bare" not in entries[0], "Need a primary checkout.")
    local = "refs/heads/" + branch
    found = next((e for e in entries if e.get("branch") == local), None)
    expected = None
    if found:
        check(opts.action == "continue", "Branch already in use. Verify ownership before continuing.")
        path = Path(found["worktree"])
        state = "existing"
    else:
        root = primary.with_name(primary.name + "-worktrees")
        if opts.root:
            root = Path(opts.root).expanduser()
        check(root.is_absolute() and root.resolve() == root, "Use a physical absolute root.")
        check(primary != root and primary not in root.parents,
              "Choose a worktree root outside the primary checkout.")
        path = root / branch.replace("/", "--")
        check(not os.path.lexists(path) and all(str(path) != e["worktree"] for e in entries),
              "Destination occupied or registered.")
        exists = git("show-ref", "--verify", "--quiet", local, missing=True) is not None
        if opts.action == "new":
            check(not exists, "Branch exists. Use continue.")
            expected = git("rev-parse", "--verify", "--end-of-options", opts.base + "^{commit}")
            args = ["-b", branch, str(path), expected]
        else:
            check(exists, "No local branch. Verify and attach the intended remote branch first.")
            expected = git("rev-parse", "--verify", local + "^{commit}")
            args = [str(path), branch]
        path.mkdir(parents=True)
        git("worktree", "add", *args, cwd=primary)
        state = "created" if opts.action == "new" else "attached"
    check(path.is_dir() and Path(git("rev-parse", "--show-toplevel", cwd=path)).resolve() == path,
          "Checkout unavailable.")
    check(git("symbolic-ref", "HEAD", cwd=path) == local, "Checkout branch mismatch.")
    check(git("rev-parse", "--path-format=absolute", "--git-common-dir", cwd=path)
          == git("rev-parse", "--path-format=absolute", "--git-common-dir"), "Different repository.")
    commit = git("rev-parse", "HEAD", cwd=path)
    check(not expected or expected == commit, "Unexpected checkout revision.")
    print(json.dumps(dict(state=state, path=str(path), branch=branch, head=commit,
                          dirty=bool(git("status", "--porcelain", cwd=path)))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["new", "continue"])
    parser.add_argument("branch")
    parser.add_argument("--base")
    parser.add_argument("--root")
    opts = parser.parse_args()
    check(bool(opts.base) == (opts.action == "new"), "Supply --base only for new branches.")
    check(not any(os.getenv(k) for k in ("GIT_DIR", "GIT_COMMON_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")),
          "Remove Git path overrides.")
    common = git("rev-parse", "--path-format=absolute", "--git-common-dir")
    fd = os.open(common, os.O_RDONLY)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        run(opts)
    finally:
        os.close(fd)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
