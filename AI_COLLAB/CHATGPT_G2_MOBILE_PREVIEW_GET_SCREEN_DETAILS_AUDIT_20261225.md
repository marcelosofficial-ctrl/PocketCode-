# Unit 623 — window.getScreenDetails boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `window.getScreenDetails`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize the Window Management API.

`window.getScreenDetails()` returns the screens, including labels and positions when the user allows it. U567 covered `screen.colorDepth`. U572 covered `screen.pixelDepth`. This method is the multi-screen list. The preview does not call it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getScreenDetails` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getScreenDetails` pattern.
2. The test module has no getScreenDetails fixture. Not a test run.
3. The preview does not call `window.getScreenDetails`.
4. `SECURITY.md` does not define a multi-screen policy.

**VERIFIED:** no `getScreenDetails` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `window.getScreenDetails()` call is not covered by U567 or U572. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `getScreenDetails`. The list can name extra monitors and where they sit. That is a map of the user's desk, not a color depth. This preview does not ask. Screen details are not permission to enumerate displays.

`window.getScreenDetails` stays outside Slice 1. A future proposal must separately name `screen.colorDepth`. Do not treat U567 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M623-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getScreenDetails`.
- Add an inert fixture that calls `window.getScreenDetails` and does not read `screen.colorDepth`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M623-01 does not authorize checker or test edits, screen enumeration, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getScreenDetails` absence.
- **INFERRED:** no getScreenDetails-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, screens, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M623-01 remains owner-gated.

**Unit 623 result:** a distinct `window.getScreenDetails` boundary is documented. Do not implement M623-01 without owner approval.
