# STATE: PocketCode

Updated: 2026-12-27 after U984–U991. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U984 host `ab485f2d925884185b7ea30c467e3d6aab1c33d3`; U985 assignedSlot `a260650f2bf00809dc35be368bf11032977df50c`; U986 mode `5fbe15f7d1b6931f705bd486d25b929c5a409b1d`; U987 cloneNode `bec3dcfc058d7d16e2a141fa3f28f06613e3bc0d`; U988 createRange `b70a1886e2f8631e6bbe930ad734732caa7aa5e7`; U989 getSelection `095c7549bec682d337e08b14a7dff7915cd92efd`; U990 remove `5ca28f16da57c75e2c3dab166d13160f6d79fc84`; U991 append `ce61e68317781879932e1dace298449a9587320b`. Prior batches U694–U983 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M984-01 through M991-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
