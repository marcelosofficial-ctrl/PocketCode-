# Unit 327 — navigator.keyboard boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `56d096712e01d82570016c326b5e30863a9c925e`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Keyboard API. `navigator.keyboard` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize keyboard layout queries or locks.

`navigator.keyboard.getLayoutMap` or `.lock` lets script query or lock the keyboard. That can affect input after static checks have passed. It is distinct from ordinary keydown listeners and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.keyboard` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `keyboard` or `Keyboard` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch keyboard operations made later.
2. The test module has no keyboard fixture. Not a test run.
3. The preview script does not access `navigator.keyboard`. It uses ordinary keydown for the picker.
4. `SECURITY.md` does not define a keyboard-lock policy.

**VERIFIED:** no `navigator.keyboard` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.keyboard.lock(...)` or `getLayoutMap()` call in inline script is not covered by a keyboard-API prohibition. Existing key listeners do not cover this. No claim covers other input paths.

## Boundary and threat considerations

The relevant surface is `navigator.keyboard` and its lock/getLayoutMap. A script can lock keys or map layouts. The preview's safety argument depends on no unexpected input control beyond the current page session.

Keyboard API stays outside Slice 1. A future proposal must separately name which keyboard operations may be used and how the no-telemetry boundary remains in force. Do not treat ordinary key events as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M327-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `keyboard` or `Keyboard`.
- Add an inert fixture that checks for `navigator.keyboard` without locking.
- Keep a positive control that the existing keydown code remains allowed.
- State that lexical checks do not cover other input APIs or indirect paths.

M327-01 does not authorize checker or test edits, keyboard locks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.keyboard` absence.
- **INFERRED:** no keyboard-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, keyboard, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M327-01 remains owner-gated.

**Unit 327 result:** a distinct `navigator.keyboard` boundary is documented. Do not implement M327-01 without owner approval.
