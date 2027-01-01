# Installation and lifecycle

Install with Python 3.10+ (`python -m pip install .`). No agent credentials or service accounts are necessary. The CLI manages files only; it does not execute agent instructions or perform scans. The YAML dependency is PyYAML.

## Project defaults

| Agent identifier | Project directory |
| --- | --- |
| `agents` | `.agents/skills` (Codex CLI and OpenCode) |
| `claude` | `.claude/skills` |
| `kiro` | `.kiro/skills` (native Agent Skills) |
| `windsurf` | `.windsurf/skills` (legacy compatible native layout; verify version) |
| `antigravity` | `.agents/skills` |
| `generic` | `bughunter-knowledge` |
| `hermes` | Supply an explicit configured `--dest` or opt in to `--global` |

Use `--target PATH` to choose a project. `--dest PATH` is an override for a single agent only. `--global` explicitly selects personal directories; never combine it with `--dest`. For Windsurf versions with a different global layout specify the documented directory using `--dest`. `--agent all` deduplicates shared destinations, skips Hermes in project mode, and skips unsupported global destinations. It does not attempt to inspect installed applications or automatically activate any skill.

```sh
bughunter install --agent claude --target . --dry-run
bughunter install --agent claude --target .
bughunter doctor --agent claude --target .
bughunter uninstall --agent claude --target . --dry-run
```

`--skill` can select a named entry; the default `--profile review` deliberately limits the installation to review/triage/reporting guidance. The existing full reference library is an explicit opt-in and must be reviewed for authorized use and applicable client permissions. No broader testing permission is implied by installation.

## Safe upgrades and removal

Re-run the identical install command after updating the package. The installer checks every planned file before writing. It refuses unmanaged collisions, modified managed files and symlinked destinations. A checksum manifest tracks unchanged owned files; `doctor` detects drift and missing files. Uninstall only removes files whose hashes still match the manifest and leaves modified and unrelated files untouched. Empty directories may remain. For an old 1.0 installation without a manifest, use a new destination or manually review and move the old files before installing. Never delete a whole shared skills folder. Concurrent filesystem edits are not supported: close other writers while installing. This mechanism is an integrity aid, not tamper-proof security.

## Client documentation and verification limits

- [Agent Skills specification](https://agentskills.io/specification)
- [Claude Code skills](https://code.claude.com/docs/en/skills)
- [Kiro skills](https://kiro.dev/docs/skills/)
- [OpenCode skills](https://opencode.ai/docs/skills/)
- [Google Antigravity skills](https://antigravity.google/docs/skills/)
- [Devin/Windsurf compatibility layout](https://docs.devin.ai/desktop/devin-local/customizations)
- [Hermes skills](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md)

For local verification, check that `doctor` passes, start a new client session, and verify the expected skill appears in the client's skills panel or equivalent. Do not assume discovery means execution; do not grant broad auto-approval to unreviewed skills. The CI tests rendered files, data packages, and installer lifecycle, not real agent activation.
