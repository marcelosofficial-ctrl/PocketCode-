# STATE: PocketCode

Updated: 2026-12-26 after U650, U652–U654, U658, and U660–U665. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U650 offsetTop `aff1af7e4e1aa75abf994ff50502725b82e38c05`; U652 AudioContext `e133bed783abc84ead060a82d07f657d4e4ed397`; U653 clearResourceTimings `7743e4a74f029ac8bdfd786ec8677730e0fae0b8`; U654 window.navigation `0ef4ccc6aa2324042d700033da105e0d540334ef`; U658 adoptedStyleSheets `a411f0e4909d110435058ef5194eab32d03e0778`; U660 OfflineAudioContext `0ae5928d40341e88ead8379d7be797523bc9ba29`; U661 CSS.registerProperty `8feee7548ab8191fc80b6a65009caff9e8a15a62`; U662 pageTop `57eb5a43007293a3b29735454294dce3abf4423e`; U663 setResourceTimingBufferSize `6f9f87e626a889e3319b7762776930e7c33899c2`; U665 fetchLater `03806d4139e3ee6c35f4bc897f423e7b6c31300c`. U651, U655–U657, U659, and U664 were not issued because those files already exist. Checker blob `83b20938a64f38693718e3d394eca012d9a3f59b` forbids `fetch(`, `sendBeacon`, `WebSocket`, `EventSource`, `RTCPeerConnection`, and `innerHTML`; `fetchLater` is not that `fetch(` pattern. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M650-01, M652-01 through M654-01, M658-01, M660-01 through M663-01, and M665-01 remain owner-gated. Issue #1 OPEN. Next: visualViewport.pageLeft, AudioWorklet, cancelVideoFrameCallback, PaymentRequest, navigator.credentials, or history.pushState.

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
