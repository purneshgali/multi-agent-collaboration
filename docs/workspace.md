# Configure a shared workspace

## Choose one place to edit each type of content

Use these defaults only when the user has no equivalent location. The home symbol stands for the target user's home directory. Resolve it locally. Keep home paths out of tracked project files.

| Content | Suggested location | Sharing boundary |
| --- | --- | --- |
| Personal guidance | `~/.agents/AGENTS.md` | This user on this machine |
| Personal skills | `~/.agents/skills/<name>/SKILL.md` | Local clients that discover this directory |
| Project guidance | `<repo>/AGENTS.md` | This checkout and collaborators once committed |
| Subdirectory guidance | `<repo>/<area>/AGENTS.md` | Changes in that area |
| Project skills | `<repo>/.agents/skills/<name>/SKILL.md` | This checkout |
| Worktrees | `<parent>/<repo>-worktrees/<task>` | One Git checkout per task |
| Session references and backups | Private user state directory outside Git | Local user only |

Keep a short pointer in project guidance telling agents when to consult each area's instructions. Clients differ in how they load nested guidance. Document the canonical edit paths in the user's personal guidance. Keep vendor-only actions and permissions scoped to their host.

## Connect the clients

Check installed versions and policies first. These are candidate mappings for local clients. Prefer discovery that already works. Test each mapping before adding another one.

| Client | Personal guidance entry | Project entry | Skills |
| --- | --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | Link the active Codex home’s `AGENTS.md` to the personal source when safe | `AGENTS.md` | Check [native skill discovery](https://learn.chatgpt.com/docs/build-skills) in both shared directories. |
| [Claude Code](https://code.claude.com/docs/en/memory) | Use an import or link from `~/.claude/CLAUDE.md` | Import `@AGENTS.md` from `CLAUDE.md` if needed | Use [per-skill directory links](https://code.claude.com/docs/en/skills) under `.claude/skills/` where needed. Preserve synced and managed entries. |
| [Antigravity](https://antigravity.google/docs/customization-discovery/) | Use a supported global entry such as `~/.gemini/GEMINI.md` | `AGENTS.md` | Check shared discovery first and check for higher-priority name collisions. |

If a file contains existing instructions, preserve them and propose a merge or scoped import. Avoid import cycles and duplicate activation. Never replace a populated skills directory with a link. For an empty project destination, use a relative link only when compatible with the team's platforms.

Claude uses links to personal skill folders. Edits inside an existing folder are visible through its link. For additions, renames or removals, the optional macOS watcher runs `sync`. For manual refresh, run these commands from the kit.

```sh
python3 -I scripts/workspace.py plan
python3 -I scripts/workspace.py sync
```

The helper links direct child directories, even while a skill is being written. Keep only skills there. It skips hidden folders, symlinks and the reserved name `synced`. It preserves existing entries, reports conflicts and removes only obsolete links it created. It never runs a skill. Start a new session to refresh the app's catalog.

## Make a skill portable

Keep `SKILL.md`, references, templates and scripts together in one folder. Include a YAML name and description. Use relative links from that folder, as in [decision-slides](../examples/decision-slides/SKILL.md). Give the agent a useful text result it can produce even without plugins. Document any extra programs, connections and permissions needed for file export. Test each step on each requested surface. A listing in the skill menu proves discovery only.

## Choose the working folder

For research, writing and other file-based tasks, use the selected ordinary folder. Confirm the sender and receiver can read the same files. No branch, Git metadata or copy is required. Use a separate folder for an unrelated task. Inside a Git repository the helper binds the task to the checkout root.

## Resolve a worktree

1. Inspect Git status, branches, registered worktrees and the common Git directory. Identify the primary checkout, even when called from a linked checkout. Read the target project's local guidance.
2. For continuing work, locate the exact branch and reuse its registered checkout after confirming task ownership. Preserve staged, unstaged and untracked changes. If the branch exists without a checkout, attach it without recreating it.
3. For new work, confirm the base and branch name. Resolve the agreed base revision, fetching only as authorized. Check branch and path collisions, including links. Use Git worktree creation with explicit arguments. Serialize simultaneous requests for the same task.
4. Verify the registered absolute path, branch, commit and status. Use that path for later actions. Never force a switch, reset, clean or start an application as part of creation.

The bundled helper requires an external worktree root. For an existing in-repository convention, follow the approved project procedure instead. Verify that Git ignores the directory and tracks none of its contents. Built-in desktop worktree buttons can have separate lifecycle settings. Test that flow independently before promising the same location or retention.

### Use the installed helper

Run from the task's repository. Substitute the approved branch and base. These are separate examples for a new task and a later continuation.

```sh
python3 -I "$HOME/.agents/skills/workspace-task/scripts/worktree.py" new feat/invoices --base origin/main
python3 -I "$HOME/.agents/skills/workspace-task/scripts/worktree.py" continue feat/invoices
```

For a custom external root, add `--root` with its absolute, physical path. The helper reads local refs only. It does not fetch, select a remote-only branch or run an application. Inspect Git errors before retrying, since a failed creation can leave a directory or branch behind.
