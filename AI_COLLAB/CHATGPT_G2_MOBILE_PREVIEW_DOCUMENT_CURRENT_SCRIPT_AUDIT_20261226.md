# Unit 827 — document.currentScript boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.currentScript`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.currentScript access.

`document.currentScript` returns the script element currently being processed. It is distinct from U826 `navigator.userActivation` and U818 `document.scripts`. The preview does not access document.currentScript.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.currentScript` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `currentScript` pattern.
2. The test module has no document.currentScript fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `currentScript` use.
4. `SECURITY.md` does not define a document.currentScript policy.

**VERIFIED:** no `document.currentScript` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.currentScript` access is not covered by U818 or by existing bans. No claim covers other script-related properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.currentScript`. Script can access the currently executing script element, which can contribute to script observations. This preview does not access document.currentScript. Accessing document.currentScript is not permission to inspect or modify scripts.

`document.currentScript` stays outside Slice 1. A future proposal must separately name related script properties. Do not treat U818 or ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M827-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `currentScript`.
- Add an inert fixture that reads `document.currentScript` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `scripts` unless that name is added, and do not cover indirect paths.

M827-01 does not authorize checker or test edits, document.currentScript access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `currentScript` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.currentScript-specific direct guard. Related script properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.currentScript, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M827-01 remains owner-gated.

**Unit 827 result:** a distinct `document.currentScript` boundary is documented. Do not implement M827-01 without owner approval.
