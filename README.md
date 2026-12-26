# Multi-Agent Collaboration

Use the same instructions and skills in Codex, Claude Code and Antigravity. Start a draft in one app, ask another agent for a second opinion, then let a third finish it in the same folder.

**Beta · Not actively maintained.** Try it in a spare folder first.

## Get started

Paste this into any of the three agents on your computer.

> Clone https://github.com/purneshgali/multi-agent-collaboration into a separate folder and read its AGENTS.md. Ask which apps I use and what I want to share. Show me the changes before installing anything. Once I approve, set it up, test each app and show me how to undo it.

Keep one copy of your instructions and skills in `~/.agents/`. Edit a skill once, then open a fresh chat in any connected app. For new skills, Claude needs [automatic or manual sync](docs/workspace.md#keep-claude-in-sync).

## How it works

```mermaid
flowchart TB
  C["Claude Code"]:::client
  X["Codex"]:::client
  A["Antigravity"]:::client
  C --> S["Shared instructions<br/>and skills"]:::shared
  X --> S
  A --> S
  S --> R["Review<br/>Share selected text<br/>Follow up in the same chat"]:::action
  S --> H["Handoff<br/>Share a brief<br/>Keep the same folder"]:::action
  classDef client fill:#183252,stroke:#183252,color:#fff
  classDef shared fill:#E5F6F1,stroke:#237765,color:#124A40
  classDef action fill:#EEF2FF,stroke:#586CA3,color:#20365F
```

## Try it on a proposal

- **“Ask Claude which claims lack evidence.”** Claude reviews the text you agree to share in a fresh session.
- **“Ask Claude to explain its second point.”** Continue the same review.
- **“Let Antigravity finish the draft.”** The first agent stops editing. Antigravity gets a brief and access to the working folder. Sharing the original conversation is optional and off by default.

A second opinion helps when you want someone to challenge an assumption. For a typo, stick with one agent. Each request can use quota and send material to another provider.

## Where it works

- **Setup** requires Python 3.9+ and Git 2.31+. We tested local desktop apps and terminals on macOS, and fresh command-line installs on Linux ARM64.
- **Shared files** work in local apps on the same computer without installing every command-line tool. This setup doesn’t cover web, mobile, remote sessions or native Windows.
- **Automated requests** need a signed-in command-line tool (CLI) for the receiving agent. The sender needs permission to run Python. The session may appear only in the terminal.

[Setup guide](AGENTS.md) · [Shared skills](docs/workspace.md) · [Reviews and handoffs](docs/collaboration.md) · [Check your setup](docs/verification.md) · [Uninstall](docs/verification.md#remove-the-installation)
