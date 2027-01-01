# Provenance and licensing

Bughunter-skills is an independent multi-agent distribution, not an upstream repository or a fork relationship. The original installer, adapters, manifest, tests, and `authorized-review-plan` skill are the project's own work, under MIT.

A comparison using Git blob hashes with the public Claude-BugHunter repository at snapshot [9b7fc8d](https://github.com/elementalsouls/Claude-BugHunter/tree/9b7fc8dcf599a48f5f986971fdc62146a7f5a431) identified 76 byte-identical SKILL.md files among the 85 prior skill files and 150 identical files among the 180 prior tracked files. This establishes substantial overlap, not the precise historical source of every file. The prior NOTICE attributed the corpus to Sachin Sharma's project. Preserve the applicable attribution and license terms even if material was copied or adapted without creating a Git fork.

- Original installer, new review-plan skill and newly written project code: MIT (LICENSE).
- Adapted upstream documentation and skill methodology: CC BY 4.0 (LICENSE-CONTENT), except independently licensed third-party material. Upstream [license split](https://github.com/elementalsouls/Claude-BugHunter/commit/6c2cfa32ecb7fdec0943c8b275b3b3dbd78f7612) predates the initial distribution.
- Upstream code: MIT, copyright 2026 Sachin Sharma. The upstream MIT notice is included as LICENSE-UPSTREAM-MIT.
- Upstream credits identify community and vendored material (including shuvonsec/claude-bug-bounty); preserve their original notices and review each applicable source before republishing individually. See [upstream credits](https://github.com/elementalsouls/Claude-BugHunter/blob/9b7fc8dcf599a48f5f986971fdc62146a7f5a431/docs/credits.md). Font license alongside the original asset remains in place.

Changes in this distribution include portable packaging, YAML metadata rendering, installation protection, and safety guidance for authorized review. Do not treat this document as a blanket claim of intellectual-property clearance or upstream endorsement. Contributions need a source link and license declaration; do not submit non-public client data or unauthorized copies.
