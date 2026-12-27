# Multi-Agent Collaboration

**Stay in one desktop chat. Use each app for what it does best.**

Start in Claude Code or Antigravity. Ask Codex to test a page with [Computer Use](docs/collaboration.md#ask-codex-desktop) and bring the result back to the same chat.

> Ask Codex in thread THREAD_ID to open the reports page in my browser. Can I see the Export button at phone width without scrolling?

This workflow uses the macOS helper on `main`, which isn’t in the default v0.2.0 release. Replace `THREAD_ID` with the ID of a dedicated local Codex chat and keep Codex open. You may need to approve app access.

## Build and review a feature

Codex, Claude Code or Antigravity can lead. Here’s one way to start in Codex.

> Add CSV export to the reports page. Ask Claude Code and Antigravity (Gemini) to review the changes independently and in parallel. Check their feedback, fix the issues you confirm, run the tests and report back here.

```mermaid
flowchart TD
  B["You ask for CSV export<br/>Codex writes the code"]
  B --> C["Claude reviews the code"]
  B --> D["Gemini reviews the code"]
  C --> E["Codex checks both reviews"]
  D --> E
  E --> F["Codex fixes issues,<br/>runs tests and replies<br/>in your original chat"]
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

Want this on every feature? Save the request as a [shared instruction or skill](docs/workspace.md#where-to-edit) and specify what code the agents may share. Otherwise, ask for reviews when you need them.

## Try it beyond code

- **Research.** In Codex, ask Gemini to read your notes and flag claims that need stronger evidence.
- **Presentations.** Use the [presentation skill](examples/decision-slides/SKILL.md) to outline a talk. Ask Claude to challenge the recommendation and Codex to spot questions the audience might ask.

You can [write your own skill](docs/workspace.md#make-a-skill-portable) to choose who does what and how the results come together.

## Get started

This is a personal experiment. I don’t actively maintain it. Try it in a spare folder first.

Paste this into a local agent that can read files and run commands.

> Read https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md and follow its release selection and setup instructions. Help me connect my agents for reviews and handoffs. Ask which agents I use and what I want to share. Show me the plan and wait for approval. Then apply it, check each app and explain how to undo setup.

## How it works

- **Connect the agents.** Your desktop app runs Python locally to contact the other agents. Each agent you want to contact needs its [command-line tool (CLI)](docs/collaboration.md#sign-in) installed and signed in. The setup agent can help you install missing CLIs and save model preferences.
- **Ask for a review.** Your agent sends only the text or code changes you approve. Each reviewer starts in a fresh, read-only session. It can review supplied material but can’t browse the web or run Gemini Deep Research. Requests can use your account quota.
- **Ask a follow-up.** The helper saves the session IDs returned by the CLIs. On the same code revision, you can say “Ask Claude how to handle quotes inside a field” to continue that review.
- **Hand off a task.** With a verified source session ID, another agent can [continue in the same folder](docs/collaboration.md#resume-a-handoff) using a brief. Sharing earlier messages requires separate approval.

## Where it works

- On the same computer, use a local Codex thread, Claude Desktop’s Code tab in Local mode or Antigravity’s This Computer mode. You can also start in a terminal. Some sessions appear only in the terminal.
- Setup requires Python 3.9+ and Git 2.31+. We tested the three built-in integrations on macOS and fresh CLI installs on Linux ARM64. Web, mobile and remote sessions aren’t supported.
- I tested the desktop helper only on macOS, which it currently requires. [Computer Use](https://learn.chatgpt.com/docs/computer-use) is available on Windows, but this kit doesn’t run there natively.
- You can [share instructions and skills with other agents](docs/workspace.md#other-agents), including OpenCode and GitHub Copilot. Built-in reviews and handoffs support Codex, Claude Code and Antigravity.
- Edit a shared skill once and open a new chat. Claude needs [sync](docs/workspace.md#keep-claude-in-sync) for new skill folders.

## Update an existing setup

> Update my Multi-Agent Collaboration setup. Follow https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md and show me the changes before applying them.

Updates preserve your instructions, personal skills and settings. If you edited a bundled file, the upgrade stops so you can review it. Keep the setup folder until the update succeeds.

[Setup guide](AGENTS.md) · [Shared files](docs/workspace.md) · [Reviews and handoffs](docs/collaboration.md) · [Checks and removal](docs/verification.md)

## Contributing

Fork the repository and open a pull request. The maintainer reviews and merges changes. Keep personal files and session data out of submissions.

## License

[MIT](LICENSE). If you build on this project, a link back is appreciated and optional.
