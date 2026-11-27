# Install guide

## Prerequisites

- Python 3.9+ (the installer is stdlib-only — no pip dependencies required to run it)
- `pip install -e .` from the repo root, or run it unpackaged: `python -m bughunter.cli ...`

## One command, all agents

```bash
bughunter install --agent all
```

This writes into every agent's path below. Project-scoped agents (Kiro,
Windsurf, the generic pack) install into the **current working directory**
unless you pass `--target`. Global agents (Claude Code, Codex/OpenCode,
Antigravity, Hermes) install into your home directory unless you pass `--dest`.

Run it from the root of whichever project you want the skills attached to —
for a global, always-available copy, run `--target` pointed at a folder you
treat as a permanent workspace.

## Per-agent instructions

### Kiro

```bash
bughunter install --agent kiro --target /path/to/your/project
```

Writes `<target>/.kiro/steering/<skill>.md` (one per skill, `inclusion: auto`)
plus `<target>/.kiro/steering/bughunter-catalog.md` (always-on index).

**Verify:** open the project in Kiro and ask something like *"help me hunt
IDOR on this API"* — Kiro's `disclose_context` mechanism should load
`hunt-idor.md` automatically because its description matches. You can also
manually reference a skill with `#hunt-idor` in chat.

### Claude Code

```bash
bughunter install --agent claude
```

Writes `~/.claude/skills/<skill>/SKILL.md` — Claude Code's native format, no
translation needed.

**Verify:** start a new Claude Code session and describe a target/vuln class
in plain English; the matching skill should auto-load (Claude Code prints
which skills it loaded).

### Codex CLI / OpenCode

```bash
bughunter install --agent agents
```

Writes `~/.agents/skills/<skill>/SKILL.md`, the shared path both Codex CLI
and OpenCode read. Descriptions over 1024 characters are truncated in this
copy only, because Codex hard-rejects longer frontmatter — pass
`--no-truncate` if you don't use Codex and want the full text for OpenCode.

**Verify:** `codex` or `opencode` should list the skills on startup, or load
one automatically when you describe a matching task.

### Windsurf

```bash
bughunter install --agent windsurf --target /path/to/your/project
```

Writes `<target>/.windsurf/rules/<skill>.md` with `trigger: model_decision`
(Cascade decides when to pull a rule into context based on its description).
Each file is capped near Windsurf's per-rule character limit; skills that
would exceed it are trimmed with a pointer back to the full file in this repo.

**Verify:** open Windsurf's Rules panel in the project — you should see 85
rules listed. Ask Cascade about a vulnerability class and check whether the
matching rule shows as activated in its context.

### Google Antigravity

```bash
bughunter install --agent antigravity
```

Writes `~/.gemini/config/skills/<skill>/SKILL.md`.

**Verify:** same approach as Claude Code — describe a target in plain
English and check which skill loaded.

### Hermes Agent

```bash
bughunter install --agent hermes
```

Writes `~/.hermes/skills/<skill>/SKILL.md`.

**Verify:** `hermes skills` should list the bundle.

### Any other agent

```bash
bughunter install --agent generic --target /path/to/your/project
```

Writes `<target>/bughunter-knowledge/skills/<skill>/SKILL.md` plus an
`INDEX.md`. Point your agent's context/system-prompt/RAG configuration at
this folder, or paste individual `SKILL.md` files into chat as needed. Any
agent that reads `AGENTS.md` at a repo root (Codex CLI, Cursor, Jules, Amp,
Factory, and a growing list of others) will also pick up this repository's
root `AGENTS.md` with no install step.

## Updating

Re-run the same `bughunter install` command after pulling updates — every
adapter overwrites its own output cleanly; nothing outside the generated
skill files is touched.

## Uninstalling

Delete the destination directory the adapter wrote to (listed in the command
output after every install) — e.g. `rm -rf ~/.claude/skills/hunt-idor` for a
single skill, or the whole `skills/` subfolder under the agent's path to
remove everything this project installed. There is no shared state or
registry to clean up elsewhere.
