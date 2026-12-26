# Unit 417 — XMLSerializer boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `XMLSerializer`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize XML serialization of the DOM.

`new XMLSerializer().serializeToString(node)` turns a node into a markup string. It is a read. It is distinct from U409 `getHTML`, which is the HTML serializer, and from U411 `DOMParser`, which parses a string. The `outerHTML` ban does not match `XMLSerializer`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`XMLSerializer` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `XMLSerializer` or `serializeToString` pattern. `serializeToString` was included in this same scan and was absent.
2. The test module has no XML-serializer fixture. Not a test run.
3. The preview does not serialize a node. Filenames use `textContent`.
4. `SECURITY.md` does not define an XML-serialization policy.

**VERIFIED:** no XMLSerializer guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `serializeToString` call is not covered by the `outerHTML` ban or by U409. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `serializeToString(node)`. The result is a markup string of that node and its descendants. For a textarea, serialization uses the element's original text, not necessarily the live `.value`. The string can still copy structure and attributes, and it can be stored or sent. This preview does not need a markup copy of itself. A serializer is not permission to export the page.

`XMLSerializer` stays outside Slice 1. A future proposal must separately name which node may be serialized and whether the string may leave the page. Do not treat U409 or the `outerHTML` ban as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M417-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `XMLSerializer`.
- Add an inert fixture that calls `serializeToString` and does not call `getHTML` or read `outerHTML`.
- Keep the existing `outerHTML` ban. Keep a positive control that `textContent` remains allowed.
- State that lexical checks do not cover indirect paths.

M417-01 does not authorize checker or test edits, XML serialization, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `XMLSerializer` and `serializeToString` absence.
- **INFERRED:** no XMLSerializer-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, serializer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M417-01 remains owner-gated.

**Unit 417 result:** a distinct `XMLSerializer` boundary is documented. Do not implement M417-01 without owner approval.
