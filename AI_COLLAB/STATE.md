# STATE: PocketCode

Updated: 2026-12-26 after U598–U603 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U598 togglePopover `a65fb2105042b98f2e6fc80ecb1ba631f4bb6b9f`; U599 hidePopover `42c936ed5891f907ec86bf2788412a6ca456217d`; U600 showModal `3a9aae21dcdb6306ed0b8e08d52a76e7d7475e26`; U601 document.evaluate `fe94c33fec8bf7da32d1c35d865680b138b140c1`; U602 visualViewport.scale `1e87f199139582b79aeeb8e85512fa79da84d734`; U603 performance.timeOrigin `1351386408a2fd8c37889a1b928f556b9a7c74e2`. U585–U590, U592, and U597 were not issued. U578–U583 were left unused. An onLine file already exists. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M598-01 through M603-01 remain owner-gated. Issue #1 OPEN. Next: performance.getEntriesByType, document.fonts.ready, or navigator.onLine.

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
