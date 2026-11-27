# Security Policy

## Reporting a vulnerability in this repo's tooling

This is a knowledge base plus a small installer CLI (`bughunter/`). If you
find a security issue in the installer itself (e.g. path traversal when
writing adapter output, unsafe handling of `--dest`), open a private security
advisory on this repository rather than a public issue.

## Scope of the knowledge base

`skills/` documents real vulnerability classes, payloads, and bypass
techniques for **authorized** bug bounty, pentest, and red-team work. It is
not itself an exploit or scanning tool — it contains no automated attack
code that runs against third-party infrastructure. Responsible use is the
operator's responsibility; see the Scope section in `README.md` and
`skills/redteam-mindset/SKILL.md`.

## No real client data

Contributions must never include real client names, engagement codenames, or
target identifiers. See `CONTRIBUTING.md` and `bughunter lint`'s
client-identifier denylist check.
