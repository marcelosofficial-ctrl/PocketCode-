# Unit 399 — getSelection boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getSelection`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize reading the document selection.

`window.getSelection()` returns the document's `Selection`. It is distinct from U389 `execCommand`, which issues editing commands, and from the textarea's own `selectionStart` and `selectionEnd`. Those two textarea properties were not this scan. On a normal textarea, `getSelection()` often does not return the text selected inside the control. It does return a selection in the rest of the document, including a contenteditable region.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getSelection` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getSelection` pattern.
2. The test module has no selection fixture. Not a test run.
3. The preview does not call `getSelection`. It reads the textarea through `.value` in the handlers it already has.
4. `SECURITY.md` does not define a document-selection policy.

**VERIFIED:** no `getSelection` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `getSelection()` call in inline script is not covered by a selection prohibition. No claim covers `selectionStart`, `selectionEnd`, or `createRange`, which were not this identifier, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getSelection()`, `toString()`, and the anchor and focus nodes. Script can read whatever the user has selected in the document. If a future edit made the page or a region contenteditable, that would include draft text. U272 already left contenteditable outside Slice 1. A selection API is not permission to copy the highlighted text out of the page.

`getSelection` stays outside Slice 1. A future proposal must separately name which selection may be read. Do not treat U389 or the textarea `.value` reads as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M399-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getSelection`.
- Add an inert fixture that calls `getSelection().toString()` and does not call `execCommand`.
- Keep a positive control that the existing `.value` reads remain allowed.
- State that lexical checks do not cover `selectionStart` unless that unit is added, and do not cover indirect paths.

M399-01 does not authorize checker or test edits, selection reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getSelection` absence.
- **INFERRED:** no getSelection-specific direct guard. Textarea `selectionStart` was not scanned.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, selection, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M399-01 remains owner-gated.

**Unit 399 result:** a distinct `getSelection` boundary is documented. Do not implement M399-01 without owner approval.
