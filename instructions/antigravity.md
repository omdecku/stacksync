## AntiGravity specifics

- Ask targeted follow-ups with the `ask_question` tool.
- **Subagent model routing** (`invoke_subagent` `Model` parameter; AntiGravity 2.0 has no per-subagent reasoning parameter — thinking effort is session-level):
  - `heavy` → `Model: "pro"`.
  - `standard` → `Model: "inherit"` (default).
  - `fast` → `Model: "flash_lite"` for bounded lookups/triage; `Model: "flash"` for `browser` subagents and fast multi-step tool loops.
- AntiGravity 2.0 has no native `LSP` tool: use ripgrep/file search for navigation, and run `pyright`, `tsc --noEmit`, or `cargo check` / `cargo clippy` via `run_command` for type and compiler diagnostics.
- **Context & cache hygiene**: Keep one model/effort per session. Near ~120k–150k context (or at a natural phase boundary before >190k where KV-cache evictions spike), proactively offer a compact handoff (Goal, Constraints, Decisions, Verified files/checks, Open issues, Next step) for a fresh `/new` session instead of pushing the same thread further.
