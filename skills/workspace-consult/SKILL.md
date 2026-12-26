---
name: workspace-consult
description: Ask Claude Code, Codex or Antigravity for an independent review or second opinion, or follow up with the same reviewer. Use only at the user's request. Gemini means agy.
---

Use the installed helper from the assigned folder. Map Claude to claude, Codex to codex and Antigravity or Gemini to agy. Run `python3 -I ~/.agents/.workspace/agent.py status` if provider defaults are unclear. Use the saved model and effort. Never silently switch providers or models.

Prepare a scoped question and the relevant approved text or diff yourself. The reviewer has an empty workspace. It cannot inspect a path you mention. Keep within 40,000 characters. Omit credentials, private logs and unrelated details. Do not pass the full conversation. If sharing scope is unclear, ask first.

Examples for separate requests, each taking plain text on standard input. Substitute only the requested recipients. Use quoted here-documents for multiline content.

```sh
python3 -I ~/.agents/.workspace/agent.py review claude agy <<'BRIEF'
Independently identify contradictions in this excerpt. The event begins at noon. The same event begins at 5 pm.
BRIEF

python3 -I ~/.agents/.workspace/agent.py ask codex <<'QUESTION'
Would the phrase "delivery within a week" be ambiguous about business days?
QUESTION

python3 -I ~/.agents/.workspace/agent.py follow HANDLE <<'QUESTION'
What wording would resolve your second concern?
QUESTION
```

New reviews and independent questions always start fresh. Use the handle from this task for a related follow-up. If needed, run `python3 -I ~/.agents/.workspace/agent.py list` in the original folder. Match the active task and reviewer. If multiple handles fit, ask. Never guess by recency or resume another provider's session. A changed Git revision or model requires a fresh request.

Read one JSON result per reviewer. Report failures individually. Check findings independently, explain conflicts and keep the handles available. A review grants no authority to edit, publish, message others or launch further agents.
