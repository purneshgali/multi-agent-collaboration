---
name: workspace-task
description: Start an isolated task or continue an existing local branch in its registered Git worktree. Use on explicit checkout requests.
---

Read the project's instructions. Check Git status, branches, worktrees and ownership before changing anything. Resolve the primary checkout from the first entry of `git worktree list --porcelain`. Prefer its sibling `<repo>-worktrees/<branch>`, with slashes replaced by double hyphens. Respect a different approved external root using `--root /absolute/path`.

Confirm branch and base from project policy or user preference. Refresh a remote base only when authorized. Announce the resolved task, checkout and base. From any checkout, invoke the bundled script using its full path relative to this skill.

```sh
python3 -I scripts/worktree.py new feat/invoices --base origin/main
python3 -I scripts/worktree.py continue feat/invoices
```

These are examples of separate operations. Use the actual branch and a verified local base ref or commit. For an existing branch always use continue. The helper attaches only local branches. Stop on missing refs, mismatched ownership, unexpected dirty state or collisions. Inspect any partial creation before retrying. Never clean, overwrite or switch the starting checkout.

Report the returned path, branch, commit and dirty flag. Use that checkout explicitly. Read its own instructions. Leave startup, installs, commits and publishing to separate requests.
