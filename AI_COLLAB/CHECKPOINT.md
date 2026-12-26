# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-26 after U665.

## 2026-12-26 — U650, U652–U654, U658, and U660–U665

Live head before this batch was `5f9eb1ccd9ed74ea50925b257fa0073ce4436bde` (after U649). This batch did not redo U634–U649. U651, U655–U657, U659, and U664 were not issued: postMessage, SpeechRecognition, captureStream, setHTMLUnsafe, getDisplayMedia, and requestVideoFrameCallback files already exist.

Git blob SHAs unchanged: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 static `test_*` methods); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

Re-read of `FORBIDDEN_SCRIPT` on 2026-12-26 confirms `fetch(`, `sendBeacon(`, `WebSocket`, `EventSource`, `RTCPeerConnection`, and `innerHTML` are already forbidden. `\bfetch\s*\(` does not match `fetchLater(`.

| Unit | Report | Commit |
|---|---|---|
| U650 offsetTop | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_VISUAL_VIEWPORT_OFFSET_TOP_AUDIT_20261225.md` | `aff1af7e4e1aa75abf994ff50502725b82e38c05` |
| U652 AudioContext | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_AUDIO_CONTEXT_AUDIT_20261225.md` | `e133bed783abc84ead060a82d07f657d4e4ed397` |
| U653 clearResourceTimings | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_CLEAR_RESOURCE_TIMINGS_AUDIT_20261225.md` | `7743e4a74f029ac8bdfd786ec8677730e0fae0b8` |
| U654 window.navigation | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_WINDOW_NAVIGATION_AUDIT_20261225.md` | `0ef4ccc6aa2324042d700033da105e0d540334ef` |
| U658 adoptedStyleSheets | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_ADOPTED_STYLE_SHEETS_AUDIT_20261225.md` | `a411f0e4909d110435058ef5194eab32d03e0778` |
| U660 OfflineAudioContext | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_OFFLINE_AUDIO_CONTEXT_AUDIT_20261225.md` | `0ae5928d40341e88ead8379d7be797523bc9ba29` |
| U661 CSS.registerProperty | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_CSS_REGISTER_PROPERTY_AUDIT_20261225.md` | `8feee7548ab8191fc80b6a65009caff9e8a15a62` |
| U662 pageTop | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_VISUAL_VIEWPORT_PAGE_TOP_AUDIT_20261225.md` | `57eb5a43007293a3b29735454294dce3abf4423e` |
| U663 setResourceTimingBufferSize | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_SET_RESOURCE_TIMING_BUFFER_SIZE_AUDIT_20261225.md` | `6f9f87e626a889e3319b7762776930e7c33899c2` |
| U665 fetchLater | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_FETCH_LATER_AUDIT_20261225.md` | `03806d4139e3ee6c35f4bc897f423e7b6c31300c` |

U650 is not U645. U653 is not U634. U660 is not U652. U662 is not U650. U663 is not U653. U665 is not the `fetch(` ban. No source/test edits. Tests/CI NOT RUN. Issue #1 OPEN. **Next:** `visualViewport.pageLeft`, `AudioWorklet`, `cancelVideoFrameCallback`, `PaymentRequest`, `navigator.credentials`, or `history.pushState`.

Previous U634–U649 checkpoint remains valid for history.
