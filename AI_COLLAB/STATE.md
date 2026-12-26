# STATE: PocketCode

Updated: 2026-12-26 after U516, U518, and U521–U524. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U516 crypto.randomUUID `989221694b2bf6079fb90014a0d82d13de5ff7e8`; U518 navigator.vibrate `955ff0f96094d6a33bf70c8966c462f2f57ba553`; U521 performance.now `2b3abff7d87276ff9a0781bae51c9bb952d14079`; U522 caretPositionFromPoint `b82fd95cb7ce15dc9c526f199794fbf4b476a0e1`; U523 getPredictedEvents `e0fecf578814bfca097d34632551a8585a93daf5`; U524 document.readyState `bd687db94a0f51c1847a35dfd4b4bc2813ddab61`. U517, U519, U520, and U525 were not issued because those filenames already exist. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M516-01, M518-01, and M521-01 through M524-01 remain owner-gated. Issue #1 OPEN. Next: performance.mark, navigator.language, devicePixelRatio, createTreeWalker, compareDocumentPosition, or TextEncoder.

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
