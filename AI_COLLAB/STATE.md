# STATE: PocketCode

Updated: 2026-12-26 after U634, U637, U640, U643–U645, and U649. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U634 clearMeasures `6cfbdf6bbe43b482b3f3287b33ea983795e87334`; U637 requestStorageAccessFor `90cd686f1b02f83fc31bdfa0765faa4ea67c4432`; U640 MediaRecorder `dca68ee25b866a882c4a0697cbc0be613156a818`; U643 cancelIdleCallback `1799286fc98b097e57316eb7dd3d1887bb16fce2`; U644 transferControlToOffscreen `2b8e80b7092e694dda5b25351a49658ebdeb27b0`; U645 visualViewport.offsetLeft `7a2ac95bf447f4733a9936be4791f738fb20d93b`; U649 permissions.query `03ef3f8f53f962feee12e1f787412064c7852bdf`. U635, U636, U638, U639, U641, U642, and U646–U648 were not issued because those files already exist. `indexedDB`, `localStorage`, and `sessionStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M634-01, M637-01, M640-01, M643-01 through M645-01, and M649-01 remain owner-gated. Issue #1 OPEN. Next: visualViewport.offsetTop, postMessage, AudioContext, performance.clearResourceTimings, window.navigation, or SpeechRecognition.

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
