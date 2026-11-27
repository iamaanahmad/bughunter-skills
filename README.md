<div align="center">

# 🐛 bughunter-skills

### The Agentic Bug Hunter knowledge pack — one skill source, every AI coding agent

**Bug bounty skills for AI agents.** 85 structured `SKILL.md` files covering web & API
vulnerability classes, enterprise attack chains, recon/OSINT, and reporting discipline —
installable natively into **Kiro, Claude Code, Codex CLI, OpenCode, Windsurf, Google
Antigravity, Hermes Agent**, and any agent that reads plain Markdown or the open
[AGENTS.md](https://agents.md) standard.

[![License: MIT](https://img.shields.io/badge/license-MIT-brightgreen.svg)](LICENSE)
[![CI](https://github.com/iamaanahmad/bughunter-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/iamaanahmad/bughunter-skills/actions/workflows/ci.yml)
[![Skills](https://img.shields.io/badge/skills-85-blue.svg)](skills/)
[![Agents supported](https://img.shields.io/badge/agents-7-orange.svg)](#how-each-agent-loads-it)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](pyproject.toml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-ff69b4.svg)](CONTRIBUTING.md)

[Quickstart](#quickstart) · [What's inside](#whats-inside) · [Supported agents](#how-each-agent-loads-it) · [Install guide](INSTALL.md) · [Contributing](CONTRIBUTING.md)

</div>

---

## Why this exists

Most "AI bug bounty" skill bundles are built for one agent and treat everyone
else as an afterthought. **bughunter-skills** is a **bug bounty agent** toolkit
built agent-agnostic from the ground up: every skill is plain Markdown with a
small YAML header, so the same **Claude bug bounty skills**-style content
loads natively wherever you work — Kiro's steering files, Claude Code's skill
loader, Codex CLI, OpenCode, Windsurf's rules engine, Google Antigravity, or
Hermes Agent — generated from one canonical source by a single cross-platform
installer.

If you're searching for an **agentic bug hunter**, a **Claude bug bounty
skills** pack, a **bug bounty AI Claude skills** bundle, or general
**bug bounty skills GitHub** / **bug bounty agent GitHub** resources — this is
built to be that, minus the single-agent lock-in.

## What's inside

| Category | # | Examples |
|---|---|---|
| Hunt — web/API vulnerability classes | 58 | XSS, SQLi, SSRF, IDOR, LFI, SSTI, XXE, CSRF, CORS, GraphQL, JWT |
| Enterprise platform attack chains | 10 | M365/Entra, Okta, vCenter, enterprise VPNs, APK/iOS pipelines |
| Reporting & validation | 7 | triage-validation (7-Question Gate), evidence-hygiene, report-writing |
| Recon & OSINT | 5 | web2-recon, offensive-osint, osint-methodology, recon-scope-triage |
| Methodology & mindset | 5 | bb-methodology (master orchestrator), redteam-mindset |

Each skill is a self-contained `SKILL.md`: attack-surface signals, step-by-step
hunting methodology, payloads and bypass tables, root-cause analysis, and
cross-references to the skills it chains with. Browse the full set in
[`skills/`](skills/), or run `bughunter list` once installed.

## Scope

**In scope:** bug bounty hunting, web/API pentesting, external red-team
initial access against internet-facing enterprise estate, cloud misconfig,
recon/OSINT, and reporting — against targets you're authorized to test.

**Out of scope (by design):** internal Active Directory attacks, C2
frameworks, post-exploitation/lateral movement, AV/EDR evasion, binary
exploitation. See `skills/redteam-mindset/SKILL.md` and `commands/scope.md`
for the operating discipline.

This is a knowledge base, not an exploit tool — it teaches methodology and
gives an agent the context to apply it. You are responsible for only using
it against assets you have explicit authorization to test.

---

## Quickstart

```bash
git clone https://github.com/iamaanahmad/bughunter-skills.git
cd bughunter-skills
pip install -e .
```

Install into every agent you have, auto-detected destinations:

```bash
bughunter install --agent all
```

Or target one agent explicitly:

```bash
bughunter install --agent kiro --target .          # this project's .kiro/steering/
bughunter install --agent claude                    # ~/.claude/skills/
bughunter install --agent agents                    # ~/.agents/skills/ (Codex CLI + OpenCode)
bughunter install --agent windsurf --target .       # this project's .windsurf/rules/
bughunter install --agent antigravity               # ~/.gemini/config/skills/
bughunter install --agent hermes                    # ~/.hermes/skills/
bughunter install --agent generic --target .        # bughunter-knowledge/ — point any other agent here
```

See **[INSTALL.md](INSTALL.md)** for per-agent verification steps and what
each adapter actually writes.

## How each agent loads it

| Agent | Loads from | Adapter behavior |
|---|---|---|
| **Kiro** | `<project>/.kiro/steering/*.md` | One steering file per skill, `inclusion: auto` (loads on description match via `disclose_context`) + a catalog index file |
| **Claude Code** | `~/.claude/skills/<name>/SKILL.md` | Verbatim copy — native format |
| **Codex CLI / OpenCode** | `~/.agents/skills/<name>/SKILL.md` | Verbatim, except descriptions >1024 chars are truncated (Codex hard-rejects over-length) |
| **Windsurf** | `<project>/.windsurf/rules/*.md` | One rule per skill, `trigger: model_decision`, capped near Windsurf's per-file size limit |
| **Google Antigravity** | `~/.gemini/config/skills/<name>/SKILL.md` | Verbatim copy |
| **Hermes Agent** | `~/.hermes/skills/<name>/SKILL.md` | Verbatim copy |
| **Any other agent** | `<project>/bughunter-knowledge/` or `AGENTS.md` | Flat folder of plain Markdown + an index — point the agent's context/RAG config at it, or read `AGENTS.md` at the repo root |

All seven generated formats come from the same 85 `skills/*/SKILL.md` files —
edit a skill once and reinstall to update every agent.

## CLI reference

```bash
bughunter install --agent <name|all> [--target DIR] [--dest DIR] [--skills-dir DIR] [--no-truncate]
bughunter list [--skills-dir DIR]
bughunter lint [paths...]
```

- `--target` — project root for project-scoped agents (Kiro, Windsurf, generic). Defaults to the current directory.
- `--dest` — override the computed destination directory outright.
- `--no-truncate` — keep full descriptions in the Codex/OpenCode copy (risks Codex rejecting a skill over 1024 chars).

## Quality gate

```bash
bughunter lint          # structure, frontmatter, client-identifier denylist, secret scan
```

Zero errors required before any contribution merges. CI runs this lint plus
the full test suite plus a live install smoke test across Ubuntu and Windows
on every push. See [CONTRIBUTING.md](CONTRIBUTING.md).

## FAQ

**Is this an exploit tool?** No. It's a knowledge base — methodology, payload
patterns, and bypass tables an agent reads before acting. You still need
authorization to test anything.

**Does it work without the CLI?** Yes — any agent that reads Markdown can be
pointed straight at `skills/`, or at the root [`AGENTS.md`](AGENTS.md) if it
follows that convention.

**Can I add my own skills?** Yes — see [CONTRIBUTING.md](CONTRIBUTING.md) for
the `SKILL.md` structure and the lint rules new skills must pass.

## License

MIT — see [LICENSE](LICENSE) and [NOTICE](NOTICE) for third-party content terms.

---

<div align="center">

**Keywords:** agentic bug hunter · bug bounty skills github · bug bounty agent github ·
claude bug bounty skills · bug bounty ai claude skills · kiro bug bounty skills ·
ai bug bounty automation · agent skills security · red team ai agent

</div>
