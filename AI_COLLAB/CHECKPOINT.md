# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-25 after U447.

## 2026-12-25 — U442–U447 source-pinned audits complete

Another chat had already committed U430–U441. A racing write created `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_VISIBILITY_STATE_AUDIT_20261225.md`. That file is now a pointer, not a unit. Canonical U432 is `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_DOCUMENT_VISIBILITY_STATE_AUDIT_20261225.md` at `a17ecc4934e12a05257df7eba4dcf7881a62e1d3`. Pointer commit: `51a7e317416a788f17e17489ce6eaaa8dc02455d`.

Git blob SHAs unchanged: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 static `test_*` methods); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Absent: `fullscreenchange`, `pointerlockchange`, `pictureInPictureEnabled`, `fullscreenerror`, `pointerlockerror`, `enterpictureinpicture`, `leavepictureinpicture`.

| Unit | Report | Commit |
|---|---|---|
| U442 fullscreenchange | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_FULLSCREEN_CHANGE_AUDIT_20261225.md` | `47405cc20cda73461eecd11e40c8fecb19671d95` |
| U443 pointerlockchange | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_POINTER_LOCK_CHANGE_AUDIT_20261225.md` | `a4298ea0504889a3020cc77e0392fd10a911c220` |
| U444 pictureInPictureEnabled | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_PICTURE_IN_PICTURE_ENABLED_AUDIT_20261225.md` | `ad298016464649a64fb32dacb29acd420fafa097` |
| U445 fullscreenerror | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_FULLSCREEN_ERROR_AUDIT_20261225.md` | `421472257cce645fd33ccb980c3659f8f6d270d9` |
| U446 pointerlockerror | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_POINTER_LOCK_ERROR_AUDIT_20261225.md` | `f6819ca04981f82cd2358901bf89e51d423df171` |
| U447 enterpictureinpicture | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_ENTER_PICTURE_IN_PICTURE_AUDIT_20261225.md` | `5e54ebb0abb528c80afcb248a7a2f912336a8967` |

U442 is not U427 or U431. U445 is not U442. U447 is not U433. `leavepictureinpicture` is absent and not its own unit. M442-01 through M447-01 remain owner-gated. No source/test edits. Tests/CI NOT RUN. Issue #1 OPEN. **Next:** `leavepictureinpicture`, `setPointerCapture`, `releasePointerCapture`, `requestStorageAccess`, `navigator.storage`, or `launchQueue`. Also absent: `storage.estimate`, `storage.persist`, `importNode`, `moveBefore`, `webkitdirectory`.

Previous U436–U441 checkpoint remains valid for history.
