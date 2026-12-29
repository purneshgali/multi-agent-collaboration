# Set up Multi-Agent Collaboration

Use this guide for setup, checks, updates and removal. For questions, stay read-only. Work on the user's machine with their approval. You can connect other agents even if you aren't one of them. Carry out the steps yourself and leave sign-in and app permission prompts to the user.

## Select the kit

- For setup or update, check the [published releases](https://github.com/purneshgali/multi-agent-collaboration/releases). Use the requested tag, otherwise the most recently published stable release, or the newest published pre-release when none are stable. Exclude drafts. Check all pages and publication dates. Never silently use main.
- Fetch the selected tag from the official repository into a separate folder and verify HEAD against that tag's commit. Report both. Read that version's AGENTS.md before continuing. Older versions may require an installer. If it conflicts with the user's constraints, stop.
- For an explicitly requested local trial, use the supplied kit as-is. Confine all changes to the assigned test folders, substitute the test home for `~` throughout and skip release selection. Never redirect existing app links or copy credentials.
- For checks or removal, use the installed version's guide and private setup notes. If already configured, follow [updates](docs/workspace.md#update) instead of repeating setup.

## Check and propose

1. Check the OS, local filesystem and terminal access. Identify the actual home, project, custom configuration directories, existing links, instructions and skills. Inspect link targets before writing. Check Git for worktree use. Read [file placement](docs/workspace.md) and the selected provider guides. Do not open credentials or unrelated conversations.
2. Check each selected command on the desktop app's PATH and in common user install locations. Verify its version, help and account type. A desktop app may use a different PATH from a terminal. Avoid duplicate installs.
3. Group only unanswered questions. Which apps should share files? Which can receive work, with what model, effort, account and sharing limits? Offer provider defaults. Ask about a specific project or alternate worktree root only when relevant. Offer Computer Use if requested. Explain that shared files can be visible to other local clients.
4. For [desktop follow-ups](skills/workspace-handoff/SKILL.md#follow-up-in-a-desktop-chat), recommend steering the current task. If an app queues by default, show the user how to change it. Leave settings to them and record any preference to queue in `providers.md`.
5. Show one plan covering exact paths, conflicts, missing tools, install sources, any shell changes and live checks that use account quota. Wait for approval before changes. Keep existing approvals within their scope. Stop on ambiguous ownership or unsafe paths. Never replace a user's files or directories just to make links fit.

## Apply

1. Install only missing, approved tools using current official stable instructions for this OS as the local user. Check sources first. No extra runtime or collaboration service is required. Never upgrade existing tools silently. Check version and sign-in again. Leave unusable receivers disabled and say why.
2. Follow [file placement](docs/workspace.md) for shared instructions, skills and optional project files. For Claude Code, [check the skills folder](docs/workspace.md#existing-claude-skills) before writing and use one directory link when safe. Never install a watcher or create per-skill links. Treat Markdown as literal text. Use a file editor or quoted input so backticks and variables cannot run shell commands. Keep a private record of every change. Make the kit independent of its download location.
3. For collaboration, save selected CLI paths, account type, model and effort (or provider defaults), sharing limits and worktree preferences in `~/.agents/providers.md`. Never store credentials. Copy the selected provider guides to `~/.agents/providers/`. Use these same preferences from every app. In a project-only trial, set the private root explicitly in the test instructions instead.

## Check the setup

1. Compare existing files with the backup. Verify the shared folder and [check skill discovery](docs/workspace.md#verify-sharing) separately in each selected app. Report any app limited to lookup by name.
2. For approved live checks, use the current app to ask each selected reviewer to find a discrepancy in a short synthetic example containing a random word. Ask for the word without repeating it. Verify the follow-up used the same session ID.
3. Only if requested, [connect Computer Use](skills/workspace-desktop/SKILL.md). Confirm permission to create visible Codex chats for the selected senders. Test a harmless request from each and verify the reply in that same sending chat. Leave the feature pending if fresh chat creation is unavailable.
4. For approved [desktop checks](skills/workspace-handoff/SKILL.md#open-a-new-chat), first open a blank chat in the test folder without sending anything. Test a separate [handoff](skills/workspace-handoff/SKILL.md#start-a-visible-desktop-task) in each approved receiving app. Check the sidebar, exact folder, shared skill and acceptance. Record which senders can submit directly and which need the user to submit a draft. Keep permission prompts enabled.

Report what worked in each app, what remains untested, where to edit shared files and how to undo changes. If blocked, use the normal one-time approval flow or leave that feature disabled. Never copy credentials, weaken a sandbox or infer desktop success from terminal access. Stop here. The [release tests](docs/verification.md) are for maintainers only.

## Receiver guides

[Codex](providers/codex.md) · [Claude Code](providers/claude.md) · [Antigravity](providers/agy.md)

For another agent such as OpenCode or GitHub Copilot, verify its current instruction and skill locations first. Enable only what passes a fresh-chat check. To add a receiver, document and test its sign-in, restricted invocation, response format and exact resume command before using it with real data.
