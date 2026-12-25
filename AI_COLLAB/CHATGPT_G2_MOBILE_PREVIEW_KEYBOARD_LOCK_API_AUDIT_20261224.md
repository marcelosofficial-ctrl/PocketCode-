# Unit 254 — Keyboard Lock API boundary audit

Date: 2026-12-24  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Keyboard Lock API or Pointer Lock. The checker has no `navigator.keyboard.lock` or `requestPointerLock` pattern, the tests have no lock fixture, and `SECURITY.md` has no system-key or pointer-capture policy. The checker scans inline script text only.

Keyboard Lock can capture system keys such as Escape, Tab, or browser shortcuts while a page is fullscreen. Pointer Lock can capture the mouse. Both are distinct from the preview's existing focus-visible and natural tab-order rules. They are unused, and this audit does not authorize them.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `keyboard.lock`, `keyboard.unlock`, or `requestPointerLock` pattern. The checker does require visible focus and rejects `autofocus` and `tabindex` overrides. Those rules are not a lock prohibition.
2. The test module has no inspected lock identifier and no fixture for locking Escape, locking a key list, unlocking, or pointer lock. Not a test run.
3. The preview does not call `navigator.keyboard` or `requestPointerLock`. Keyboard behavior is ordinary form focus.
4. `SECURITY.md` does not define a system-key capture or pointer-capture policy.

**VERIFIED:** no keyboard-lock or pointer-lock guard, fixture, preview use, or SECURITY policy was found. The existing focus-order checks are a different boundary.

**INFERRED:** a future direct `navigator.keyboard.lock()` or `requestPointerLock()` in inline script is not covered by a lock-specific prohibition. Other predicates may still reject some mutations. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.keyboard.lock(keyCodes)`, `navigator.keyboard.unlock()`, and `element.requestPointerLock()`. Keyboard Lock, typically only while fullscreen, can intercept keys the user relies on to leave a page. Pointer Lock hides the cursor and sends relative movement. Either can trap a user or hide an exit path. A browser fullscreen requirement is not an application decision to capture Escape, Tab, or the pointer.

This intake preview must keep a normal keyboard exit path. Locks stay outside Slice 1. A future proposal must separately name the key allowlist, the fullscreen precondition, the unlock path, and why pointer capture would be required. Do not treat the existing `focus-visible` rule as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M254-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider forbidden patterns for `keyboard.lock` and `requestPointerLock`.
- Add inert fixtures for locking all keys, locking a named list, unlocking, and pointer lock.
- Keep a positive control that ordinary `focus()` on the file picker, already required by Clear, remains allowed.
- State that lexical checks do not cover indirect paths.

M254-01 does not authorize checker or test edits, key capture, pointer capture, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no keyboard-lock or pointer-lock direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, lock, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M254-01 remains owner-gated.

**Unit 254 result:** a distinct Keyboard Lock and Pointer Lock boundary is documented. Do not implement M254-01 without owner approval.
