# Multi-Agent Collaboration

This project lets Claude Code, Codex, and Antigravity talk to each other from your preferred desktop app. The agent you’re working with can ask the others for help and share their replies in the same chat.

You don’t need a separate collaboration app. If Python, Git, and your agents’ command-line tools are already installed, [your agent can handle basic setup](#setup) in **five minutes or less**.

## Examples

- **Code review.** Ask Codex and Gemini (through Antigravity) to review a feature you built in Claude Code.
- **Research.** Have Gemini flag claims in your notes that need more evidence, then ask Claude to turn the notes into a [presentation outline](examples/decision-slides/SKILL.md).
- **Computer Use.** From Claude Code or Antigravity, ask Codex to try a checkout flow in your browser.

### Code reviews with Claude and Gemini

Any of the three agents can coordinate a review. If you start in Codex, you can include the review in your feature request.

> Once you’ve built the feature, ask Claude and Gemini to review it independently and in parallel. Fix the issues you can confirm, run the tests, and tell me what changed and what passed.

```mermaid
flowchart TD
  A["Codex writes the code"]
  A --> B["Claude reviews the code"]
  A --> C["Gemini reviews the code"]
  B --> D["Codex checks both reviews"]
  C --> D
  D --> E["Codex fixes issues,<br/>runs tests and replies<br/>in your original chat"]
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

If you want the same review process for every feature, save it as a [shared skill](docs/workspace.md#make-a-skill-portable) and specify what code the agents can share.

### Asking Codex to use your browser or desktop apps

On macOS, [connect a dedicated Codex chat](docs/collaboration.md#ask-codex-desktop) once and leave Codex open. You can then request Computer Use from Claude Code or Antigravity without providing a session ID.

> Ask Codex to open the reports page with Computer Use and tell me which export formats are available.

```mermaid
flowchart TD
  A["Claude or Antigravity<br/>sends your request to<br/>your saved Codex chat"]
  A --> B["Codex uses the browser<br/>or desktop app"]
  B --> C["Claude or Antigravity<br/>returns the result<br/>in your original chat"]
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

Codex may ask you to approve access to an app. The dedicated chat keeps its own conversation history and permissions.

## Setup

Paste this into any local agent that can access GitHub, edit files, and run commands. For example, you can ask Codex to connect Claude Code and Antigravity without adding Codex to the setup.

> Follow https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md and use the recommended release. Ask which agents I want to connect, what they can share, and whether I want reviews, handoffs, or Computer Use. Show me the plan and wait for my approval, then run the setup, check each app, and explain how to undo it.

The five-minute estimate covers creating shared files and configuring the helpers. Installing missing tools, signing in, resolving conflicts, and testing each app can take longer.

## How the agents communicate

A local Python script connects the agents through their [command-line tools (CLIs)](docs/collaboration.md#sign-in). Your agent can install missing CLIs with your approval and save your model preferences. You sign in directly with each provider, and requests may count toward your account limits.

- **Reviews** run in fresh, read-only sessions. Reviewers can see the text or code you approve, but they can’t browse the web.
- **Follow-ups** use the reviewer’s saved session ID. While you’re in the same folder and on the same commit, you can say “Ask Claude how it would fix the second issue it found.”
- **Handoffs** let another agent [continue in the same folder](docs/collaboration.md#resume-a-handoff) with a summary and a verified session ID. Sharing earlier messages requires separate approval.

## Requirements and supported platforms

You’ll need Python 3.9+ and Git 2.31+ on the computer where your agents run. Use a local Codex chat, Claude Desktop’s Code tab in Local mode, Antigravity’s This Computer mode, or a terminal. Some sessions appear only in the terminal.

I tested all three agents on macOS and the CLI installers on Linux ARM64. The [Computer Use](https://learn.chatgpt.com/docs/computer-use) integration requires macOS, even though Codex also offers the feature on Windows. This project doesn’t support native Windows or sessions on the web, on mobile devices, or on remote machines.

## Sharing instructions and skills

You can [edit shared instructions and skills in one place](docs/workspace.md#where-to-edit). Open a new chat to pick up changes, and [sync new skill folders with Claude](docs/workspace.md#keep-claude-in-sync).

[Other agents](docs/workspace.md#other-agents), including OpenCode and GitHub Copilot, can use shared files. The built-in review and handoff tools support Claude Code, Codex, and Antigravity.

## Updating an existing setup

> Update my Multi-Agent Collaboration setup using https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md and show me what will change. Wait for my approval before applying the update.

Updates preserve your instructions, skills, and settings. If you’ve edited a file that came with the project, the update stops so you can review the differences. Keep the original setup folder until the update succeeds.

[Setup guide](AGENTS.md) · [Shared files](docs/workspace.md) · [Reviews and handoffs](docs/collaboration.md) · [Checks and removal](docs/verification.md)

## Contributing

To suggest a change, fork the repository and open a pull request. Please leave out personal files and session data.

## License

[MIT](LICENSE). If you build on this project, a link back is welcome but optional.
