# STATE: PocketCode

Updated: 2026-12-25 after U388–U393 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U393 are documentation-only G2 audits. Latest: U388 SpeechRecognition `8d5698d4cf410fe9a5e3c4ddcf50583a04b3b5df`; U389 execCommand `a75cbae47159cb579cbb1bf9c9d7f00abcafc88e`; U390 WebGPU `0177100b3351651927add190d1f3514f356f386e`; U391 crossOriginIsolated `fcaf972fa3a3fc15dceb4b4e0f4720e6ee770f8a`; U392 captureStream `94bfa0b1304cd04a00e37c64d255d591d7532c12`; U393 history traversal `dd24b6c20521933cffddb90c8f7f5e6e29522da9`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M388-01–M393-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: periodicSync, document.forms, window.toolbar, requestVideoFrameCallback, scheduler.yield, getSelection, location.reload, or location.replace. WebGL and MediaRecorder were not scanned.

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
T1–T9 complete. U244–U393 complete as audits. Next G2 boundary audit.
