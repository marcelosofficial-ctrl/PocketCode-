# Unit 858 — window.name boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.name`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize window.name access.

`window.name` is a string property of the window. It is distinct from other window properties. The preview does not access window.name.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.name` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `name` pattern for the window property.
2. The test module has no window.name fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `name` use.
4. `SECURITY.md` does not define a window.name policy.

**VERIFIED:** no `window.name` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.name` access is not covered by existing bans. No claim covers other window properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.name`. Script can read or set the window name. This preview does not access window.name. Accessing window.name is not permission to identify or communicate via window name.

`window.name` stays outside Slice 1. A future proposal must separately name related window properties. Do not treat other window access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M858-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `name`.
- Add an inert fixture that reads `window.name` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other window properties unless those names are added, and do not cover indirect paths.

M858-01 does not authorize checker or test edits, window.name access, naming, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `name` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no window.name-specific direct guard. Related window properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window.name, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M858-01 remains owner-gated.

**Unit 858 result:** a distinct `window.name` boundary is documented. Do not implement M858-01 without owner approval.
