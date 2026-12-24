<h1 align="center">stacksync</h1>

<p align="center">
  Single-file, zero-dependency Python CLI that syncs skills, subagents, hooks, and global instructions across AI coding harnesses by copy — never symlinks.
</p>

<p align="center">
  <a href="https://github.com/omdecku/stacksync/actions/workflows/test.yml"><img src="https://img.shields.io/github/actions/workflow/status/omdecku/stacksync/test.yml?style=flat-square&label=tests&color=2ea44f" alt="Tests status"></a>
  <img src="https://img.shields.io/badge/python-3.11%2B%20stdlib-3776ab?style=flat-square" alt="Python 3.11+ stdlib">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-555555?style=flat-square" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#quick-start">Install</a> ·
  <a href="#commands">Commands</a> ·
  <a href="#how-to-customize">Customize</a> ·
  <a href="#folder-structure">Structure</a> ·
  <a href="#license">License</a>
</p>

---

`stacksync` keeps one local hub folder as your source of truth and distributes it safely to Claude Code (multiple profiles), OpenAI Codex, AntiGravity, OpenCode, OpenGhost, project-scoped packs, and any custom harness (Gemini CLI, Cursor, GitHub Copilot, Windsurf, Cline/Roo). Unlike symlink-based managers, it never breaks Windows or multi-profile menus, checks 4-way drift before overwriting, moves replaced files to `~/.stack/trash/`, and gates third-party skill updates behind an explicit diff + SHA-256 hash approval.

- **One-file engine (`stack.py`, Python 3.11+ stdlib only).** `status`, `sync`, `update --report`, `update NAME --approve HASH` — zero npm dependencies, zero telemetry, offline sync.
- **4-way drift protection.** Classifies every target item (`absent`, `current`, `adopt`, `outdated`, `drifted`, `foreign`, `link`). Never writes through symlinks or junctions; refuses to overwrite hand-edited or foreign files unless explicitly forced (`--force ITEM`).
- **Built-in multi-harness converters.** Native support for `claude`, `codex-instr` + `agents-skills`, `antigravity`, `opencode`, `openghost-rules` + `openghost-context`, repo-scoped `project` packs, and declarative `custom` targets with ready-to-uncomment presets for Gemini CLI, Cursor, GitHub Copilot, Windsurf, and Cline/Roo.
- **Review-gated third-party vendoring.** `update NAME` shallow-fetches into `~/.stack/cache/`, prints a diff + heuristic security warnings (`remote-exec`, `credential-read`, `prompt-injection`, `invisible-text`), and vendors only when you pass `--approve <hash>`.

> [!IMPORTANT]
> Every replaced or pruned file is moved to `~/.stack/trash/<timestamp>/<target>/<item>` before writing, so any sync can be undone by copying the previous version back.

## Who this is for

- Solo developers running **2+ AI coding tools** (e.g., Claude Code + Codex + AntiGravity + OpenCode) who want one source of truth for rules and skills.
- Windows and cross-platform users tired of symlink/junction issues in desktop apps and multi-profile setups.
- Security-conscious builders who want offline sync and a review gate before vendoring third-party skills.

## Quick start

Requires **Python 3.11+** (for stdlib `tomllib`) and `git` (only if you use `update` for third-party skills). Tested on Windows and Unix-like systems.

### Install with an AI agent

Paste this into Claude Code, Codex, AntiGravity, or OpenCode:

```text
Clone https://github.com/omdecku/stacksync into ~/stacksync (or a folder I specify).
Run `python -B ~/stacksync/test_stack.py` to verify the self-check passes.
Copy `~/stacksync/targets.example.toml` to `~/.stack/targets.toml`, keep only the targets that match the AI tools installed on this machine, and show me the file before syncing.
Then run `python -B ~/stacksync/stack.py sync --dry-run` and show me the plan. Wait for my approval before running live `sync`.
To update later, run `git -C ~/stacksync pull` and `python -B ~/stacksync/stack.py sync --dry-run`.
```

### By hand

1. Clone the repository:
   ```bash
   git clone https://github.com/omdecku/stacksync.git ~/stacksync
   cd ~/stacksync
   ```
2. Run the self-check:
   ```bash
   python -B test_stack.py
   ```
3. Copy the target config to your per-user state directory and keep only the harnesses you use:
   ```bash
   mkdir -p ~/.stack
   cp targets.example.toml ~/.stack/targets.toml
   ```
4. Preview what will be written (touches nothing):
   ```bash
   python -B stack.py sync --dry-run
   ```
5. Apply the sync:
   ```bash
   python -B stack.py sync
   ```

> [!NOTE]
> On Windows, replace `python -B` with `py -3 -B`. Override `~/.stack` with the `STACK_HOME` environment variable if needed.

## Commands

```bash
python -B stack.py status [--json] [--target NAME]
python -B stack.py sync [--dry-run] [--target NAME] [--force ITEM] [--prune]
python -B stack.py update [--report] [--json]
python -B stack.py update NAME
python -B stack.py update NAME --approve HASH
```

<details>
<summary><b>Supported target converters</b></summary>

- `claude`: skills, subagents, `CLAUDE.md`, surgical hook merge into `settings.json`
- `codex-instr` + `agents-skills`: `AGENTS.md` (with 32 KiB warning), `~/.agents/skills`, surgical hook merge into `hooks.json`
- `antigravity`: managed plugin (`plugin.json`, `rules/AGENTS.md`, converted subagents, `hooks.json` with `PreInvocation` mapping)
- `opencode`: skills, `AGENTS.md`, Claude subagents converted to OpenCode permission maps
- `openghost-rules` + `openghost-context`: surgical merges into `rules.json` and `store/context.json` (instructions + per-model wrappers)
- `project`: repo-scoped skill packs into `.claude/skills` and `.agents/skills`
- `custom`: declarative target (`instructions_file`, `instructions_sources`, `skills_dirs`, `agents_dir`, `max_bytes`) with presets for **Gemini CLI, Cursor, GitHub Copilot, Windsurf, and Cline/Roo**

</details>

## How to customize

- **Instructions:** edit `instructions/core.md` (shared across harnesses) and harness-specific files (`claude.md`, `codex.md`, `antigravity.md`, `opencode.md`, `openghost.md`), then run `sync --dry-run` and `sync`.
- **Own skills:** drop any `SKILL.md` folder into `skills/<name>/` (or `packs/<pack>/<name>/` for project-only packs).
- **Third-party skills:** copy `sources.example.toml` to `sources.toml`, add a `[[skill]]` entry, run `stack.py update <name>` to inspect the diff and warnings, then `stack.py update <name> --approve <hash>`.
- **Other agents (Gemini CLI, Cursor, Copilot, Windsurf, Cline):** uncomment the matching `kind = "custom"` block in `~/.stack/targets.toml` or define your own `instructions_file`, `instructions_sources`, `skills_dirs`, and `agents_dir`.

## Folder structure

```text
stacksync/
├── stack.py                  # Zero-dependency sync CLI (status, sync, update)
├── test_stack.py             # Self-check suite (10 tests, temp folders only)
├── targets.example.toml      # Copy to ~/.stack/targets.toml (built-in + custom presets)
├── sources.example.toml      # Optional: copy to sources.toml to vendor third-party skills
├── hooks.example.toml        # Optional: copy to hooks.toml to sync hub-managed hooks from hooks/
├── openghost-wrappers.toml   # Optional: per-model wrappers for OpenGhost
├── instructions/             # core.md + per-harness addenda (claude, codex, antigravity, opencode, openghost)
├── skills/                   # Your skills (ships with the `stack` self-management skill)
└── .github/workflows/
    └── test.yml              # Runs test_stack.py on push and PR
```

Per-user state (`targets.toml`, `last-sync.json`, `cache/`, `trash/`) lives in `~/.stack/`, outside the hub, so multiple OS users or machines can share one hub folder without colliding.

## License

MIT — see [LICENSE](./LICENSE).
