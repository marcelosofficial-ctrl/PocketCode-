# Unit 426 — window.find boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `window.find`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a scripted find-in-page.

`window.find` is a non-standard function some browsers still expose. It searches the document for a string and can highlight a match. It is distinct from U414 `document.evaluate` and from the browser's own find UI. Whether the live textarea value is included depends on the browser. This unit does not claim that it is.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.find` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `window.find` pattern.
2. The test module has no `window.find` fixture. Not a test run.
3. The preview does not call `window.find`. It does not highlight or scroll to a search string.
4. `SECURITY.md` does not define a find-in-page policy.

**VERIFIED:** no `window.find` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `window.find(text)` call is not covered by the XPath audit. No claim covers the browser's own find command, which is outside the file, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.find` and its extra arguments, which in some browsers include case, backwards, wrap, whole word, and search-in-frames flags. A true result means a match was found in the document. Script can use that as an oracle. It can also move the selection. This preview does not search its own text. A find function is not permission to probe the page or the draft.

`window.find` stays outside Slice 1. A future proposal must separately name what may be searched. Do not treat U414 as this function. Support is **UNKNOWN** and was **NOT RESEARCHED**.

## M426-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `window.find`.
- Add an inert fixture that calls `window.find` and does not call `document.evaluate`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover the browser's own find command, and do not cover indirect paths.

M426-01 does not authorize checker or test edits, find-in-page, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `window.find` absence.
- **INFERRED:** no window.find-specific direct guard.
- **UNKNOWN:** which current browsers still implement `window.find`.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, find, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M426-01 remains owner-gated.

**Unit 426 result:** a distinct `window.find` boundary is documented. Do not implement M426-01 without owner approval.
