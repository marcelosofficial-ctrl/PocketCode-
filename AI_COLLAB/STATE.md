# STATE: PocketCode

Updated: 2026-12-26 after U808–U812. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U808 performance.now `8568b0640efba18be8674b6667f44ecb14a68e01`; U809 performance.timeOrigin `6fc56a5416268cdccfa23b043f528ec5019d9542`; U810 navigator.doNotTrack `9c3dbb9aa0c8b27d3e268966b128f86da34c52eb`; U811 document.baseURI `5de0c9f64dc3a293f1ac834a0f2ab5ff8136c2c3`; U812 document.documentElement `483b2e23f95b544ee84a2a9a515ee0ab747d1d2a`. Prior batches U694–U807 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M808-01 through M812-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
