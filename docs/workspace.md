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

### Built-in integrations

| App | Personal instructions | Project instructions and skills |
| --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | `~/.codex/AGENTS.md` links to the shared file. | Reads `AGENTS.md` and [shared skill folders](https://learn.chatgpt.com/docs/build-skills). |
| [Claude Code](https://code.claude.com/docs/en/memory) | `~/.claude/CLAUDE.md` links to the shared file. | `CLAUDE.md` imports `@AGENTS.md`. The project’s `.claude/skills` links to `../.agents/skills`. |
| [Antigravity](https://antigravity.google/docs/customization-discovery/) | `~/.gemini/GEMINI.md` links to the shared file. | Reads `AGENTS.md` and shared skill folders. Check for another skill with the same name. |

## Other agents

Check the app’s documentation before changing files. We confirmed that OpenCode found the example skill in both folders. The Copilot example follows its documentation. Check that your app can run the skill and read its supporting files.

| Agent | What you can share |
| --- | --- |
| OpenCode | Use the project’s [`AGENTS.md`](https://opencode.ai/docs/instructions/) and [skills](https://opencode.ai/docs/skills/) in `.agents/skills/` or `~/.agents/skills/`. Its own global instructions normally live in `~/.config/opencode/AGENTS.md`. |
| GitHub Copilot | In VS Code, use [project instructions](https://code.visualstudio.com/docs/agent-customization/custom-instructions) in `AGENTS.md`. Copilot also documents [project and personal skill folders](https://docs.github.com/en/copilot/concepts/customizations/agent-skills). |

1. Start with a folder both apps can open. Check which instruction files and skill folders each reads. Support for project instructions doesn’t imply support for `~/.agents/AGENTS.md`.
2. Show the user what each app will see. With approval, reuse the shared files or add one portable skill, such as [decision-slides](../examples/decision-slides/SKILL.md), to the project’s `.agents/skills/`. Preserve its entire folder. Record manual changes for removal.
3. [Check the result](verification.md#check-shared-files) in each app. Keep unsupported features out of the setup. Shared files alone don’t enable automated reviews, handoffs or access to earlier chats.

## Existing files

The installer preserves existing shared instructions. If an app already has its own instructions or a skill with the same name, compare the files and ask which content to share. Back up originals privately before any approved move. Keep app-specific rules and permissions separate. Avoid circular imports. Never replace a populated folder with a link.

Setup copies the bundled skills and helpers. Downloading a release leaves those copies alone. To [upgrade](../AGENTS.md#upgrade-an-existing-setup), use the new release’s installer. It checks the saved hashes and updates only unchanged files it installed. Personal and project instructions, custom skills, agent preferences, sessions and worktrees stay in place. Manual setups and vendor app updates are separate.

The private installation record is in `~/.agents/.workspace/installation.json`. Backups stay in `~/.agents/.workspace/backup-*/` after upgrades and removal. Keep them private.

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

For writing or research, use the agreed folder. For Git tasks, follow the [worktree skill](../skills/workspace-task/SKILL.md) to create or reuse a checkout. Any agent with permission to run Git can work in that checkout.

- New worktrees inherit project instructions and skills only when the base commit contains them.
- The helper creates worktrees outside the repository. If the project keeps them inside, follow its own procedure and verify Git ignores the folder.
- Desktop worktree buttons may use different locations. Check the path before handing off work.
