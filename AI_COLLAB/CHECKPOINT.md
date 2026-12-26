# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-25 after U399.

## 2026-12-25 — U394–U399 source-pinned audits complete

Live head before this batch was `e6319ef97d4be8f6ab98460c8bdbf887ee384cd6` (U391 wording correction). This batch did not redo U388–U393.

Git blob SHAs unchanged: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 static `test_*` methods); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Re-scanned on 2026-12-25. Absent: `periodicSync`, `SyncManager`, `BackgroundSync`, `document.forms`, `window.toolbar`, `window.menubar`, `window.locationbar`, `requestVideoFrameCallback`, `scheduler.yield`, `getSelection`.

A follow-up search of the same bytes found no `<form`, no `selectionStart`, no `personalbar`, and no `scrollbars`. Those four are not units yet. U395 did not claim the form-tag result; this checkpoint does. U396 did not scan `personalbar` or `scrollbars`. U399 did not scan `selectionStart`.

| Unit | Report | Commit |
|---|---|---|
| U394 Periodic Background Sync | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_PERIODIC_SYNC_AUDIT_20261225.md` | `5b0b5606f30e0080f833a38ca3043f5af1f1498b` |
| U395 document.forms | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_DOCUMENT_FORMS_AUDIT_20261225.md` | `531a6c03808b16565308f6ef0efef3c239cc5431` |
| U396 window chrome bars | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_WINDOW_CHROME_BARS_AUDIT_20261225.md` | `770ce80f2fd4b855138290bc3e887d6078a26b57` |
| U397 requestVideoFrameCallback | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_REQUEST_VIDEO_FRAME_CALLBACK_AUDIT_20261225.md` | `dc5f38baa9c4915121731ecf3fb09c02c57c365b` |
| U398 scheduler.yield | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_SCHEDULER_YIELD_AUDIT_20261225.md` | `b7b9c05309238b8d506c509a4cc0e8a8946d0f33` |
| U399 getSelection | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_GET_SELECTION_AUDIT_20261225.md` | `87ef048334b2adda5197914a298c94ed3fe6f237` |

U394: the `serviceWorker` ban is not a periodicSync ban. U396 is not U381. U397 is not U384. U398 is not a ban added by U270. M394-01 through M399-01 remain owner-gated. No source/test edits. Tests/CI NOT RUN. Issue #1 OPEN. **Next:** `location.reload`, `location.replace`, `getComputedStyle`, `matchMedia`, `visualViewport`, `setHTMLUnsafe`, `deviceMemory`, or `originAgentCluster`. Also absent and not yet units: `document.prerendering`, `document.wasDiscarded`, `fullscreenElement`, `pointerLockElement`, `getAnimations`, `CSS.paintWorklet`, `FontFace`, `checkVisibility`, `navigation.canGoBack`, `document.timeline`.

Previous U388–U393 checkpoint remains valid for history.
