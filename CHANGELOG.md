# Changelog

## 1.1.0 — Reliability and trust

- Project-local, review-first default; explicit global/selected installation.
- Dry-run, non-destructive file collision checks, managed SHA-256 manifests, `doctor`, and safe uninstall preserving modified/unmanaged files.
- Native skill folders, standards-oriented YAML metadata, supporting resources and provenance notices.
- Original `authorized-review-plan` skill and searchable catalog output.
- Wheel data packaging and expanded lifecycle/schema tests; clear distinction between file-level compatibility and actual agent activation.
- Restored and clarified attribution, content/code license split and upstream provenance.
- Breaking: 1.0 legacy/unmanaged destinations are not automatically overwritten or adopted. Kiro and Windsurf use skill directories rather than steering/rules copies. Python 3.10+.

## 1.0.0 — Initial multi-agent installer

Existing skills and an independent per-agent installation CLI.
