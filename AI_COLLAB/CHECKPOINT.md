# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-25 after U316.

## 2026-12-25 — U311–U316 source-pinned audits complete

Reviewed source pins at `2eb4c4f4c91d9e477e046ee532cd30a8f08564b7`. Recomputed Git blob SHAs: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 static `test_*` methods); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Re-scanned those bytes on 2026-12-25. Absent: `navigator.bluetooth`, `navigator.usb`, `navigator.serial`, `window.speechSynthesis`, `document.hasFocus`, `navigator.share`. Note: `scheduler.postTask` was already audited as U270; not re-done.

| Unit | Report | Commit |
|---|---|---|
| U311 navigator.bluetooth | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_NAVIGATOR_BLUETOOTH_AUDIT_20261225.md` | `81db4c05dca0f3569e98e81a5b54359cd3a40173` |
| U312 navigator.usb | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_NAVIGATOR_USB_AUDIT_20261225.md` | `47a2c7abab1442f7636dd856df61416b87fec2f3` |
| U313 navigator.serial | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_NAVIGATOR_SERIAL_AUDIT_20261225.md` | `03dc02a1871509c844fbe7495833d531fa69461f` |
| U314 speechSynthesis | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_SPEECH_SYNTHESIS_AUDIT_20261225.md` | `d6be24a03bbc84d5b4977d0a53ca7d997b7cb7ba` |
| U315 document.hasFocus | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_HASFOCUS_AUDIT_20261225.md` | `50c5ed0e56c00827651e58efaadcc3b15c95539e` |
| U316 navigator.share | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_NAVIGATOR_SHARE_AUDIT_20261225.md` | `6eafecdd91309b57c9ee27d45ab684eb585a6102` |

M311-01 through M316-01 remain owner-gated. No source/test edits. Tests/CI NOT RUN. Issue #1 OPEN. **Next:** continue sequential G2 boundary scan for remaining uncovered web APIs (examples: `navigator.hid`, `navigator.midi` (already U243), `window.Notification`, `navigator.permissions`, `document.visibilityState`, etc.). All candidates must be confirmed absent before writing the unit.

Previous U305–U310 checkpoint remains valid for history.
