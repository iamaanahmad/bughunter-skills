# Changelog

## 1.0.0 — initial release

- 85-skill bug-hunting knowledge base (`skills/`), 16 workflow references
  (`commands/`), and disclosed-report reference material
  (`docs/disclosed-reports/`) covering web/API vulnerability classes,
  enterprise platform attack chains, recon/OSINT, and reporting discipline.
- A stdlib-only, cross-platform Python installer (`bughunter` CLI) — one
  tool, no bash/PowerShell script pair.
- Adapters generating native formats for Kiro (`.kiro/steering/`),
  Claude Code (`~/.claude/skills/`), Codex CLI + OpenCode
  (`~/.agents/skills/`), Windsurf (`.windsurf/rules/`), Google Antigravity
  (`~/.gemini/config/skills/`), and Hermes Agent (`~/.hermes/skills/`) from
  the single canonical `skills/` source.
- A generic adapter + root `AGENTS.md` for any other agent, following the
  open AGENTS.md convention.
- A quality/safety lint gate (`bughunter lint`) — frontmatter structure
  checks, client-identifier denylist, real-secret scan.
- A test suite (`tests/`) covering skill discovery and every adapter.
- CI (GitHub Actions) running lint, tests, and a live install smoke test
  across Ubuntu and Windows on every push.
