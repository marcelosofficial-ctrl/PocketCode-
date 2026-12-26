# STATE: PocketCode

Updated: 2026-12-26 after U618, U621, U623, U625, U628, and U630–U632. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U618 getHighEntropyValues `58cc8fd9a6141f0aaecf0eda2eaf533f841639cb`; U621 setAppBadge `5a1009473156f03ac6fa369bcae22e9d05277e0e`; U623 getScreenDetails `6f8e84e55544cf6a8ede014ed7c69c9434ce8676`; U625 clearAppBadge `5de2c4f3559630e09ac0d6bf5cac827aa636456e`; U628 documentPictureInPicture `bf166b0194abc9d937d703d7ed2095a14d419f79`; U630 clearMarks `d8d5db82dfdaea180d58f1af99d4a1b33a042a4e`; U631 navigator.ink `ed93a93a9ae0651861fbc0c4e6092f7f569903db`; U632 location.ancestorOrigins `8fe1fe743330983732b1802d66ceb86688d8e5df`. U619, U620, U622, U624, U626, U627, U629, and U633 were not issued because those files already exist. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M618-01, M621-01, M623-01, M625-01, M628-01, and M630-01 through M632-01 remain owner-gated. Issue #1 OPEN. Next: performance.clearMeasures, showOpenFilePicker, showSaveFilePicker, requestStorageAccessFor, document.referrer, or Atomics.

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
