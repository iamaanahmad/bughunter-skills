# bughunter-skills

> One bug-hunting knowledge base, every coding agent. **85 skills** · 16 workflow
> references · **enterprise + web vulnerability coverage** · a single installer
> that loads the same content natively into **Kiro, Claude Code, Codex CLI,
> OpenCode, Windsurf, Google Antigravity, Hermes Agent**, and any other agent
> that reads plain Markdown or the open [AGENTS.md](https://agents.md) standard.

The knowledge — methodology, payloads, bypass tables, disclosed-report
patterns, chain templates, severity/triage discipline — is ported from
[Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) by
Sachin Sharma (see [NOTICE](NOTICE) for full attribution) and repackaged
around a vendor-neutral core so it isn't locked to one agent's plugin format.

---

## Why a separate project

The upstream bundle is excellent but Claude-Code-shaped: a plugin manifest,
Claude-specific slash commands, and an install script pair (bash + PowerShell)
that treats every other agent as a secondary target. `bughunter-skills` makes
the opposite trade:

- **One canonical source.** `skills/<name>/SKILL.md` — plain Markdown + YAML
  frontmatter, the open [Agent Skills](https://docs.claude.com/en/docs/claude-code/skills)
  format. No per-agent copy is hand-maintained; every agent's version is
  *generated* from this source by `bughunter/adapters.py`.
- **One installer, one language.** A small stdlib-only Python CLI
  (`bughunter install`) replaces the bash/PowerShell script pair and runs
  identically on Windows, macOS, and Linux.
- **No agent treated as an afterthought.** Kiro and Windsurf are project-local
  (steering files / rules directories, not a home-directory drop), so the
  installer supports a `--target <path>` project install, not just global
  home-dir installs.
- **A root `AGENTS.md`.** Agents that follow the open AGENTS.md convention
  (Codex CLI, Cursor, Jules, Amp, Factory, and others) get usable guidance
  the moment they open the repo — no install step at all.

## What's inside

| Category | # | Examples |
|---|---|---|
| Hunt — web/API vulnerability classes | 58 | XSS, SQLi, SSRF, IDOR, LFI, SSTI, XXE, CSRF, CORS, GraphQL, JWT |
| Enterprise platform attack chains | 10 | M365/Entra, Okta, vCenter, enterprise VPNs, APK/iOS pipelines |
| Reporting & validation | 7 | triage-validation (7-Question Gate), evidence-hygiene, report-writing |
| Recon & OSINT | 5 | web2-recon, offensive-osint, osint-methodology, recon-scope-triage |
| Methodology & mindset | 5 | bb-methodology (master orchestrator), redteam-mindset |

Full list: `bughunter list`, or browse `skills/`.

## Scope

**In scope:** bug bounty hunting, web/API pentesting, external red-team
initial access against internet-facing enterprise estate, cloud misconfig,
recon/OSINT, and reporting — against targets you're authorized to test.

**Out of scope (by design):** internal Active Directory attacks, C2
frameworks, post-exploitation/lateral movement, AV/EDR evasion, binary
exploitation. See `skills/redteam-mindset/SKILL.md` and
`commands/scope.md` for the operating discipline.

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

All six generated formats come from the same 85 `skills/*/SKILL.md` files —
editing a skill once and reinstalling updates every agent.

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

Zero errors required before any contribution merges. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Knowledge base: [Sachin Sharma](https://www.linkedin.com/in/sachinsharma8080/) via
[Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) (MIT). See [NOTICE](NOTICE).
