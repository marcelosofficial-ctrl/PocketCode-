# STATE: PocketCode

Updated: 2026-12-26 after U584, U591, and U593–U596. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U584 cancelAnimationFrame `5be4db350aa1b3923f003d1d70b363c291e26f12`; U591 navigator.mediaSession `bf7392448c1e19b4e4d84f81c1112a0dc13f9438`; U593 history.scrollRestoration `f7fb26d9df3d3bc45067b62fc6eefd549bfadd36`; U594 document.wasDiscarded `cba9bc65afee8c2e56d66e70387f95ee86647467`; U595 document.prerendering `5fbd494ee2ad82db64966c7534d70e79cd942a6b`; U596 navigator.pdfViewerEnabled `9a4d27f156bbe3181844d023d9d0cd87416d2a77`. U585–U590, U592, and U597 were not issued because those files already exist. U578–U583 were left unused. An onLine file already exists. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M584-01, M591-01, and M593-01 through M596-01 remain owner-gated. Issue #1 OPEN. Next: togglePopover, hidePopover, showModal, document.evaluate, visualViewport.scale, or performance.timeOrigin.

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
