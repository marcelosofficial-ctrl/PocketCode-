# Unit 771 — outerHeight boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.outerHeight`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize outer-height access.

`window.outerHeight` returns the outer height of the window in pixels. It is distinct from U768 `window.innerHeight` and from U770 `window.outerWidth`. The preview does not read the outer height.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.outerHeight` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `outerHeight` pattern.
2. The test module has no outerHeight fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `outerHeight` use.
4. `SECURITY.md` does not define an outerHeight policy.

**VERIFIED:** no `outerHeight` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.outerHeight` read is not covered by U768 or U770 or by existing bans. No claim covers other window dimensions as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.outerHeight`. Script can read the outer height of the window, which can contribute to fingerprinting. This preview does not read the outer height. Reading the outer height is not permission to adapt layout or to fingerprint the window chrome.

`window.outerHeight` stays outside Slice 1. A future proposal must keep it separate from `window.innerHeight` and `window.outerWidth`. Do not treat U768 or U770 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M771-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `outerHeight`.
- Add an inert fixture that reads `window.outerHeight` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `window.innerHeight` or `window.outerWidth` unless those names are added, and do not cover indirect paths.

M771-01 does not authorize checker or test edits, outer-height access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `outerHeight` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no outerHeight-specific direct guard. Other window dimensions were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M771-01 remains owner-gated.

**Unit 771 result:** a distinct `outerHeight` boundary is documented. Do not implement M771-01 without owner approval.
