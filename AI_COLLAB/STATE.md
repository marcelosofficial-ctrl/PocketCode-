# STATE: PocketCode

Updated: 2026-12-26 after U526–U531 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U526 performance.mark `cb969c3739bad15d1c1c9329c29dde1ed6b838b2`; U527 navigator.language `dae225429e48a5589762da9aaa0904860c55ed94`; U528 devicePixelRatio `8612bed2ab2fe72d8ab227a076bb8ab9a7cb18bb`; U529 createTreeWalker `ea84d2a06cbbbfb014f50e88f0a653980a00376b`; U530 compareDocumentPosition `dd1bb066dacd90e2a9d1bb989bb2847c1e69ba68`; U531 TextEncoder `41987914a6c3d1c83b91bf0f5a26ce69afdcb3fa`. U517, U519, U520, and U525 were not issued. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M526-01 through M531-01 remain owner-gated. Issue #1 OPEN. Next: performance.measure, navigator.languages, or TextDecoder.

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
T1–T9 complete. Next G2 boundary audit.
