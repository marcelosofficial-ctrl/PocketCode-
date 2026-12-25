# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-25 after U278.

## 2026-12-25 — U273–U278 source-pinned audits complete

Reviewed source pins at `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`. Recomputed Git blob SHAs: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 static `test_*` methods); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Re-scanned those bytes on 2026-12-25. Absent: `titlebar-area`, `fencedframe`, `browsingTopics`, `attributionSrc`, `popover`, `showPopover`, `requestIdleCallback`, `cancelIdleCallback`.

| Unit | Report | Commit |
|---|---|---|
| U273 titlebar-area CSS | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_TITLEBAR_AREA_CSS_AUDIT_20261225.md` | `f0309042c062bfab552f883bce9196d51f4287fb` |
| U274 Fenced Frames | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_FENCED_FRAMES_AUDIT_20261225.md` | `5cec8a5f985d7e573b121ca6380a8875731b9f8b` |
| U275 Topics | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_TOPICS_API_AUDIT_20261225.md` | `0dad90650c021ee3a2a9d0abadbb9556117c5499` |
| U276 Attribution Reporting | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_ATTRIBUTION_REPORTING_AUDIT_20261225.md` | `e163f067e0372d98e1fae9dcecd0910d1c231a89` |
| U277 Popover | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_POPOVER_API_AUDIT_20261225.md` | `7b8beae14f02d20aaf725fe9a30329246d57a86d` |
| U278 requestIdleCallback | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_REQUEST_IDLE_CALLBACK_AUDIT_20261225.md` | `676cb4b6643bedf5cfc57b9ff9cb77b4a0e35a86` |

U274: the existing `iframe`/`img`/`link` src rule does not match `fencedframe`. U276 did not scan `registerSource` or attribution response headers. U278 is the dedicated idle-callback unit; `setTimeout` is still not a ban. M273-01 through M278-01 remain owner-gated. No source/test edits. Tests/CI NOT RUN. Issue #1 OPEN. **Next:** `designMode`, `<dialog` / `showModal`, `window.open`, `createImageBitmap`, `OffscreenCanvas`, `adoptedStyleSheets`, or `registerProperty`. All were absent in the same scan.

Previous U267–U272 checkpoint remains valid for history.
