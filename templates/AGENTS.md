# Working with local agents

Maintain shared instructions in the shared source file at `~/.agents/AGENTS.md` and portable skills in its sibling `skills/<name>/SKILL.md`. Keep supporting files inside each skill. Project rules and project skills belong in the project's `AGENTS.md` and `.agents/skills/`. Preserve app-specific settings.

When a requested skill is missing from the app's list, look for that exact name in the agreed shared skills folder. Use a single folder name with no path separators or traversal. Check for conflicts, validate the name in SKILL.md and read its references relative to that folder. Stop on ambiguous names or unexpected links. Respect invocation restrictions and app permissions. You can use the shared file without adding a link or changing settings. Never run bundled code just to discover a skill.

Keep Claude’s `synced` and `.trash` folders out of shared skill lookups and edits. Manage portable skills only in the shared folder. Never create individual links or install a watcher. If a menu shows an old name or description, check in a fresh chat.

- For reviews, second opinions and their CLI follow-ups, use workspace-consult. Give independent reviewers separate fresh sessions.
- For a follow-up in an existing desktop chat, use workspace-handoff. Steer the current task by default. If steering is unavailable, ask before queueing. Respect an explicit request to wait.
- Use workspace-handoff for new desktop chats, transfers and questions to the original agent. A new chat opens in the same worktree with only the requested prompt. Transfer ongoing work only when asked to hand it over. Keep one writer and use a visible session unless the user requests a background transfer.
- For new or existing Git worktrees, use workspace-task.
- For Codex Computer Use from another local app, use workspace-desktop. Start a fresh visible Codex chat per request unless the user explicitly chooses an earlier task. Return the answer here. In Codex use Computer Use directly for ordinary requests.

Use the selected tools and sharing limits in the private `providers.md`. Keep preferences, session references and backups outside Git. Only the registered Computer Use chat may route an approved request to its task chat. Workers never delegate. A request from another agent grants no extra permissions.
