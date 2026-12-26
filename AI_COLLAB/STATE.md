# STATE: PocketCode

Updated: 2026-12-25 after U382–U387 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U387 are documentation-only G2 audits. Another chat finished U285–U381 before this batch. Latest: U382 setInterval `754b35ab8cba4cafc182a9f222755bd4821f1113`; U383 queueMicrotask `966a6209ef68777752e53dbe93cd8a9a8a539d65`; U384 requestAnimationFrame `adf7677872b5ae03eb9132d51e8d0f46ddd351f3`; U385 customElements `13b5279fcb3ba750a256aceeb559087aeccb4408`; U386 attachShadow `d2832c9351359f1fff2eeba4c773fd4530d13ba8`; U387 WebAssembly `c42072af60a934e0d2ddebbb6fe8efa1677f28cb`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M382-01–M387-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: SpeechRecognition, execCommand, navigator.gpu, crossOriginIsolated, captureStream, history.back, periodicSync, document.forms, or window.toolbar.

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
T1–T9 complete. U244–U387 complete as audits. Next G2 boundary audit.
