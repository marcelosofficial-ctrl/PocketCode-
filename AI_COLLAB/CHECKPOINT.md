# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-25 after U405.

## 2026-12-25 — U400–U405 source-pinned audits complete

Live head before this batch was `3b880d40265939b8e52cb5a7a641ced690cc6c59` (handoff after U399). This batch did not redo U394–U399.

Git blob SHAs unchanged: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 static `test_*` methods); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Re-scanned on 2026-12-25. Absent: `location.reload`, `location.replace`, `getComputedStyle`, `matchMedia`, `visualViewport`, `setHTMLUnsafe`. The checker contains `innerHTML` and does not contain `setHTMLUnsafe`.

| Unit | Report | Commit |
|---|---|---|
| U400 location.reload | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_LOCATION_RELOAD_AUDIT_20261225.md` | `fe4ea855e4c6cc27e6d7d7da299f1775141eceda` |
| U401 location.replace | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_LOCATION_REPLACE_AUDIT_20261225.md` | `94078d0aee77ba245e2762dca016c4507886a25d` |
| U402 getComputedStyle | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_GET_COMPUTED_STYLE_AUDIT_20261225.md` | `43a7144a6f351e9cca046c2e3b74f21d18152e01` |
| U403 matchMedia | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_MATCH_MEDIA_AUDIT_20261225.md` | `3097c14b9474831762e9f4fc31004e9dd9498534` |
| U404 visualViewport | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_VISUAL_VIEWPORT_AUDIT_20261225.md` | `f074fda602050e8f78a65eb479a3d5fb907b043b` |
| U405 setHTMLUnsafe | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_SET_HTML_UNSAFE_AUDIT_20261225.md` | `23cebc9967ad66d38fee2b2f1d3aedc797b35aab` |

U400 is not U393 and is not the `fetch(` ban. U401 is not U400. `location.assign` was absent and is not a unit. U405: `getHTML`, `parseHTMLUnsafe`, `DOMParser`, and `createContextualFragment` were absent in the same scan and are not this unit. M400-01 through M405-01 remain owner-gated. No source/test edits. Tests/CI NOT RUN. Issue #1 OPEN. **Next:** `deviceMemory`, `originAgentCluster`, `location.assign`, `getHTML`, `parseHTMLUnsafe`, `DOMParser`, `createContextualFragment`, or `document.open`. Also still absent and not yet units: `document.evaluate`, `outerText`, `document.prerendering`, `fullscreenElement`, `pointerLockElement`.

Previous U394–U399 checkpoint remains valid for history.
