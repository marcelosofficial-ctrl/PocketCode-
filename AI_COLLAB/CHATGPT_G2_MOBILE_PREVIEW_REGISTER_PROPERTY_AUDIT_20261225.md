# Unit 285 — CSS.registerProperty boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not register custom CSS properties at runtime. `CSS.registerProperty` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize runtime property registration.

`CSS.registerProperty` lets script define a custom property with a syntax, initial value, and inheritance behavior. That can alter computed styles after the static layout checks have passed. It is distinct from the preview's static style block and from `adoptedStyleSheets`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview, including its static style block |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `registerProperty` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `registerProperty` or `CSS.registerProperty` pattern. The checker requires specific static layout strings. Those checks read the file text. They do not watch properties registered later.
2. The test module has no register-property fixture. Not a test run.
3. The preview uses only static CSS custom properties in `:root`. Script does not call `CSS.registerProperty`.
4. `SECURITY.md` does not define a runtime property-registration policy.

**VERIFIED:** no `registerProperty` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `CSS.registerProperty(...)` call in inline script is not covered by a registration prohibition. The static layout checks can still fail if the required CSS strings are removed from the file. No claim covers `adoptedStyleSheets` or indirect paths.

## Boundary and threat considerations

The relevant surface is `CSS.registerProperty` with a name, syntax, inherits, and initialValue. A script can register a property that later overrides the visibility or layout of boundary text without using `innerHTML`. The preview's safety argument depends on that text staying visible and the required media-query rules remaining in force.

Runtime property registration stays outside Slice 1. A future proposal must separately name which properties may be registered and how the required layout strings remain in force. Do not treat the static CSS checks as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M285-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `registerProperty` or `CSS.registerProperty`.
- Add an inert fixture that calls `CSS.registerProperty` without removing the required static CSS.
- Keep a positive control that the existing static style block remains allowed.
- State that lexical checks do not cover `adoptedStyleSheets` unless that unit is already recorded, and do not cover indirect paths.

M285-01 does not authorize checker or test edits, runtime registration, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `registerProperty` absence.
- **INFERRED:** no register-property-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, stylesheet, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M285-01 remains owner-gated.

**Unit 285 result:** a distinct `CSS.registerProperty` boundary is documented. Do not implement M285-01 without owner approval.
