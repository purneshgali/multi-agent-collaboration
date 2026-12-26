---
name: workspace-task
description: Use when the user asks to create a Git worktree or continue a task in an existing local branch’s worktree.
---

Read the project instructions. Check Git status, branches, registered worktrees and ownership. Find the primary checkout in the first entry of `git worktree list --porcelain`.

Confirm the task, branch, base and destination. By default, worktrees sit beside the primary checkout in `<repo>-worktrees/<branch>`. Replace branch slashes with double hyphens. For a different approved external folder, add `--root /absolute/path`.

From the repository, choose one command. Substitute the agreed branch and base. Fetch only with permission.

```sh
python3 -I "$HOME/.agents/skills/workspace-task/scripts/worktree.py" new feat/invoices --base origin/main
python3 -I "$HOME/.agents/skills/workspace-task/scripts/worktree.py" continue feat/invoices
```

Use `new` with a verified local reference or commit. Use `continue` for an existing local branch. It reuses the registered checkout or attaches one if needed.

Stop on missing references, unclear ownership, unexpected changes or path conflicts. Inspect partial results before retrying. Never clean, overwrite or switch the starting checkout.

Report the path, branch, commit and whether there are pending changes. Work from that path and read its instructions. App startup, installs, commits and publishing require separate requests.
