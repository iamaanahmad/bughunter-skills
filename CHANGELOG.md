# Changelog

## 1.0.0 — initial release

- Ported the 85-skill bug-hunting knowledge base (`skills/`), 16 workflow
  references (`commands/`), and disclosed-report reference material
  (`docs/disclosed-reports/`) from
  [Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter).
- New: a from-scratch, stdlib-only Python installer (`bughunter` CLI)
  replacing the upstream bash/PowerShell script pair with one cross-platform
  tool.
- New: adapters generating native formats for Kiro (`.kiro/steering/`),
  Claude Code (`~/.claude/skills/`), Codex CLI + OpenCode
  (`~/.agents/skills/`), Windsurf (`.windsurf/rules/`), Google Antigravity
  (`~/.gemini/config/skills/`), and Hermes Agent (`~/.hermes/skills/`) from
  the single canonical `skills/` source.
- New: a generic adapter + root `AGENTS.md` for any other agent, following
  the open AGENTS.md convention.
- Ported the quality/safety lint gate (`bughunter lint`) — frontmatter
  structure checks, client-identifier denylist, real-secret scan.
- Added a test suite (`tests/`) covering skill discovery and every adapter.

<!-- CI trigger: initial Actions run -->
