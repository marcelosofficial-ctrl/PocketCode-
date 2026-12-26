# Unit 661 — CSS.registerProperty boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `CSS.registerProperty`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a registered custom property.

`CSS.registerProperty({name, syntax, inherits, initialValue})` defines a typed custom property. U658 covered `adoptedStyleSheets`. This method is the registration. The preview does not register a property.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`CSS.registerProperty` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `registerProperty` pattern.
2. The test module has no registerProperty fixture. Not a test run.
3. The preview does not call `CSS.registerProperty`.
4. `SECURITY.md` does not define a registered-property policy.

**VERIFIED:** no `registerProperty` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `CSS.registerProperty` call is not covered by U658. No claim covers `CSS.registerProperty` as a stylesheet, or indirect paths.

## Boundary and threat considerations

The relevant surface is `CSS.registerProperty`. A registered property can animate or restyle the preview in ways a plain custom property cannot, including hiding text by animation. This preview does not register properties. Registration is not permission to change how the draft is painted.

`CSS.registerProperty` stays outside Slice 1. A future proposal must keep it separate from `adoptedStyleSheets`. Do not treat U658 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M661-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `registerProperty`.
- Add an inert fixture that calls `CSS.registerProperty` and does not assign `adoptedStyleSheets`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M661-01 does not authorize checker or test edits, CSS registration, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `registerProperty` absence.
- **INFERRED:** no registerProperty-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, CSS, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M661-01 remains owner-gated.

**Unit 661 result:** a distinct `CSS.registerProperty` boundary is documented. Do not implement M661-01 without owner approval.
