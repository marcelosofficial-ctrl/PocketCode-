# STATE: PocketCode

Updated: 2026-12-26 after U532–U537 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U532 performance.measure `d009bdd2d4e1ee56fa1b55758180e215631365fc`; U533 navigator.languages `51973d2b9a24a522f42434867304663b9ed93f87`; U534 TextDecoder `bc04280e5e020948515717fdf083b1f19e0f1c01`; U535 performance.getEntries `fea53aed941b331fb3cad6dc9fb0a7149ea30b03`; U536 document.fonts `b2c8df0ca9fdd8e286ed26e9af0fc5f69516cd11`; U537 navigator.connection `d884a4eca3029e2015262f910fc55629cb75774c`. U517, U519, U520, and U525 were not issued. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M532-01 through M537-01 remain owner-gated. Issue #1 OPEN. Next: performance.getEntriesByType, document.fonts.ready, or navigator.onLine.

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
