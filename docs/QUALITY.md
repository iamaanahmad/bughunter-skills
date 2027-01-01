# Quality and validation

This release distinguishes repository integrity from security effectiveness. No client, third-party system or agent runtime is tested by our installer checks.

| Check | Evidence | Limits |
|---|---|---|
| Source lint | `bughunter lint` | Reports existing long-content warnings; does not verify factual security statements |
| Generated metadata | `python -m unittest discover -s tests -v` | Valid YAML and required fields across the catalog, not skill activation |
| Install lifecycle | Temporary synthetic workspaces | Default review, dry run, collision, symlink, managed changes, integrity and uninstall |
| Artifact packaging | Build a wheel; install it outside checkout | Count skills and verify notices, resources and local commands |
| Client discovery | Document agent/version and observed behavior | Not yet tested end-to-end for all clients |

Release a new version only when local tests and the cross-platform CI matrix pass. For new skills, use original or properly licensed sources, keep the main instruction concise, and provide local synthetic validation. Never claim discovery accuracy, real-world outcomes or safety enforcement without evidence.
