# Unit 325 — screen.orientation boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `56d096712e01d82570016c326b5e30863a9c925e`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Screen Orientation API. `screen.orientation` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize orientation locks or reads.

`screen.orientation.lock` or `.type` lets script read or lock screen orientation. That can affect device UI after static checks have passed. It is distinct from ordinary viewport metadata and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `screen.orientation` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `orientation` or `ScreenOrientation` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch orientation operations made later.
2. The test module has no orientation fixture. Not a test run.
3. The preview script does not access `screen.orientation`.
4. `SECURITY.md` does not define an orientation policy.

**VERIFIED:** no `screen.orientation` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `screen.orientation.lock(...)` or `.type` read in inline script is not covered by an orientation prohibition. Existing layout checks do not cover this. No claim covers other orientation paths.

## Boundary and threat considerations

The relevant surface is `screen.orientation` and its lock/type/unlock. A script can lock orientation or observe it. The preview's safety argument depends on no unexpected UI-orientation changes beyond the current page session.

Screen Orientation stays outside Slice 1. A future proposal must separately name which orientation operations may be used and how the no-telemetry boundary remains in force. Do not treat viewport meta as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M325-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `orientation` or `ScreenOrientation`.
- Add an inert fixture that checks for `screen.orientation` without locking.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other orientation APIs or indirect paths.

M325-01 does not authorize checker or test edits, orientation locks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `screen.orientation` absence.
- **INFERRED:** no orientation-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, orientation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M325-01 remains owner-gated.

**Unit 325 result:** a distinct `screen.orientation` boundary is documented. Do not implement M325-01 without owner approval.
