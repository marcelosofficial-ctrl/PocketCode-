# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-25 after U387.

## 2026-12-25 — U382–U387 source-pinned audits complete

Live head before this batch was `2f69851df3da1e9536f358afe1c2dcb3a0c2cf5d` (U381 indexed). Another chat had already finished U285–U381. This batch did not redo those units.

Git blob SHAs, same bytes as the U381 checkpoint: checker `83b20938a64f38693718e3d394eca012d9a3f59b`; tests `cb7d004b87f7b63bae02d79a7bf7218c997edf16` (252 static `test_*` methods); preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. Re-scanned on 2026-12-25. Absent: `setInterval`, `queueMicrotask`, `requestAnimationFrame`, `cancelAnimationFrame`, `customElements`, `attachShadow`, `shadowRoot`, `WebAssembly`.

| Unit | Report | Commit |
|---|---|---|
| U382 setInterval | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_SETINTERVAL_AUDIT_20261225.md` | `754b35ab8cba4cafc182a9f222755bd4821f1113` |
| U383 queueMicrotask | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_QUEUE_MICROTASK_AUDIT_20261225.md` | `966a6209ef68777752e53dbe93cd8a9a8a539d65` |
| U384 requestAnimationFrame | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_REQUEST_ANIMATION_FRAME_AUDIT_20261225.md` | `adf7677872b5ae03eb9132d51e8d0f46ddd351f3` |
| U385 customElements | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_CUSTOM_ELEMENTS_AUDIT_20261225.md` | `13b5279fcb3ba750a256aceeb559087aeccb4408` |
| U386 attachShadow | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_ATTACH_SHADOW_AUDIT_20261225.md` | `d2832c9351359f1fff2eeba4c773fd4530d13ba8` |
| U387 WebAssembly | `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_WEBASSEMBLY_AUDIT_20261225.md` | `c42072af60a934e0d2ddebbb6fe8efa1677f28cb` |

U382 is not U286 `setTimeout`. U384 is not U278 `requestIdleCallback`. U385 is not U386. U387: `eval(` and `new Function(` bans do not match `WebAssembly`. The checker only rejects `inert` on the task-status region; that is not a global `inert` ban and was not a unit here. M382-01 through M387-01 remain owner-gated. No source/test edits. Tests/CI NOT RUN. Issue #1 OPEN. **Next:** `SpeechRecognition`, `execCommand`, `navigator.gpu`, `crossOriginIsolated`, `captureStream`, `history.back` / `history.go`, `periodicSync`, `document.forms`, or `window.toolbar`. All were absent in the same scan.

Previous U379–U381 checkpoint remains valid for history. Full U244–U381 index text remains at INDEX blob `6caaafbf67fe2219f57765b39c324196a9b25d36` in commit `2f69851df3da1e9536f358afe1c2dcb3a0c2cf5d`.
