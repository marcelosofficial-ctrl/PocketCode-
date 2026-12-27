# STATE: PocketCode

Updated: 2026-12-26 after U833–U837. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U833 document.importNode `c769f9226540c4a035890cc067a49dc968111217`; U834 document.createDocumentFragment `4483611a74804f927b88a0aa853504cc3549598a`; U835 queueMicrotask `deb66cc11d244784d97e07138e90a84bc3960a10`; U836 performance.navigation `96e23fbf68d3ba2b7e7ce85d8cdf1f3ac0727b76`; U837 navigator.storage `bc36068c1dd537c7892d6fcaa04db1c13f14f293`. Prior batches U694–U832 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M833-01 through M837-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
