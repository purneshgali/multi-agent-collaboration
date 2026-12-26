---
name: workspace-consult
description: Use when the user requests an independent review, a second opinion or a follow-up with Claude Code, Codex or Antigravity (Gemini).
---

Run from the task folder. Use `claude` for Claude, `codex` for Codex and `agy` for Antigravity or Gemini. Check defaults with `python3 -I ~/.agents/.workspace/agent.py status`. Use the saved model and effort. Never silently switch agents or models.

The reviewer starts in an empty folder. Supply the question and the approved excerpt or diff, up to 40,000 characters. Omit credentials, private logs, unrelated details and full conversations. If sharing permissions are unclear, ask first.

Choose one operation. Use only the requested recipients and send text through standard input.

```sh
python3 -I ~/.agents/.workspace/agent.py review claude agy <<'BRIEF'
Find contradictions in this excerpt. The event begins at noon. The same event begins at 5 pm.
BRIEF

python3 -I ~/.agents/.workspace/agent.py ask codex <<'QUESTION'
Does "delivery within a week" make clear whether weekends count?
QUESTION

python3 -I ~/.agents/.workspace/agent.py follow HANDLE <<'QUESTION'
What wording would resolve your second concern?
QUESTION
```

Reviews and new questions start fresh. For a follow-up, replace `HANDLE` with the original task reference. Run `python3 -I ~/.agents/.workspace/agent.py list` in the original folder if needed. Match the task and reviewer. Ask if several fit. Never guess by recency. Start fresh if the Git revision, model or effort changed.

Check each JSON result. Verify findings, explain disagreements and report failures separately. Keep the task references for follow-ups. A review grants no permission to edit, publish, message others or delegate.
