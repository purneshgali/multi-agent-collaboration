# Shared files

## File placement

Keep one private root, normally `~/.agents/`, outside all repositories. Restrict it and new session folders to the current user. Don't change existing permissions silently. For a trial, use the assigned private root everywhere, including in installed skill instructions. Never follow unexpected links or write through dangling links.

1. Create the private root and its `skills/` directory if absent. In `SETUP.md` record the kit version and commit, selected clients, exact new paths, link targets, file checksums, approved backups and any unfinished steps. Update this note as you go. Never store credentials, prompts or replies in it.
2. Start `AGENTS.md` from [the shared template](../templates/AGENTS.md). Preserve existing instructions. Show any proposed merge first, save a private backup, and add only approved, relevant rules. Omit unused features.
3. For Claude, [follow the directory link steps](#existing-claude-skills) before copying skills.
4. Copy the selected skill folders into `skills/` with their references. Include [workspace-consult](../skills/workspace-consult/SKILL.md) for reviews and whenever you add [handoffs](../skills/workspace-handoff/SKILL.md). Add [worktrees](../skills/workspace-task/SKILL.md) and [Computer Use](../skills/workspace-desktop/SKILL.md) as requested. Skip identical files. Stop and compare any conflicting names.
5. Use the client’s verified paths. Use the normal interactive terminal approval flow for copying files and making links. If a headless session cannot approve an operation, report exactly what remains and continue in the authorized local app. Never disable permissions. Reuse matching links. Create absent links only. When an app already has its own instructions, compare and agree on an import or merge instead of replacing them. Avoid duplicate instructions and cycles.

| App | Personal instructions link to the shared file | Personal skills |
| --- | --- | --- |
| Codex | `~/.codex/AGENTS.md` | Check discovery in `~/.agents/skills/` |
| Claude Code | `~/.claude/CLAUDE.md` | Follow [the directory link steps](#existing-claude-skills) for `~/.claude/skills` |
| Antigravity | `~/.gemini/GEMINI.md` | Check discovery in `~/.agents/skills/` |

### Existing Claude skills

Use one directory link from `~/.claude/skills` to `~/.agents/skills`. Substitute the verified paths for custom locations. No watcher is needed.

**Before approval**, inspect both paths, hidden entries, link targets and existing sync jobs. Explain that Claude can store synced and deleted skills under the shared path where other local clients can read them. Include any moves, job changes and Codex settings in the plan.

| Claude skills path | Action |
| --- | --- |
| Missing | Create the link if the shared folder has no conflicting `synced` or `.trash` entries. |
| Already linked to the shared folder | Reuse it. Preserve Claude’s managed folders. |
| Empty directory or only verified entries | Offer the conversion below. Verify every individual link against its record and same-name target. Allow only Claude’s own real `synced` and `.trash` directories alongside them. |
| Other contents, conflicts or user prefers separate folders | Leave the folder intact. Offer [lookup by name](../templates/AGENTS.md). New skills may be missing from Claude’s menu. |

Stop conversion on unknown or dangling links, unexpected links inside managed folders or any destination collision. Stop before changing skills if a job is unverified or would continue writing individual links. For separate folders, skip conversion and check lookup by name.

**After approval**, apply the selected action in this order.

1. Pause skill writes. Back up affected directories, link targets, settings, setup notes and any watcher files privately outside discovery. Verify the backup. If replacing a watcher, check its recorded identity, arguments and files, then unload it and confirm it stopped.
2. Recheck the inventory. For conversion, move the original Claude directory intact to a vacant private path. Move its managed folders intact to the vacant matching paths in the shared folder. Record each move and its inverse in `SETUP.md`.
3. For a new link or conversion, create the link only at a vacant Claude path. Leave existing matching links intact. [Verify sharing](#verify-sharing) after placing the skills.

### Verify sharing

- Compare existing files with the backup. For linked setups, confirm both paths resolve to the same directory. For separate folders, test exact-name lookup.
- Keep `synced` and `.trash` out of shared skill edits and lookups. If Codex discovers skills under those folders, [disable only those paths](https://learn.chatgpt.com/docs/build-skills#enable-or-disable-local-codex-skills) with approval. Back up the active `config.toml`. Use one `[[skills.config]]` entry per absolute `SKILL.md` path with `enabled = false`. Preserve other settings, skip matches and stop on conflicts. Restart Codex with permission and verify. This controls discovery only. Recheck after Claude syncs new skills.
- With approval, add a uniquely named disposable skill. Edit its content, rename the folder and skill together, then delete only the test copy. Verify each change in the selected apps. Try fresh chats if lists are stale. Check menu discovery separately from file access.
- Only after checks pass, archive any paused watcher’s verified helper and startup file outside active paths. Confirm it stays unloaded. Keep any old individual links in the backup and mark their records inactive.

### Undo a conversion

On failure or approved removal, reverse only recorded changes. Check each path first and stop on conflicts. Preserve any links that predated setup.

1. Move aside only an unchanged directory link created by setup. Return the current managed folders to the saved directory and restore it to the vacant Claude path. If there was no previous directory, preserve any new managed folders in a real Claude directory.
2. Keep later shared skills and settings. Remove only unchanged exclusions added by setup. Restore the saved watcher files and prior job state only after verifying the original layout. Check the apps again.

### Project files

For a selected project only, offer [project guidance](../templates/project.md) in `AGENTS.md` and skills under `.agents/skills/`. Claude can import `@AGENTS.md` from `CLAUDE.md` and link `.claude/skills` to `../.agents/skills`. Keep private configuration out of tracked files. Confirm changes with the project owner. Check actual discovery in each local app.

## Update

Use the release selection in [AGENTS.md](../AGENTS.md). Pause active transfers. For existing Claude setups, [check the folder and any watcher](#existing-claude-skills) before editing skills. Offer to replace old per-skill maintenance rules with the current [shared template](../templates/AGENTS.md) guidance. Compare the new Markdown with the installed copies and the original release. Verify recorded paths, hashes and link destinations. Preview every change. If anything was edited, is missing, points elsewhere or lacks ownership evidence, stop before applying and resolve it with the user. Never downgrade silently.

After approval, back up affected files and the setup note privately. Recheck before each change, replace only unchanged kit-owned files, and preserve personal instructions, custom skills, preferences, sessions and worktrees. Verify links and repeat the [setup checks](../AGENTS.md#check-the-setup) before marking the update complete. On failure, restore only files still matching this update. Report remaining differences and backup paths.

### Existing Computer Use connection

An older connection runs tasks in the saved chat itself. Before enabling [fresh chats](../skills/workspace-desktop/SKILL.md#connect-once), finish pending requests and back up the connection. Confirm the user wants that chat to route requests and can create sidebar tasks in the selected local project. Record the project and approved senders. Replace any old instruction to execute every request in the same chat. Verify each sender before switching. On failure, preserve the backup and report the blocked route. Never quietly reuse an older task.

### From v0.3.x

Read the old private `.workspace/installation.json` as data. Verify the original tag, paths, checksums and targets. Preserve the old kit and receipt for rollback. Compare existing skill folders individually. Reuse matching links and approved preferences. Keep legacy records private. Start fresh discussions and reconnect a dedicated desktop chat explicitly. Do not claim old handles work.

For a legacy Claude watcher, verify the job and helper against the receipt and follow the [conversion steps](#existing-claude-skills). Never run the old updater over the new installation. If the migration cannot be verified, leave the installation intact and offer a separate trial.

## Remove

Preview the recorded changes and wait for approval. [Undo any Claude directory link created by setup](#undo-a-conversion) before removing shared files. Unlink only remaining recorded links whose targets still match. Remove only unchanged kit-owned files and empty directories you created. Restore approved originals from private backups after checking for intervening edits. Recheck the apps. Leave user files, worktrees, tools, sign-ins, sessions and backups alone. Forget a desktop connection only on request.
