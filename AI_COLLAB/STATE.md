# STATE: PocketCode

Updated: 2026-12-26 after U564 and U567–U570. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U564 moveBy `3d2986a25dc244b62996c76fc1ba0a75220f87af`; U567 screen.colorDepth `a0fb313608f2b27b18653630c8e2fd9ba64a8a54`; U568 navigator.maxTouchPoints `e52a2c1d29c4795454f301be4262a28bdea82e73`; U569 getGamepads `da6c42e67c9e96e4284626af4612708b827f2df8`; U570 customElements.get `b27ff030d1d5d9b88a12b589f1c74330b4b46ae9`. U565, U566, and U571 were not issued because platform, vendor, and queueMicrotask files already exist. U558–U563 were left unused. An onLine file already exists. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M564-01 and M567-01 through M570-01 remain owner-gated. Issue #1 OPEN. Next: screen.pixelDepth, customElements.define, requestAnimationFrame, navigator.windowControlsOverlay, createDocumentFragment, or document.compatMode.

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
