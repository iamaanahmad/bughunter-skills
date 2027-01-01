# Security policy

Report installer or repository vulnerabilities privately through GitHub Security Advisories if available. Avoid public issues containing secrets, customer records, or exploit details. For ordinary compatibility problems, use the issue template.

## Authorized use only

The installer distributes reference and review documents, not an enforcement engine. Begin with local, read-only review of an owned repository or explicitly authorized environment. Do not contact external targets, execute active tests, disclose credentials, or retrieve personal records without specific permission; stop if scope is unclear. Never treat model output as evidence of a confirmed vulnerability. Confirm and redact findings before sharing them.

The default profile focuses on scope, evidence, and reporting. Existing third-party material includes higher-risk security topics and supporting scripts: inspect the source and actual client permissions before opting in. Installing does not execute scripts. The safety preface is a reminder, not a sandbox: configure the host's network, tool and approval restrictions separately.

## Installer boundaries

Project-local by default, no shell execution of skills, no automatic credential handling. File hashes protect ordinary updates and removals. Unmanaged collisions and symlinks are refused. Concurrent edits and malicious changes to both files and the manifest are outside the integrity model.
