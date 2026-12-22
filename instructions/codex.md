## Efficient Codex work

- Work against an explicit acceptance check. When plausible interpretations would change observable behavior, resolve the edge case from project evidence, state the expected behavior before editing, and verify it independently. Ask the user only when the choice remains unresolved and materially changes the outcome. Add independent review or delegation when the task calls for it and the handoff has clear inputs and checks.
- Group independent read-only checks when all outputs can be verified. Use the normal first wait for short, result-dependent calls. For large output, preserve the complete log and report the command exit plus the evidence needed to accept the result.
- Before a meaningful handoff, save verified facts, decision reasons, rejected approaches, and the next step in the active project's existing task state.
- **Subagent model & reasoning routing** (prefer the named profiles in `~/.codex/agents/` so `spawn_agent` pins model + `model_reasoning_effort` instead of inheriting parent effort; never pass `reasoning_effort = "none"` to `gpt-6.2-*`):
  - `heavy` (`heavy` profile) → `gpt-6.2-sol`, `reasoning_effort: "high"` (`xhigh` or `gpt-6.2-astra` `medium`/`high` only for multi-service root-cause or hardest architecture; `max`/`ultra` only on explicit request).
  - `standard` (`standard` profile) → `gpt-6.2-sol`, `reasoning_effort: "medium"` (everyday coding, research, extraction, diff audits).
  - `fast` (`fast` profile) → `gpt-6.2-sol`, `reasoning_effort: "low"`, read-only (bounded lookups, file/symbol scans).
  - `visual` (`visual` profile) → `gpt-6.1-terra`, `reasoning_effort: "medium"`, read-only (UI/visual/browser QA subtasks).
- Do not copy Claude Code manual compaction/summary policies blindly into Codex (optimize model and harness together; start a fresh session with a compact checkpoint on compaction loops).
