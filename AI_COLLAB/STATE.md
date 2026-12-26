# STATE: PocketCode

Updated: 2026-12-26 after U552–U557 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U552 scrollBy `13901b04d8115420e28ff174c3deb5d347a15d11`; U553 resizeBy `77f96bb54eb3f6428949709954decaf8a4f60049`; U554 DecompressionStream `d6f993b42a7489f7a6d8636b6dfe2c76a22677f8`; U555 element.animate `611ff3dfb7dbf74339da4cfc2c6bb197ed2a9737`; U556 customElements.whenDefined `d179212c34d84c314cca787bdeba15528a8dc964`; U557 navigator.virtualKeyboard `443210903f4f4d14fde28ec49da97006eeb11f95`. U544 was not issued. U538–U543 were left unused. An onLine file already exists. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M552-01 through M557-01 remain owner-gated. Issue #1 OPEN. Next: performance.getEntriesByType, document.fonts.ready, or navigator.onLine.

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
