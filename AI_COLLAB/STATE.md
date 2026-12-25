# STATE: PocketCode

Updated: 2026-12-25 after U305–U310 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U310 are documentation-only G2 audits. Latest: U305 navigator.locks `c1fe750a73b252d611b00a79ec046174b069ffcb`; U306 navigator.storage `79852a3aa4ddad662f51f05d865947cae93915b5`; U308 pictureInPictureElement `347e138e3dd045d78f15e1059374f0e4f276ae16`; U309 navigator.geolocation `a1a728da7e9bd469bece914697450394efcdcf08`; U310 navigator.mediaDevices `1dd83b37ade6c4a256b07b477632b9d8a3df7172`. scheduler.postTask was already U270. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M305-01–M310-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: continue sequential G2 boundary scan for remaining uncovered web APIs.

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
T1–T9 complete. U244–U310 complete as audits. Next G2 boundary audit.
