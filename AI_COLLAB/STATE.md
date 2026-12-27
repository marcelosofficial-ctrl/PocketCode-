# STATE: PocketCode

Updated: 2026-12-26 after U838–U842. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U838 document.createElementNS `21e85b56e4e4ebaaa5fa315b38f3af91cc3e3287`; U839 document.createTextNode `9d1f57db64da7440a4bc09c4c14be1d0cb84282f`; U840 document.createComment `092d5d743f0c42fbb007b0fa34362733abf70e54`; U841 requestIdleCallback `2a6111373ca5aeec896a13ab425328ecccfd6781`; U842 performance.timing `ad9a8f35cea2476c02d3924c7c15fec61175727b`. Prior batches U694–U837 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M838-01 through M842-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
