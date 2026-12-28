# Multi-Agent Collaboration

Let Claude Code, Codex and Antigravity talk to each other from your preferred desktop app. Use each agent for what it does best without switching apps.

[Ask your agent to set this up](#setup)

## Examples

- **Code review.** Build a feature in Codex and have Claude and Gemini review it independently. Codex checks the feedback, fixes confirmed issues and runs your tests.
- **Research.** Ask Gemini to find gaps in your notes and Claude to turn the findings into a presentation outline.
- **Computer Use.** From Claude Code or Antigravity, ask Codex to check a page in your browser and report back.
- **Handoffs.** Ask Codex to hand a fix to Claude. Follow the work in Claude Desktop’s sidebar, in the same folder with your uncommitted changes. Claude can use your shared skills, run tests and ask you for permission as usual.

### How a review works

> Once you’ve built the feature, ask Claude and Gemini to review it independently in parallel. Fix the issues you can confirm, run the tests and tell me what changed.

```mermaid
flowchart TD
  A["You ask Codex to build a feature"]
  A --> B["Claude reviews it"]
  A --> C["Gemini reviews it"]
  B --> D["Codex checks the feedback, fixes issues,<br/>runs tests and reports back to you"]
  C --> D
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

You can start in any connected app and choose the reviewers. Save a recurring workflow as a shared skill. For a small edit, a single agent is usually enough.

### How to ask Codex to use your computer

> Ask Codex to open the demo reports page with Computer Use and tell me which export formats are available.

```mermaid
flowchart TD
  A["You ask Claude or Antigravity"] --> B["A new Codex chat checks the page<br/>with Computer Use"]
  B --> C["Your original app shows the result"]
  classDef default fill:#E1E1FF,stroke:#C6C6DF,color:#1616CF,rx:16px,ry:16px
```

After a [one-time setup](skills/workspace-desktop/SKILL.md), each request opens a new chat in the Codex sidebar. The answer comes back to the chat where you asked. Say “use the same Codex chat” to continue a previous task. Keep Codex open. A saved chat routes the requests and retains their text, so use non-sensitive tasks. A fresh chat still uses your existing browser profile.

## Setup

Paste this into your local agent. No separate collaboration app is required.

> Follow https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md to set up Multi-Agent Collaboration for me. Ask which agents I want to connect and what they can share. Show me the plan before changing anything. Once I approve, set it up and check that the agents can work together.

Your agent chooses the latest stable release, or the newest pre-release if none is stable. It reuses installed tools and asks before installing anything missing. Allow about five minutes for basic setup when the tools are ready. Downloads, sign-in and desktop checks can take longer.

## How it works

The kit contains Markdown instructions and skills. For reviews and second opinions, your agent calls the other agents through their command-line tools and brings their replies back to you. Requests use your provider accounts and may count toward usage limits.

- Each independent review starts fresh. For follow-ups, your agent saves the session ID privately so you can ask “What would Claude change?” without looking up an ID.
- A [handoff](skills/workspace-handoff/SKILL.md) starts a visible local task in the receiving app. Your agent saves the brief and session references privately. If the sender can’t control that app, it gives you a prompt to submit there. The handoff stays pending until the receiver confirms the folder and accepts the task. You can also explicitly request a background handoff.
- For exact wording, share an approved excerpt from the original chat. The kit doesn’t search private chat databases.
- Keep your instructions in `~/.agents/AGENTS.md` and skills in `~/.agents/skills/`. Change a [presentation format](examples/decision-slides/SKILL.md) once and every linked app uses it. Claude Code [links to the whole folder](docs/workspace.md#existing-claude-skills), so new skills need no background watcher. If a menu looks outdated, open a fresh chat.

## Where it works

Use local sessions with file and terminal access. Examples include Codex desktop, Claude Desktop’s Code tab in Local mode and Antigravity’s This Computer mode. Git is needed for worktrees. Other agents such as OpenCode and GitHub Copilot can use compatible shared files. Check each app separately.

The guides target local macOS workflows. Web, mobile and remote sessions may lack access to the same files or tools. Windows and Linux desktop behavior is unverified. The apps enforce permissions. Skills alone can’t guarantee isolation, delivery or rollback.

## Updates

> Update my Multi-Agent Collaboration setup using https://github.com/purneshgali/multi-agent-collaboration/blob/main/AGENTS.md. Preserve my settings and show me what would change before applying it.

Moving from v0.3.x changes how sessions and desktop replies are tracked. [Review the migration steps](docs/workspace.md#from-v03x) before switching.

[Setup guide](AGENTS.md) · [Shared files and removal](docs/workspace.md) · [Release tests](docs/verification.md)

## Contributing

Fork the repository and open a pull request. Leave out personal files and session data.

## License

[MIT](LICENSE). If you build on this project, a link back is welcome but optional.
