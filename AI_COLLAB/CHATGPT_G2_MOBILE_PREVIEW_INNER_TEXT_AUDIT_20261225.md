# Unit 422 — innerText boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `innerText`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize innerText reads or writes.

`element.innerText` gets or sets the rendered text content of an element, accounting for CSS visibility and styling. It is distinct from U415 `outerText` and from `textContent`. The checker's bans do not name this property. The preview uses `textContent` for filenames and status.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`innerText` was re-scanned across those bytes on 2026-12-25. Absent. The preview uses `textContent`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `innerText` pattern.
2. The test module has no innerText fixture. Not a test run.
3. The preview does not use `innerText`. Filenames and status use `textContent`.
4. `SECURITY.md` does not define an innerText policy.

**VERIFIED:** no innerText guard, fixture, preview use, or SECURITY policy was found. `textContent` is used and is not this property.

**INFERRED:** a future `element.innerText` read or write in inline script is not covered by existing bans. No claim covers CSS-dependent rendering differences from `textContent`.

## Boundary and threat considerations

The relevant surface is reading or writing rendered text. The preview's boundary text and controls are static nodes rendered with `textContent`. A scripted innerText access is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. innerText can trigger layout and is a different path from the sanitized `textContent` rendering used for untrusted filenames.

innerText stays outside Slice 1. A future proposal must separately name why rendered-text access would be required. Do not treat `textContent` usage or U415 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M422-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `innerText`.
- Add an inert fixture that uses `innerText` and does not use `textContent`.
- Keep a positive control that the existing `textContent` filename rendering remains allowed.
- State that lexical checks do not cover layout side-effects or indirect paths.

M422-01 does not authorize checker or test edits, innerText usage, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `innerText` absence; `textContent` is used.
- **INFERRED:** no innerText-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M422-01 remains owner-gated.

**Unit 422 result:** a distinct `innerText` boundary is documented. Do not implement M422-01 without owner approval.
