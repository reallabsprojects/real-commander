# Security

This source-only prerelease is a local advisory helper, not a sandbox, worker runtime, or real permission boundary. Use trusted local directories and synthetic input. Do not expose the CLI as an untrusted remote service. It never initiates network requests. The host must resolve actual paths, enforce permissions and isolation, validate evidence, serialize writes and handle recovery. Do not store credentials in plan/ledger or share raw private logs. JSON is bounded at 1 MiB, tasks at 128, paths at 16 per task, path length at 512; oversized ledger output fails before replacement.

Report suspected defects privately via the owner’s established Real Labs contact channel or GitHub private vulnerability reporting if enabled; never open a public issue with exploit detail or credentials. Provide version, OS, minimal synthetic reproduction and sanitized severity description. No public response SLA is promised.
