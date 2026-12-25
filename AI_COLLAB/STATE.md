# STATE: PocketCode

Updated: 2026-12-25 after U299–U304 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U304 are documentation-only G2 audits. Latest: U299 Atomics `74de9943de43805b1b20b49b4939695d5580376a`; U300 SharedArrayBuffer `8b26340c41f3a4708cfc82c0ac8c37e77de42a05`; U301 MessageChannel `05571448722a6a0d8616d93c0343866f6aa91282`; U302 PerformanceObserver `452d4fd7685bafff96d0ea85c413e5923caf4b62`; U303 ReportingObserver `0d8d196c1f36a876c27976dbf791f12976aaa624`; U304 document.fonts `d5aba6e34a51349ed633ea2a73aef044e30db75f`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M299-01–M304-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: continue sequential G2 boundary scan for remaining uncovered web APIs.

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
T1–T9 complete. U244–U304 complete as audits. Next G2 boundary audit.
