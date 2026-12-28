---
name: workspace-task
description: Create or continue a Git worktree in the agreed location, or update an existing Multi-Agent Collaboration setup.
---

For a setup update, follow the release selection and update guidance in [AGENTS.md](https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md). Skip the Git steps below.

1. Read applicable instructions. Inspect `git status --short --branch`, `git branch -a`, `git worktree list --porcelain` and `git rev-parse --path-format=absolute --git-common-dir`. Find the primary checkout in the first entry. Confirm task, owner, branch and base. Validate the branch with `git check-ref-format --branch BRANCH`. Reject options, ref expressions and path traversal. Pass literal, safely quoted arguments.
2. For an existing task, reuse its registered checkout wherever it lives after verifying ownership. Preserve pending work. Skip to verification. Never create a second writer.
3. Use the agreed worktree root or a sibling of the primary checkout named `<repo>-worktrees`. Replace branch slashes with double hyphens for the folder name. Check physical paths. Reject symlinks, existing or registered destinations and collisions. Keep the root outside the repo unless the user explicitly chose a folder inside the primary checkout. In that case, run `git check-ignore -q --no-index -- ROOT/` and `git ls-files -- ROOT/` there with the relative folder name. Proceed only if both succeed, the folder is ignored and no files are tracked.
4. For a new branch verify it is unused. Resolve the base to a commit, fetching only with permission. For a remote-only branch verify its upstream before creating a tracking branch. Reserve the destination by exclusively creating an empty directory. Stop if another agent won the race. Use `git worktree add -b BRANCH PATH COMMIT` for a new branch or `git worktree add PATH BRANCH` for an existing local branch.
5. Verify the path, common Git directory, branch, HEAD and status. A new checkout should be clean. Report the path, branch, commit and pending changes. Work there using its own instructions. Never switch or clean the original checkout. Keep installs, startup, commits and publishing separate.
