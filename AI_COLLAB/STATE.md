# STATE: PocketCode

Updated: 2026-12-26 after U572–U577 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U572 screen.pixelDepth `e63f6f0d325e0a7030db27383732213bdffc9b3f`; U573 customElements.define `222655747b5343337677931deb83b789ce68f4bc`; U574 requestAnimationFrame `c8cdfd0e33668479f90d4d2f8a676e58e33c6923`; U575 navigator.windowControlsOverlay `c92206b02b142cd07efbd771a298a7a4f61e75b4`; U576 createDocumentFragment `3197ed593daef57aac05d2b7e379a7e133f78949`; U577 document.compatMode `cf1bbe8cbcf9a405978eb505c7a8523c1360e2b2`. U565, U566, and U571 were not issued. U558–U563 were left unused. An onLine file already exists. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M572-01 through M577-01 remain owner-gated. Issue #1 OPEN. Next: performance.getEntriesByType, document.fonts.ready, or navigator.onLine.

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
