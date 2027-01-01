# Contributing

Contributions are welcome for original defensive review guidance, accessibility and documentation, portability, installer integrity, test fixtures, and truthful compatibility evidence. No live-target activity is needed to contribute.

1. Open an issue with the desired behavior and any verified client/version information. Do not include private engagement information, secrets or working exploit material.
2. Make a focused change. For new skill content provide source links, license, authorship and modification information. Do not represent third-party material as original. See [PROVENANCE](docs/PROVENANCE.md).
3. Keep `SKILL.md` focused and under 500 lines; link to separately licensed references where necessary. Use the [Agent Skills specification](https://agentskills.io/specification). Raw corpus metadata retains source fields; the installer renders portable metadata.
4. Add local, synthetic regression tests for installation lifecycle, valid metadata, safety behavior or documentation. Do not run bundled tools on third-party systems.
5. Run `python -m pip install -e .`, `bughunter lint`, and `python -m unittest discover -s tests -v`. Test a wheel from a separate directory before claiming packaging works.

Long existing upstream files are known warnings and should be reviewed incrementally. Document what was actually verified; distinguish layout tests from real agent activation.
