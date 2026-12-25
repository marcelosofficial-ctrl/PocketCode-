# STATE: PocketCode

Updated: 2026-12-25 after U255–U260 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U260 are documentation-only G2 audits. Latest: U255 File Handling `81d7cd73a072e8843ec69c51ee390b2ce45d4e49`; U256 Installed Related Apps `a59ee88d7dbb9a9cf58ea4dda3c0c39989f8d8cb`; U257 Virtual Keyboard `44222e1e5cf225760a658c453e8be939456b299f`; U258 Device Posture `2b27893b1f0c2e1491abbdcbe82bc6d107c764cf`; U259 File System Access pickers `a5f0c890fe045d8d11c319b24c5b23560488eb7b`; U260 Cookie Store `cd8d62abe4cb1938adf84f2c74322e4b58aea36f`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M255-01–M260-01 remain owner-gated. `document.cookie` was not scanned and is the next separate unit. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched.

## Current gates
- Issue #1 remains OPEN with seven unchecked acceptance criteria.
- WP-08/WP-09 remain BLOCKED. No host/runtime selected.
- G2 units are source-pinned audits; M-proposals owner-gated. Current tests NOT RUN.
- D-01..D-04 remain owner decisions. D-INT selections recorded.

## Product and hard constraints
- Phone-first, provider-neutral, $0 only. GitHub Pages is preview only.
- Explicit paste/import only. Untrusted code needs external constraint.
- Preserve distinct IDs. Unknown evidence never becomes PASS/FAIL by inference.
- PocketCode and RevDev remain separate. No secrets.

## Repository and CI
- Active branch `pocketcode-ai-workflow-director-research-2026-10-28`. Always fetch live HEAD.
- Latest known green static run: 51700581396 on 9230ee7 (549 tests OK). Does not execute user code. No current-tree execution evidence claimed.

## Owner research authorization
Public web research is pre-authorized when useful. It does not authorize spend or private-data disclosure. Owner authorized progression past the prior model-only stop and multi-unit documentation passes.

## Owner-selected D-INT decisions
D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B.
T1–T9 complete. U244–U260 complete as audits. Next: `document.cookie`, then the candidates in CHECKPOINT.md.
