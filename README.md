# Bughunter Skills

**Portable, scope-aware skills for authorized security review across AI coding agents.**

Bughunter Skills makes one reviewed Markdown knowledge library portable across agent workflows. Its focus is a clean installation experience: project-local defaults, a small review profile, explicit selection, valid YAML, managed updates, integrity checks, and safe removal. It is not a scanner, vulnerability oracle, or agent runtime.

[![CI](https://github.com/iamaanahmad/bughunter-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/iamaanahmad/bughunter-skills/actions/workflows/ci.yml) [![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-365c49)](https://agentskills.io/specification)

[Quickstart](#quickstart) · [Install guide](INSTALL.md) · [Responsible use](SECURITY.md) · [Provenance](docs/PROVENANCE.md) · [Contributing](CONTRIBUTING.md) · [Quality](docs/QUALITY.md)

## Why this project

- **Local-first:** installs into your selected workspace by default. Global installs are explicit.
- **Review-first:** starts with a small defensive planning, authorization and reporting profile, not the entire reference library.
- **Non-destructive:** dry-run before changes; refuse unmanaged collisions and locally modified managed files rather than deleting or silently overwriting them.
- **Auditable:** a checksum manifest records installed files; `doctor` checks integrity, and uninstall only removes unchanged managed files. No agent execution or network testing is performed by the installer.
- **Portable:** native skill directories preserve supporting files and serialize metadata with a real YAML parser rather than cutting off instructions in the middle.

## Quickstart

Python 3.10 or newer. Install from the repository (PyPI publication is not assumed):

```sh
git clone https://github.com/iamaanahmad/bughunter-skills.git
cd bughunter-skills
python -m pip install .
```

Preview the default defensive review profile in an owned project, then install:

```sh
bughunter install --agent agents --target /path/to/your/project --dry-run
bughunter install --agent agents --target /path/to/your/project
bughunter doctor --agent agents --target /path/to/your/project
```

The `agents` destination is the shared `.agents/skills/` convention. Select a particular adapter with `--agent claude`, `kiro`, `windsurf`, `antigravity`, `hermes`, or `generic`. See [INSTALL.md](INSTALL.md) for project/global destinations and limitations. Start with `authorized-review-plan` to establish a local, read-only review of a repo you own.

## Catalog

86 skill entries: 85 existing materials plus the original `authorized-review-plan` skill. The library covers review planning, scope and evidence handling, secure reporting, and a broader reference collection. Search and inspect metadata without loading the skill text or running its scripts:

```sh
bughunter list --search review
bughunter list --json
```

The default review profile contains six entries: `authorized-review-plan`, `recon-scope-triage`, `evidence-hygiene`, `report-writing`, `triage-validation`, and `bugcrowd-reporting`. The broader reference library is separate from this default. Every copied skill carries safety guidance and bundled license notices. Review source files and client permissions before activating any third-party skill; instructions alone are not a sandbox.

## Supported layouts

| Client | Project destination | Verification |
| --- | --- | --- |
| Codex / OpenCode | `.agents/skills/` | File/schema and layout tests |
| Claude Code | `.claude/skills/` | File/schema and layout tests |
| Kiro | `.kiro/skills/` | Native layout tests |
| Windsurf / compatible legacy layout | `.windsurf/skills/` | Native layout tests; check your version |
| Google Antigravity | `.agents/skills/` | File/schema and layout tests |
| Hermes Agent | Explicit configured directory, or opt-in `~/.hermes/skills/` | File/schema tests |
| Other agents | `bughunter-knowledge/` | Indexed Markdown files |

These are verified installer destinations, **not evidence that every agent version successfully activates every skill**. See [compatibility notes](INSTALL.md). `--agent all` deduplicates the shared destination and skips Hermes unless an explicit global install is requested. No overwrite of legacy installations occurs without a migration review.

## Quality and contribution

CI checks lint, local file/schema tests, safe update and uninstall, and a fresh wheel installed outside the source checkout. See [CONTRIBUTING.md](CONTRIBUTING.md). A passing build does not validate real-world vulnerability detection or permit active security testing. Prefer synthetic/local reviews, disclose known limitations, and report only verifiable redacted findings.

## License and attribution

The independent installer and original review guidance use MIT. The existing knowledge corpus includes adapted materials from [Claude-BugHunter by Sachin Sharma](https://github.com/elementalsouls/Claude-BugHunter) (CC BY 4.0 content / MIT code, with separately licensed third-party materials). See [NOTICE](NOTICE), [PROVENANCE](docs/PROVENANCE.md), and the bundled license files. This project is a separate distribution, not endorsed by or affiliated with the upstream maintainers.
