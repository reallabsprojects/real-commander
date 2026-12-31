# Development roadmap snapshot
- 0.3: local checkpoint and state transitions.
- 0.4: deterministic installed-skill shortlist.
- 0.5: dependency batches and retry limits; host dispatch remains unimplemented.
- 0.6: evidence and plan-change gates; host enforcement remains unverified.
- 0.7: task and retry budgets; token/cost accounting not implemented.
- 0.8: portable standard-library helpers; real host tests pending.
- 0.9: draft documentation and reproducible unit tests. No public release or license selected.
These are development milestones in one snapshot, not separately released versions.

## 1.0.0-rc.1
- Added deterministic specialist ranking and advisory dispatch contracts.
- Added permission, isolation and conflict checks for dispatch proposals.
- Added installation guidance, benchmark protocol and release gates.

## RC.1 licensing update
- Approved MIT for original software and technical documentation; reserved brand rights. No runtime changes.

## Private RC.1 release-integrity hardening (unpublished)
- Strict bounded UTF-8 JSON parsing and rejection of duplicate keys and nonfinite values.
- Atomic no-clobber ledger initialization on supported filesystems.
- Source-only packaging excludes visual assets, runtime ledgers and private QA logs.
- No public release or host integration verified.

## Private RC.1 CI and evidence preparation (unpublished)
- Configured pinned offline CI with two OS/runtime matrices and no dependency installation.
- Added a synthetic advisory envelope example; no host or worker execution.

## 1.0.0-rc.2 — source-only preview
- Added bounded task, path and text sizes and refusal to replace a ledger with oversized data.
- Bilingual README, issue and PR templates, scope and provenance notes.
- Original brand artwork remains separately reserved and withheld. No worker execution claims.

- Pinned standard Ubuntu 22.04 hosted runner for Python 3.9 compatibility; latest image 26.04 had no matching Python 3.9 build and failed before tests.
