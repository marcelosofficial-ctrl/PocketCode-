# Unit 465 — contentWindow boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `contentWindow`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize reaching into a child frame.

`HTMLIFrameElement.contentWindow` is the window inside a frame. It is the downward direction. U463 `window.parent` and U464 `window.top` are the upward direction. `contentDocument` and `srcdoc` were absent in the same scan of these bytes and are not this property. This unit does not claim the preview has no `<iframe>` tag unless that tag search is stated separately. The `contentWindow` identifier itself is absent.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`contentWindow`, `contentDocument`, and `srcdoc` were re-scanned across those bytes on 2026-12-25. All three were absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `contentWindow` pattern.
2. The test module has no `contentWindow` fixture. Not a test run.
3. The preview script does not read `contentWindow`.
4. `SECURITY.md` does not define a child-frame policy.

**VERIFIED:** no `contentWindow` guard, fixture, preview use, or SECURITY policy was found. `contentDocument` and `srcdoc` are also absent and are not this unit.

**INFERRED:** a future `iframe.contentWindow` read is not covered by U463 or U464. No claim covers an `<iframe>` tag by itself, which was not this identifier, or indirect paths.

## Boundary and threat considerations

The relevant surface is `contentWindow` and calls made on it, including `postMessage` and, for a same-origin child, reading its document. A child frame is another document. It can load remote content. This preview does not embed one. A child window is not permission to run or read another document inside the page.

`contentWindow` stays outside Slice 1. A future proposal must separately name the frame's origin and what may be read or sent. Do not treat U463 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M465-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `contentWindow`.
- Add an inert fixture that reads `contentWindow` and does not read `window.parent` or `window.top`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover an `<iframe>` tag or `srcdoc` unless those names are added, and do not cover indirect paths.

M465-01 does not authorize checker or test edits, child frames, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `contentWindow`, `contentDocument`, and `srcdoc` absence.
- **INFERRED:** no contentWindow-specific direct guard. An `<iframe>` tag was not this identifier.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, frames, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M465-01 remains owner-gated.

**Unit 465 result:** a distinct `contentWindow` boundary is documented. Do not implement M465-01 without owner approval.
