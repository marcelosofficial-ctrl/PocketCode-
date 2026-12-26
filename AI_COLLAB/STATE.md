# STATE: PocketCode

Updated: 2026-12-25 after U466–U471 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U471 are documentation-only G2 audits, except U459 and U461–U464, which were not issued. Latest: U466 startViewTransition `14d32cd0cc180da6af938e976087d6bb27e6b987`; U467 getCoalescedEvents `10e1b98a2a11b0b15a73b4102261871c37ceb98e`; U468 scrollIntoView `f49c21c418296e0303f4fad8a969914ae415717f`; U469 getBoundingClientRect `10b371639d757aecc6433807153924e8288f1611`; U470 document.cookie `c01f987ea7a2e58d696e16b1158cf24e3f276c36`; U471 document.execCommand `87240af17a05f9d2c61fc0bba7c41a5d9c9d18bd`. MessageChannel remains U301. `indexedDB` and `localStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M466-01–M471-01 remain owner-gated. Issue #1 OPEN. Next: document.designMode, or other editing APIs.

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
T1–T9 complete. U244–U471 complete as audits except the named gaps. Next G2 boundary audit.
