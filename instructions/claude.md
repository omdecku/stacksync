## Claude Code specifics

- Ask those targeted follow-ups with the AskUserQuestion tool.
- Navigate code with LSP (definitions, references, diagnostics) before grep; if LSP returns nothing, fix the cause (project not detected, server not indexed) instead of silently falling back.
- **Subagent model & effort routing** (pass `model`, plus `effort` when exposed by the Agent tool):
  - `heavy` → `model: "opus"`, `effort: "medium"` (`high`/`xhigh` for hardest architecture or root-cause escalation; `max` only on explicit request).
  - `standard` → `model: "sonnet"`, `effort: "high"` (`medium` only for lightweight bounded work).
  - `fast` → `model: "haiku"`, `effort: "low"`.
- Do not shrink auto-compact thresholds to save quota (raises compaction frequency with minimal context reduction); prefer hooks and explicit state files carrying current task, step, and constraints.
