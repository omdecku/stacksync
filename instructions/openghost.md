## OpenGhost specifics

- Standing instructions in Settings → General (`store/context.json`), hub-managed per-model wrappers (`id` starting with `stack-`, from `openghost-wrappers.toml`), and hub hooks in `~/OpenGhost/rules.json` (`from.kind == "stack"`) are generated from your stacksync hub; edit the hub and run `stack.py sync` instead of editing generated copies directly. Keep `core.md` + this file under OpenGhost's 8,000-char cap.
- Skills load automatically from `~/.agents/skills` first, then `~/.claude/skills`; project `.agents/skills` and `.claude/skills` override user skills. Project instructions come from `AGENTS.md` (32 KB cap), not `CLAUDE.md`.
- Stay in Ask or Auto mode by default; avoid Full access with untrusted repos, MCP JSON, or logged-in browser sessions. Keep secrets and tokens out of prompts, shared Memory, and browser tabs.
- Multi-model compare sends one request per selected model/provider, and synthesis adds another request; verify provider and billing before running paid APIs.
- Use OpenGhost where it beats CLI agents: visual explanations/diagrams, live browser checks, side-by-side comparison, and mini-chat deep dives. Keep threads focused and rely on compaction rather than dumping whole files.
- On Windows, PowerShell is the default shell unless Git Bash is used. Project rules in `.openghost/rules.json` stay gated until trusted by file hash.
