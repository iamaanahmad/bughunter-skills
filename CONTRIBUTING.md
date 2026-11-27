# Contributing

## Adding or editing a skill

1. Each skill lives at `skills/<name>/SKILL.md`. `<name>` must match the
   `name:` frontmatter field exactly, lowercase-hyphenated (`^[a-z0-9-]+$`).
2. Frontmatter requires `name`, `description` (≤ 1024 chars — Codex CLI hard
   rejects longer), and `sources` (provenance: `community`, `public_research`,
   `github`, `hackerone_public`, etc). `hunt-*` skills also require
   `report_count` (use `0` if not built from a counted report corpus).
3. Keep the body agent-neutral — no Claude-specific, Kiro-specific, etc.
   formatting inside `SKILL.md`. Per-agent rendering lives only in
   `bughunter/adapters.py`.
4. Cross-reference related skills under a `## Related Skills & Chains`
   section when a finding commonly chains into another vulnerability class.
5. Run the lint gate before committing:

   ```bash
   bughunter lint
   ```

   Must report 0 errors. Warnings (e.g. body line-count guideline) don't
   block a merge but should be addressed when reasonable.

## Hard rule: no real client/engagement identifiers

Never commit a real client name, engagement codename, or target identifier
into `skills/`, `docs/`, or anywhere in this repo. `bughunter lint` checks
submitted text against `bughunter/.identifier-denylist.sha256` (hashed, so
the denylist itself never contains plaintext names) — add a hash there via
a PR if you need to extend it, rather than committing the plaintext.

## Adding a new agent adapter

1. Add a function to `bughunter/adapters.py` following the existing pattern:
   `(skills: list[Skill], dest: str) -> int`. Keep it pure — read `Skill`
   objects, write files, return a count. Don't mutate `skills/`.
2. Wire it into `bughunter/cli.py`'s `cmd_install` dispatch and `ALL_AGENTS`.
3. Document the agent's native load path and verification steps in
   `INSTALL.md`, and add a row to the table in `README.md`.
4. Add a test in `tests/` that runs the adapter against a temp directory and
   asserts the expected file count/shape (see `tests/test_adapters.py` for
   the pattern).

## Running tests

```bash
python -m unittest discover -s tests -v
```

## Code of conduct

Be direct, cite real sources, and keep this knowledge base useful for
defensive and authorized offensive work only. PRs that add unauthorized-access
tooling, malware, or anything outside the stated scope (see README's Scope
section) will be declined.
