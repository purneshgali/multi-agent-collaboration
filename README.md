# Multi-Agent Collaboration

Let Claude Code, Codex, and Antigravity talk to each other from your preferred desktop app. Use each agent for what it does best without switching apps.

[Ask your agent to set this up →](#setup)

## Examples

- **Code review.** Ask Claude Code and Gemini (through Antigravity) to review a feature you built in Codex.
- **Research.** Have Gemini flag claims in your notes that need more evidence, then ask Claude to turn the notes into a presentation outline.
- **Computer Use.** On macOS, ask Codex to check a page in your browser while you work in Claude Code or Antigravity.
- **Shared instructions and skills.** Create a presentation skill once and use it in all three apps. When your preferred format changes, update the skill in one place.

### Code reviews with Claude and Gemini

Any of the three agents can coordinate a review. Here’s what you could add to a feature request in Codex.

> Once you’ve built the feature, ask Claude and Gemini to review it independently and in parallel. Fix the issues you can confirm, run the tests, and tell me what changed and what passed.

```mermaid
flowchart TD
  A["Codex writes the code"]
  A --> B["Claude reviews it"]
  A --> C["Gemini reviews it"]
  B --> D["Codex fixes issues,<br/>runs tests and reports<br/>back to you"]
  C --> D
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

If you want the same review process for every feature, save it as a [shared skill](docs/workspace.md#make-a-skill-portable) and specify what code the agents can share.

### Codex Computer Use from Claude Code or Antigravity

> Ask Codex to open the demo reports page with Computer Use and tell me which export formats are available.

Keep private details out of Computer Use requests because other programs on your Mac may see the text.

```mermaid
flowchart TD
  A["You ask for help in<br/>Claude or Antigravity"]
  A --> B["Codex checks your app<br/>with Computer Use"]
  B --> C["You get the result<br/>in the same chat"]
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

## Setup

Paste this into the agent you already use. You don’t need a separate collaboration app.

> Follow https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md to set up Multi-Agent Collaboration for me. Ask which agents I want to connect and what they can share. Show me your plan and wait for my approval, then set everything up and check that the agents can work together.

Any local agent with access to GitHub, your files, and a terminal can run setup. It selects the latest stable release (or the newest pre-release if there’s no stable release yet) and asks before installing missing command-line tools.

Basic setup can take **five minutes or less** if the tools are already installed. Downloads, sign-in, and app checks can take longer.

The installer links your chosen apps to [shared instructions and skills](docs/workspace.md#where-to-edit) in `~/.agents/`. Open a new chat to pick up edits and [sync new skill folders with Claude](docs/workspace.md#keep-claude-in-sync).

For Computer Use on macOS, [connect a dedicated Codex chat](docs/collaboration.md#ask-codex-desktop) once and keep Codex open. That chat retains its history and permissions. Codex may ask you to approve access to an app.

## How the agents communicate

A local Python script connects the agents through their [command-line tools (CLIs)](docs/collaboration.md#sign-in). You sign in directly with each provider, and requests may count toward your account limits.

- **Reviews** run in fresh, read-only sessions. Each reviewer sees up to [40,000 characters](docs/collaboration.md#choose-a-command) of approved text or code and can’t browse your project or the web.
- **Follow-ups** use the reviewer’s saved session ID. While you’re in the same folder and on the same commit, you can say “Ask Claude how it would fix the second issue it found.”
- **Handoffs** let another agent [continue in the same folder](docs/collaboration.md#resume-a-handoff) with a summary and a verified session ID. The agent has read-only access unless you allow edits. Sharing earlier messages requires separate approval.

## Requirements and supported platforms

You’ll need Python 3.9+ and Git 2.31+ on the computer where your agents run. Use a local Codex chat, Claude Desktop’s Code tab in Local mode, Antigravity’s This Computer mode, or a terminal. Some sessions appear only in the terminal.

I tested all three agents on macOS and the CLI installers on Linux ARM64. This project doesn’t support web, mobile, or remote sessions. It also doesn’t run natively on Windows, even though Codex offers [Computer Use](https://learn.chatgpt.com/docs/computer-use) there.

[Other agents](docs/workspace.md#other-agents), including OpenCode and GitHub Copilot, can share instructions and skills. Built-in reviews and handoffs support Claude Code, Codex, and Antigravity.

## Updating an existing setup

> Update my Multi-Agent Collaboration setup using https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md and show me what will change. Wait for my approval before applying the update.

Updates preserve your instructions, skills, and settings. If you’ve edited a file that came with the project, the update stops so you can review the differences. Keep the original setup folder until the update succeeds.

[Setup guide](AGENTS.md) · [Shared files](docs/workspace.md) · [Reviews and handoffs](docs/collaboration.md) · [Checks and removal](docs/verification.md)

## Contributing

To suggest a change, fork the repository and open a pull request. Please leave out personal files and session data.

## License

[MIT](LICENSE). If you build on this project, a link back is welcome but optional.
