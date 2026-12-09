# Unit 195 — mobile preview Web Share API egress guard audit

**Status:** DONE — exact-head static source/test inventory only  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `facabad9a738501eeb92646c767052bb8dcaf090`

## Scope and prior-work separation

This audit checks whether the mobile-preview static checker blocks the browser Web Share API as an outbound handoff route. It is distinct from U188 script navigation, U189 form submission, U190 declarative navigation, U191 external-resource loading, U194 File System Access writes, and U176–180 browser persistence. It does not repeat clipboard-write behavior: the preview intentionally copies only a fixed, non-draft illustrative sample.

## Exact source/test pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

All files were fetched from the reviewed branch. The focused checker test file contains 252 statically counted `test_*` methods.

## Verified source facts

1. `FORBIDDEN_SCRIPT` blocks fetch/XHR/WebSocket/EventSource/sendBeacon/WebTransport/WebRTC, browser persistence, workers, dynamic code, file-content readers, clipboard reads and other listed script capabilities. It does not name `navigator.share(`.
2. The checker separately blocks script navigation, form/markup/resource paths covered by prior audits, and `download=` markup. None of those rules blocks a native OS share sheet.
3. The 252-method focused test suite has no `navigator.share` or `navigator.canShare` reference and no share-API mutation fixture.
4. The pinned preview HTML contains no Web Share API references. Its only clipboard write is the fixed illustrative sample, with an explicit user action and a manual-selection fallback.
5. The security requirements describe upload and outbound-network restrictions, but do not explicitly name OS-mediated share targets.

## Finding — native share handoff is not covered by the no-egress checker

**INFERRED checker gap:** an inline-script mutation can call `navigator.share({text: editor.value})`, or pass selected `File` objects through `navigator.share({files: ...})`, without matching the currently inspected forbidden-script patterns. The browser presents a user-mediated share sheet; the selected target can receive text, URLs or files. This is not silent network transmission: the user must invoke the share operation and select a destination. Nevertheless, it creates an outbound data path that bypasses the preview's explicit no-upload/no-submission boundary, and a file-object share can transfer selected file content without using the blocked FileReader/arrayBuffer/text APIs.

The current page does not use this API. This finding concerns future or injected inline-script changes and the checker’s ability to preserve the current boundary.

## Bounded regression proposal

**M195-01 — owner-gated only:** add focused inline-script mutation fixtures for:
- `navigator.share({text: editor.value})`;
- `navigator.share({files: Array.from(picker.files)})`.

Both should produce a forbidden outbound-share checker error while the unmodified preview remains accepted. The guard need only reject the invocation surface `navigator.share(`; `navigator.canShare()` is a capability query, not itself a transfer, and need not be rejected unless the owner chooses a broader policy. Keep the existing fixed-sample clipboard write permitted. Do not claim the static regex proves that all OS/share integrations or indirect aliases are blocked.

## Evidence classification and boundaries

- **VERIFIED:** branch/HEAD and source blob pins; checker pattern inventory; 252 static test-method count; absence of Web Share API references in current preview and focused tests.
- **INFERRED:** direct `navigator.share(` mutation paths are not matched by the inspected checker.
- **NOT RUN:** checker, Python tests, CI, browser/share-sheet, accessibility, device, runtime, provider, storage or host validation.
- **UNCHANGED:** no source, test, preview HTML, security policy, runtime, provider, storage, transport, origin or host edits. No owner decision, G2 implementation authorization, spend or external action.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

**Unit 195 result:** completed a distinct static-checker audit of native OS-mediated Web Share egress. M195-01 is a bounded, owner-gated regression proposal. Next: Unit 196, refresh the live queue and continue exact-head inventory without duplicating M135–M195.
