# STATE: PocketCode

Updated: 2026-12-27 after U936–U943. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U936 scrollLeft `91589d92e9a7d1c3ca7fbd4de58ebc66080f3348`; U937 scrollTop `da52094ee519a5ff937ed1ae929d6e93ce3f9cbd`; U938 scrollTo `bfb0072d701913407ebde857f27a6bc454eb5322`; U939 scrollBy `1a78d2eb87b1b3730abe107dc1faf82cb906387c`; U940 offsetParent `1cea72b1b38b6ff7e81fd4d3e3aa0b3ef533d2fb`; U941 getClientRects `b494ca9c4511f641d8e9c05a62a73012f5c13261`; U942 lookupPrefix `5edde936d410e878150ff4eb6a51ee7efc7a7888`; U943 prefix `cfe7d801745ee687a812c3ea840769ae297f10c1`. Prior batches U694–U935 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M936-01 through M943-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
