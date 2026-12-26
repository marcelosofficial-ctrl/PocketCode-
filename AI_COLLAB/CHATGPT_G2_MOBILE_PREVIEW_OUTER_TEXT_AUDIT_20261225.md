# Unit 415 — outerText boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `outerText`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize reading or replacing an element and its text.

`outerText`, where a browser still implements it, reads the rendered text of an element or replaces the element with that text. It is distinct from `textContent`, which the preview uses for filenames, and from `innerHTML`, which is banned. `innerText` was not this scan. Do not treat this unit as an `innerText` finding.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`outerText` was re-scanned across those bytes on 2026-12-25. The checker contains `innerHTML` and `outerHTML`. It does not contain `outerText`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `outerText` pattern.
2. The test module has no `outerText` fixture. Not a test run.
3. The preview sets filenames with `textContent`. It does not read or assign `outerText`.
4. `SECURITY.md` does not define an `outerText` policy.

**VERIFIED:** no `outerText` guard, fixture, preview use, or SECURITY policy was found. The `outerHTML` ban is a different spelling.

**INFERRED:** a future `element.outerText` read or assignment is not covered by the `outerHTML` or `innerHTML` bans. No claim covers `innerText`, which was not scanned, or indirect paths.

## Boundary and threat considerations

The relevant surface is getting and setting `outerText`. A read returns rendered text, which can include text from children. A write can replace the whole element, which could remove a boundary statement or a control and leave a text node behind. `textContent` does not do that replacement of the element itself. An `outerText` assignment is not permission to rewrite the page as plain text.

`outerText` stays outside Slice 1. A future proposal must separately name which element may be read or replaced. Do not treat `textContent` or the `outerHTML` ban as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M415-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `outerText`.
- Add an inert fixture that assigns `outerText` and does not assign `outerHTML` or `innerHTML`.
- Keep a positive control that the existing `textContent` filename rendering remains allowed.
- State that lexical checks do not cover `innerText` unless that unit is added, and do not cover indirect paths.

M415-01 does not authorize checker or test edits, `outerText`, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `outerText` absence; `outerHTML` ban exists and is a different name.
- **INFERRED:** no outerText-specific direct guard. `innerText` was not scanned.
- **UNKNOWN:** which current browsers still implement `outerText`.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, text, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M415-01 remains owner-gated.

**Unit 415 result:** a distinct `outerText` boundary is documented. Do not implement M415-01 without owner approval.
