# Real Commander

[فارسی](README.fa.md) · [English](README.md)

**Experimental source-only prerelease v1.0.0-rc.2. Host runtime unqualified.**

[Project site](https://reallabsprojects.github.io/real-commander/) · [Download & checksums](https://github.com/reallabsprojects/real-commander/releases/tag/v1.0.0-rc.2) · [Exact release CI](https://github.com/reallabsprojects/real-commander/actions/runs/52924002020)

![Approved Real Commander Relay Bird identity and wordmark](https://reallabsprojects.github.io/real-commander/assets/brand/github-social-preview.png)

*Approved visual identity displayed separately; rights reserved, not under MIT. See [brand notice](https://reallabsprojects.github.io/real-commander/assets/brand/BRAND-ASSET-NOTICE.txt).*

![Original technical visualization of the synthetic advisory fixture; zero dispatched workers](https://reallabsprojects.github.io/real-commander/assets/advisory-fixture.gif)

*Original technical visualization, not live host execution. Brand artwork is not included in the source release archive.* No actual agent execution or security sandbox.


**One intent. Many coordinated skills.**

The original approved Relay Bird artwork is displayed on the project site and README; it remains excluded from the MIT source release archive.

Hybrid orchestration skill for multi-stage engineering workflows. Routes specialists, validates dependency graphs, and tracks evidence without pretending to execute unavailable workers.

[GitHub Actions](https://github.com/reallabsprojects/real-commander/actions) · [Releases](https://github.com/reallabsprojects/real-commander/releases)

## Install (manual, host-dependent)
Copy the `real-commander` directory into the host's configured Agent Skills directory. Verify discovery in the host before use. Optional helpers require Python 3.9+; use a currently supported Python (e.g. 3.12). Python 3.9 is tested only for legacy compatibility. No third-party Python packages are needed.

## Use
Invoke `real-commander` using the host's manual skill mechanism, or request a complex multi-stage engineering workflow. Simple tasks should bypass orchestration. See EXAMPLES.md and REFERENCE.md.

## Offline helper quick start

From the extracted directory run `python scripts/commander.py --help`, or validate a synthetic JSON plan with `python scripts/check_plan.py PLAN.json`. This only checks a plan; no worker is dispatched. CLI plan and ledger inputs are limited to 1 MiB UTF-8 JSON; duplicate keys, nonfinite and malformed JSON are rejected. Initialization uses atomic no-clobber file creation on supported filesystems; no live host or multiwriter guarantees. See [contract](REFERENCE.md).

## Test
`python -m unittest discover -s tests -v`

Run `python examples/verify_offline.py` for a synthetic advisory host-envelope flow. It does not install or activate the skill, invoke third-party skills, dispatch workers, access a provider or enforce real permissions.

An offline CI workflow is configured for Linux and Windows with reviewed version-tag commit pins and read-only repository permissions. CI definition runs on Linux and Windows with Python 3.9/3.12. Check the exact commit’s linked Actions runs for results. Real host execution is not qualified. Bundled Codex skill format validator passed. In an isolated OpenCode 2.4.5 loopback API probe, the skill was not discovered; host setup and activation remain unresolved. The Python CLI is the verified entry point.

## Limits
No independent worker engine, sandbox, permission enforcement, measured token savings, or verified Claude Code/Codex/Cursor integration. The host must enforce permissions and isolation. The ledger is not trusted proof. Offline checks enforce conservative portable lexical overlap and advisory permission consistency only; hosts must resolve real paths and enforce permissions. This repository is a source-only preview. No binaries or production assurance.

## License
Original software and technical documentation: [MIT](LICENSE). Brand assets and marks are excluded; see [Brand rights](BRAND-LICENSE.md). Third-party rights remain subject to their own terms.

## Attribution and provenance
Independent project; no upstream endorsement is claimed. See [notices](THIRD_PARTY_NOTICES.md), [acknowledgments](ACKNOWLEDGMENTS.md), [marks](TRADEMARKS.md) and [asset provenance](ASSET_PROVENANCE.md). Third-party snapshot comparison and source scope are documented in notices; no exclusive trademark or brand clearance is claimed.

[Security](SECURITY.md) · [Release gates](RELEASE_CHECKLIST.md).

