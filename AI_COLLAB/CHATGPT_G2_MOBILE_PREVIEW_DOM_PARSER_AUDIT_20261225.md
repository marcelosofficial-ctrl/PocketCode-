# Unit 411 — DOMParser boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `DOMParser`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize parsing a string into a document.

`new DOMParser().parseFromString(markup, type)` builds a document from a string. The type can be `text/html` or an XML type. That is distinct from U410 `parseHTMLUnsafe` and from U405 `setHTMLUnsafe`. The `innerHTML` ban does not match `DOMParser`. Parsing does not by itself insert the result into the open page.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`DOMParser` was re-scanned across those bytes on 2026-12-25. `XMLSerializer` was also absent and is not this unit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `DOMParser` or `parseFromString` pattern. It does forbid `innerHTML` and `document.write`.
2. The test module has no `DOMParser` fixture. Not a test run.
3. The preview does not parse markup from a string.
4. `SECURITY.md` does not define a DOMParser policy.

**VERIFIED:** no DOMParser guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new DOMParser().parseFromString(html, "text/html")` call is not covered by the `innerHTML` ban or by U410. A following assignment to `innerHTML` can still trip that separate ban. No claim covers `XMLSerializer` or `createContextualFragment`, which were absent in the same scan and are not this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is the constructor and `parseFromString`. An HTML parse builds real elements from the string, including whatever the browser's HTML parser accepts. Those nodes can later be moved into the page. An XML parse can also be used to read a file's markup if one were loaded. This preview does not read file contents and does not parse markup. A parser is not permission to turn a string, or a future file, into live nodes.

`DOMParser` stays outside Slice 1. A future proposal must separately name the input type and whether any resulting node may enter the open document. Do not treat U405, U410, or the `innerHTML` ban as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M411-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `DOMParser`.
- Add an inert fixture that calls `parseFromString` with `text/html` and does not assign `innerHTML` or call `parseHTMLUnsafe`.
- Keep the existing `innerHTML` ban. Keep a positive control that `textContent` remains allowed.
- State that lexical checks do not cover `XMLSerializer` or `createContextualFragment` unless those units are added, and do not cover indirect paths.

M411-01 does not authorize checker or test edits, DOM parsing, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `DOMParser` absence. `XMLSerializer` was also absent and is not this unit.
- **INFERRED:** no DOMParser-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, parser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M411-01 remains owner-gated.

**Unit 411 result:** a distinct `DOMParser` boundary is documented. Do not implement M411-01 without owner approval.
