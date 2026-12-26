# STATE: PocketCode

Updated: 2026-12-26 after U707–U709. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U707 setTimeout `a369e8b66831cc387984ab83f050c89fd8140c6e`; U708 setInterval `a09ff68bf35a9ea2c851b5aff5d76d84ef3c4374`; U709 location.href `1eedda843c90b368822351ba43a7ec47c1ddcb4e`. Prior batches U694–U706 remain valid. setHTMLUnsafe (U405) and parseHTMLUnsafe (U410) already had older units and were not reissued. `Worker(` does not spell `layoutWorklet` or `animationWorklet`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M707-01 through M709-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs (e.g. clearTimeout, clearInterval, or others not previously unitized).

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
