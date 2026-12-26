# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-25 after U360.

## 2026-12-25 — U358–U360 source-pinned audits complete

Reviewed source pins at `427b6abbcaa9971c0418cab0bc29544dd290d702`. Recomputed Git blob SHAs: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 static `test_*` methods); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Re-scanned those bytes on 2026-12-25. Absent: `navigator.appCodeName`, `document.domain`, `window.parent`. Note: `scheduler.postTask` was already audited as U270; not re-done. WebAuthn was already U227; PaymentRequest was already U217; Battery was already U241; Vibration was already U219; Gamepad was already U220; visibilityState was already U320; pushState was already U294; userAgentData was already U289; designMode was already U279; not re-done.

| Unit | Report | Commit |
|---|---|---|
| U358 navigator.appCodeName | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_NAVIGATOR_APPCODENAME_AUDIT_20261225.md` | `cbbf29014fc32600349701a40c3c4989180b05e8` |
| U359 document.domain | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_DOCUMENT_DOMAIN_AUDIT_20261225.md` | `7d4dd8e84ebf2a37d0ac2bb54cfa17be30560ead` |
| U360 window.parent | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_WINDOW_PARENT_AUDIT_20261225.md` | `5a997cdf363f8a4895d260992591f806408189d6` |

M358-01 through M360-01 remain owner-gated. No source/test edits. Tests/CI NOT RUN. Issue #1 OPEN. **Next:** continue sequential G2 boundary scan for remaining uncovered web APIs (examples: `navigator.appVersion`, `document.referrer`, `window.top`, etc.). All candidates must be confirmed absent before writing the unit.

Previous U355–U357 checkpoint remains valid for history.
