# Share instructions, skills and task folders

## Where to edit

Keep one source for each kind of content. The installer expects standard client folders and supports one optional project per installation.

| Content | Edit here |
| --- | --- |
| Personal instructions | `~/.agents/AGENTS.md` |
| Personal skill | `~/.agents/skills/<name>/SKILL.md` |
| Project instructions | `<project>/AGENTS.md` |
| Project skill | `<project>/.agents/skills/<name>/SKILL.md` |

Keep backups, local paths and session data out of Git. If a subfolder has its own instructions, tell agents when to read them in the project’s `AGENTS.md`. Apps load nested instructions differently.

### How apps find these files

| App | Personal instructions | Project instructions and skills |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | `~/.codex/AGENTS.md` links to the shared file. | Reads `AGENTS.md` and [shared skill folders](https://learn.chatgpt.com/docs/build-skills). |
| [Claude Code](https://code.claude.com/docs/en/memory) | `~/.claude/CLAUDE.md` links to the shared file. | `CLAUDE.md` imports `@AGENTS.md`. The project’s `.claude/skills` links to `../.agents/skills`. |
| [Antigravity](https://antigravity.google/docs/customization-discovery/) | `~/.gemini/GEMINI.md` links to the shared file. | Reads `AGENTS.md` and shared skill folders. Check for another skill with the same name. |

## Existing files

The installer preserves existing shared instructions. If an app already has its own instructions or a skill with the same name, compare the files and ask which content to share. Back up originals privately before any approved move. Keep app-specific rules and permissions separate. Avoid circular imports. Never replace a populated folder with a link.

Setup copies the bundled skills into the shared folder. Updating the kit leaves those copies alone. A newer kit may report differences as conflicts. Use the original kit to check an older installation. Review differences before replacing anything.

## Keep Claude in sync

Claude uses [links to personal skills](https://code.claude.com/docs/en/skills). Edits inside an existing folder are visible through its link. Start a fresh chat to reload the skill.

After adding, renaming or removing a folder, run these commands from the kit unless automatic sync is active.

```sh
python3 -I scripts/workspace.py plan
python3 -I scripts/workspace.py sync
```

Sync links each direct child folder, even before `SKILL.md` exists. Keep only skills there. It skips hidden folders, links and `synced`. It reports conflicts and removes only obsolete links it created. It never runs skill code.

### Automatic sync on macOS

With approval, use `--watch-claude` during setup. Check the job first.

```sh
launchctl print "gui/$(id -u)/local.multi-agent-collaboration.link-skills"
```

If the job is absent, load the file created by this installation. Repeat the check above. Leave unrelated jobs untouched.

```sh
launchctl bootstrap "gui/$(id -u)" "$HOME/Library/LaunchAgents/local.multi-agent-collaboration.link-skills.plist"
```

## Make a skill portable

Give `SKILL.md` a YAML name and description. Keep scripts, templates and references in the same folder. Link to them with relative paths, as [decision-slides](../examples/decision-slides/SKILL.md) does.

Sharing a skill doesn’t grant access to plugins, accounts or export tools. Provide a useful text result when a tool is missing. Check file export separately in each app.

## Git worktrees

For writing or research, use the agreed folder. Both agents need access to it. In Git, the helper uses the checkout root.

1. Check project instructions, status, branches, registered worktrees and the primary checkout. Confirm task ownership. Preserve staged, unstaged and untracked changes.
2. **Continue** an existing local branch in its registered checkout. If it has none, the helper attaches one. Stop if ownership is unclear.
3. **Start** a new branch from an agreed local reference or commit. Fetch only with permission. New worktrees inherit project instructions and skills only if the base commit contains them.
4. Check the returned path, branch, commit and pending changes. Read the new checkout’s instructions. Keep app startup separate.

Run one of these examples from the repository. Substitute the agreed branch and base.

```sh
python3 -I "$HOME/.agents/skills/workspace-task/scripts/worktree.py" new feat/invoices --base origin/main
python3 -I "$HOME/.agents/skills/workspace-task/scripts/worktree.py" continue feat/invoices
```

The default is a sibling folder such as `store-worktrees/feat--invoices` beside `store/`. For another external location, add `--root` with its absolute path. For worktrees inside the repository, follow the project’s own procedure and verify Git ignores the folder. Desktop buttons may use different locations.

The helper serializes worktree changes. On an error, inspect partial branches and folders before retrying. Never force a switch, reset or clean the original checkout.
