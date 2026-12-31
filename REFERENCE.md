# Coordination reference
Original coordination layer inspired by https://github.com/mattpocock/skills and https://agentskills.io/specification. No upstream skills are bundled. Verify installed names and invocation policies.

| Intent | Candidate specialist | Evidence |
|---|---|---|
| Domain ambiguity | ubiquitous-language | glossary |
| Bug | diagnose, triage | reproduction and regression test |
| Feature | tdd | vertical slice tests |
| Architecture | improve-codebase-architecture | tradeoffs |
| Interface | design-an-interface | alternatives |
| Review | code-review | standards and spec findings |
| Skill creation | write-a-skill | validated draft |
| Hooks | setup-pre-commit | verified configuration |
| Git safety | git-guardrails-claude-code | actual host enforcement |

Manual-only commands (grill-me, grill-with-docs, to-spec, to-prd, to-issues, ask-matt, retro, implement-spec) remain user recommendations unless trusted host metadata explicitly permits automatic invocation. Never infer permissions from names.

## Host compatibility
Use actual host skill discovery and delegation capabilities. Hybrid metadata is informational; the description guides selection. Claude Code, Codex and Cursor behavior varies by version. No adapter is installed and no host integration has been tested. If workers are unavailable, execute sequentially. A skill is not a security sandbox.

## Plan contract
JSON object: tasks (nonempty list), max_tasks (optional positive integer). Each task has id, depends_on (list), acceptance (nonempty string), write_paths (optional list of relative paths; absent means unknown scope). Validator produces topological order and conservative parallel batches. Unknown scopes run alone. Empty scope denotes read-only. Portable lexical checks reject Windows trailing periods/spaces, reserved device names, forbidden characters, and conservatively compare NFC plus case-folded components. These checks do not resolve symlinks, hardlinks, NTFS short names or actual workspace boundaries; the host must resolve those before writes. Dispatch requires explicit workspace-write for writable or unknown scope and host approval for every permission. The isolation capability must be a real boolean; yes/no strings are rejected. Ledger transitions reject overlapping running lexical scopes and inconsistent attempt/dependency records. Validator never executes tasks or enforces permissions.

## Budget and recovery
Agree task/attempt limits and any time or cost cap. Default: two failed attempts per task, no paid actions. Record actual usage only when measurable. Maintain a ledger in conversation or authorized workspace: baseline, task ID, status, evidence, blocker, attempts. Recheck baseline and evidence before resume; invalidate affected downstream tasks when inputs change. Never persist secrets or write state without authorization.

## Review gates
Check scope before dispatch, actual write boundaries before edits, acceptance evidence after execution, and permissions before external side effects. A failed gate blocks dependent tasks. Report unverified checks and self-review explicitly.

## 1.0.0-rc.2 offline helper limitations
Python 3.9+ standard library only. The ledger uses atomic replacement but no multiwriter lock; one coordinator must own writes. Plan fingerprints detect plan changes, not repository changes. Routing is a fixed shortlist, not a learned ranking. Evidence strings are untrusted claims until checked. Lexical path checks do not resolve symlinks or enforce filesystem confinement. Host-specific permissions, token accounting and worker dispatch remain host responsibilities. No network or provider calls are made by helpers.

## Offline input and initialization integrity
CLI documents must be at most 1 MiB UTF-8 JSON; duplicate keys, nonfinite numeric values, malformed encoding and deeply nested inputs are rejected. The CLI does not silently replace an existing ledger during initialization: atomic same-directory hardlink publication is required and errors fail closed. This is not a multiwriter lock, durability guarantee across sudden power loss, realpath confinement or host enforcement. A single trusted coordinator owns ledger writes; A prior NTFS Windows fixture passed local tests except one POSIX-only symlink case. Do not infer support for every filesystem. CLI also caps 128 tasks, 16 paths per task, path and acceptance lengths; oversized ledger output is rejected before replacement.
