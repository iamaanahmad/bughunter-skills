---
name: authorized-review-plan
description: "Plan a defensive security review of an owned repository or explicitly authorized test environment. Use to establish scope, record uncertainty, review configuration and code locally, and prepare a redacted remediation checklist without contacting external systems."
sources: "Original bughunter-skills contributor guidance; OWASP ASVS documentation; Agent Skills specification."
---

# Authorized review plan

Start by establishing the review owner, the allowed repository or environment, and what actions are authorized. If the scope is uncertain, ask for clarification; do not assume that access to a URL, repository, or credential grants testing permission.

## Default to local review

Read only relevant files in the authorized checkout. Inspect access-control design, secret management, dependency declarations, configuration and existing tests. Do not run third-party scripts, send network probes, collect credentials, or alter the target without separate permission. Never assume a pattern match proves a vulnerability.

## Output

Use this short structure for each proposed change:

- Location: repository-relative file and line, or configuration setting.
- Observation: the minimum redacted evidence needed to explain the concern.
- Impact: what could happen; distinguish demonstrated behavior from a hypothesis.
- Remediation: the smallest defensive change; include an appropriate local regression test.
- Status: confirmed locally, needs verification, or not applicable.

When asked for testing beyond the local review, record the approved target and action limits and ask for explicit authorization first. Respect the agent's actual sandbox and approval settings. If requested scope or evidence is absent, stop at the review plan.

Reference: [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/).
