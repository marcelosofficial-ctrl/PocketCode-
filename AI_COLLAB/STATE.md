# STATE: PocketCode

Updated: 2026-12-26 after U545–U551. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U545 scrollTo `644c5d497b7847c3d81784f22e7e30cf6a201a27`; U546 moveTo `8caafedfe7536bdae8c3337b3ffe4c068690f23d`; U547 resizeTo `6da46475cc03dfba3eaedfe5d998842732ade5ab`; U548 fragmentDirective `44cfdeb1c7c1d30cfb0729ebde43252e3a88ef90`; U549 isInputPending `e6fa1d6c67e14d414891dab304a82fc80394c90e`; U550 CompressionStream `90c848423df69779c883e27b8cdd1562d05a44ef`; U551 getAnimations `af93396b5d8c9c8c6dfa135b51a4c683317ed94f`. U544 was not issued because a window.frames file already exists. U538–U543 were left unused. An onLine file already exists. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. The `fetch(` ban does not spell `CompressionStream`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M545-01 through M551-01 remain owner-gated. Issue #1 OPEN. Next: scrollBy, resizeBy, DecompressionStream, element.animate, customElements.whenDefined, or navigator.virtualKeyboard.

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
