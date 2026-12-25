# STATE: PocketCode

Updated: 2026-12-25 after U317–U321 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U321 are documentation-only G2 audits. Latest: U317 navigator.hid `d3c9f4d044413ef72feb71ba1ce5053ba15d5591`; U318 Notification `2f98f90e91001432336bba9c0665487f1173694d`; U319 navigator.permissions `d06bffe4a4dacf68b76b068f143a9bf068cb5e1e`; U320 document.visibilityState `2d85f089ef4be9a267dd684346c98a1a40a219a8`; U321 navigator.connection `1984263cb609db1dd3088a70d80995548226af33`. scheduler.postTask was already U270. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M317-01–M321-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: continue sequential G2 boundary scan for remaining uncovered web APIs.

## Current gates
- Issue #1 remains OPEN with seven unchecked acceptance criteria.
- WP-08/WP-09 remain BLOCKED. No host/runtime selected.
- G2 units are source-pinned audits; M-proposals owner-gated. Current tests NOT RUN.
- D-01..D-04 remain owner decisions. D-INT selections recorded.

## Product and hard constraints
- Phone-first, provider-neutral, $0 only. GitHub Pages is preview only.
- Explicit paste/import only. Untrusted code needs external constraint.
- Preserve distinct IDs. Unknown evidence never becomes PASS/FAIL by inference.
- PocketCode and RevDev remain separate. No secrets. Stay on this branch.

## Repository and CI
- Active branch `pocketcode-ai-workflow-director-research-2026-10-28`. Always fetch live HEAD.
- Latest known green static run: 51700581396 on 9230ee7 (549 tests OK). Does not execute user code. No current-tree execution evidence claimed.

## Owner research authorization
Public web research is pre-authorized when useful. It does not authorize spend or private-data disclosure. Owner authorized progression past the prior model-only stop and multi-unit documentation passes.

## Owner-selected D-INT decisions
D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B.
T1–T9 complete. U244–U321 complete as audits. Next G2 boundary audit.
