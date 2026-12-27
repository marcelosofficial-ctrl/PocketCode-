# Unit 884 — window.frameElement boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.frameElement`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize window.frameElement access.

`window.frameElement` returns the element in which the window is embedded. It is distinct from U872 `window.top` and U866 `window.parent`. The preview does not access window.frameElement.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.frameElement` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `frameElement` pattern.
2. The test module has no window.frameElement fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `frameElement` use.
4. `SECURITY.md` does not define a window.frameElement policy.

**VERIFIED:** no `window.frameElement` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.frameElement` access is not covered by other window units or by existing bans. No claim covers other window properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.frameElement`. Script can access the embedding element. This preview does not access window.frameElement. Accessing window.frameElement is not permission to inspect or navigate frames.

`window.frameElement` stays outside Slice 1. A future proposal must separately name related window properties. Do not treat top or parent access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M884-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `frameElement`.
- Add an inert fixture that reads `window.frameElement` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other window properties unless those names are added, and do not cover indirect paths.

M884-01 does not authorize checker or test edits, window.frameElement access, frame inspection, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `frameElement` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no window.frameElement-specific direct guard. Related window properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window.frameElement, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M884-01 remains owner-gated.

**Unit 884 result:** a distinct `window.frameElement` boundary is documented. Do not implement M884-01 without owner approval.
