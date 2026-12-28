# Shared files

## File placement

Keep one private root, normally `~/.agents/`, outside all repositories. Restrict it and new session folders to the current user. Don't change existing permissions silently. For a trial, use the assigned private root everywhere, including in installed skill instructions. Never follow unexpected links or write through dangling links.

1. Create missing directories. In `SETUP.md` record the kit version and commit, selected clients, exact new paths, link targets, file checksums, approved backups and any unfinished steps. Update this note as you go. Never store credentials, prompts or replies in it.
2. Start `AGENTS.md` from [the shared template](../templates/AGENTS.md). Preserve existing instructions. Show any proposed merge first, save a private backup, and add only approved, relevant rules. Omit unused features.
3. Copy the selected skill folders into `skills/` with their references. Include [workspace-consult](../skills/workspace-consult/SKILL.md) for reviews and whenever you add [handoffs](../skills/workspace-handoff/SKILL.md). Add [worktrees](../skills/workspace-task/SKILL.md) and [Computer Use](../skills/workspace-desktop/SKILL.md) as requested. Skip identical files. Stop and compare any conflicting names.
4. Use the client’s verified paths. Use the normal interactive terminal approval flow for copying files and making links. If a headless session cannot approve an operation, report exactly what remains and continue in the authorized local app. Never disable permissions. Reuse matching links. Create absent links only. When an app already has its own instructions, compare and agree on an import or merge instead of replacing them. Avoid duplicate instructions and cycles.

| App | Personal instructions link to the shared file | Personal skills |
| --- | --- | --- |
| Codex | `~/.codex/AGENTS.md` | Check discovery in `~/.agents/skills/` |
| Claude Code | `~/.claude/CLAUDE.md` | If absent, link `~/.claude/skills` to the whole shared skills directory. Verify discovery. |
| Antigravity | `~/.gemini/GEMINI.md` | Check discovery in `~/.agents/skills/` |

### Existing Claude skills

Prefer a single directory link for new installs. It makes later additions, edits and renames visible through the same path. Check discovery in a fresh chat.

- If Claude has a real skills directory, inspect every entry, including hidden files. Preserve it by default. Keep the named-skill lookup rule from the template so an agent can use a new skill directly even before it appears in a menu.
- Offer conversion only if the directory is empty or contains exclusively recorded, unchanged links to the corresponding shared folders. Verify ownership, names and targets, and confirm that sharing the entire directory is intended. Never convert a directory with custom files, unrelated links, missing targets or an active sync job.
- With explicit approval, recheck the entries, move the original directory intact to a new private backup outside discovery, then link the vacant path to the shared directory. Record the backup, replaced links and new target in SETUP.md. Retire the old per-skill records. If verification fails or on approved removal, undo only that unchanged link and restore the original directory to a vacant path. Stop on conflicts.
- Otherwise keep individual links. Check for missing links when an agent creates or renames a skill and when asked to sync. Never overwrite a conflict. A skill added outside the apps may be absent from Claude’s menu until this check. No watcher is needed.

For a selected project only, offer [project guidance](../templates/project.md) in `AGENTS.md` and skills under `.agents/skills/`. Claude can import `@AGENTS.md` from `CLAUDE.md` and link `.claude/skills` to `../.agents/skills`. Keep private configuration out of tracked files. Confirm changes with the project owner. Check actual discovery in each local app.

## Update

Use the release selection in [AGENTS.md](../AGENTS.md). Pause active transfers. Compare the new Markdown with the installed copies and the original release. Verify recorded paths, hashes and link destinations. Preview every change. If anything was edited, is missing, points elsewhere or lacks ownership evidence, stop before applying and resolve it with the user. Never downgrade silently.

After approval, back up affected files and the setup note privately. Recheck before each change, replace only unchanged kit-owned files, and preserve personal instructions, custom skills, preferences, sessions and worktrees. Verify links and repeat the [setup checks](../AGENTS.md#check-the-setup) before marking the update complete. On failure, restore only files still matching this update. Report remaining differences and backup paths.

### From v0.3.x

Read the old private `.workspace/installation.json` as data. Verify the original tag, paths, checksums and targets. Preserve the old kit and receipt for rollback. Compare existing skill folders individually. Reuse matching links and approved preferences. Keep legacy records private. Start fresh discussions and reconnect a dedicated desktop chat explicitly. Do not claim old handles work.

If a legacy Claude sync job is active, agree how to replace it before changes. With separate approval unload only the matching recorded job and back up its configuration. Check [existing Claude skills](#existing-claude-skills) before adding any new skill links. Offer the shared lookup rule as an approved merge. Keep the old helpers inactive and backed up. Never run the old updater over the new installation. If the migration cannot be verified, leave the installation intact and offer a separate trial.

## Remove

Preview the recorded changes and wait for approval. Unlink only recorded links whose targets still match. Remove only unchanged kit-owned files and empty directories you created. Restore approved originals from private backups after checking for intervening edits. Recheck the apps. Leave user files, worktrees, tools, sign-ins, sessions and backups alone. Forget a desktop connection only on request.
