# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-25 after U363.

## 2026-12-25 — U361–U363 source-pinned audits complete

Reviewed source pins at `3cac3e48fb68508b9ec0f6cafd08c1881436575b`. Recomputed Git blob SHAs: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 static `test_*` methods); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Re-scanned those bytes on 2026-12-25. Absent: `navigator.appVersion`, `document.referrer`, `window.top`. Note: `scheduler.postTask` was already audited as U270; not re-done. WebAuthn was already U227; PaymentRequest was already U217; Battery was already U241; Vibration was already U219; Gamepad was already U220; visibilityState was already U320; pushState was already U294; userAgentData was already U289; designMode was already U279; not re-done.

| Unit | Report | Commit |
|---|---|---|
| U361 navigator.appVersion | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_NAVIGATOR_APPVERSION_AUDIT_20261225.md` | `d4b0efab94692ba125495005d7cf9b0be783d32e` |
| U362 document.referrer | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_DOCUMENT_REFERRER_AUDIT_20261225.md` | `8182b98eedda9b973b8a189068450b03d0bfee23` |
| U363 window.top | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_WINDOW_TOP_AUDIT_20261225.md` | `9f0c0602a6c8c4e30c0ce080accdbff01735ddfc` |

M361-01 through M363-01 remain owner-gated. No source/test edits. Tests/CI NOT RUN. Issue #1 OPEN. **Next:** continue sequential G2 boundary scan for remaining uncovered web APIs (examples: `navigator.userAgent`, `document.title`, `window.self`, etc.). All candidates must be confirmed absent before writing the unit.

Previous U358–U360 checkpoint remains valid for history.
