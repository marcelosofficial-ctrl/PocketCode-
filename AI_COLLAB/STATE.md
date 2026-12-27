# STATE: PocketCode

Updated: 2026-12-27 after U968–U975. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U968 attributes `975a033181e6d7a69b6bb2fe4e1bd4a9042f512c`; U969 createTextNode `2afb492914a4b924a702a0d50c8209f3808ccf93`; U970 scrollIntoViewIfNeeded `10927a57df6f1bb8ea60be24d283c53e0b1aeec9`; U971 classList `8dede73592fd3c685f0447e3b40103a4a8cc4cbc`; U972 getAnimations `0b786f422419298f1c5c37a7cdd808380d0228bd`; U973 before `e32d3f222962bafcc3609b78de8c6d411b667e9f`; U974 after `c702973fc39f6d62d526d19cca1595dc37191f99`; U975 animate `ecc19eb171a4656895f8e99274316dbd89868295`. Prior batches U694–U967 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M968-01 through M975-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
