# Unit 593 — history.scrollRestoration boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `history.scrollRestoration`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a scroll-restoration change.

`history.scrollRestoration` is `auto` or `manual`. Manual tells the browser not to restore the scroll position when the user goes back. U545 covered `scrollTo`. This property is the restoration mode. The preview does not set it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`scrollRestoration` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `scrollRestoration` pattern.
2. The test module has no scrollRestoration fixture. Not a test run.
3. The preview does not read or set `history.scrollRestoration`.
4. `SECURITY.md` does not define a scroll-restoration policy.

**VERIFIED:** no `scrollRestoration` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `history.scrollRestoration` write is not covered by U545. No claim covers `history.pushState` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `scrollRestoration`. Setting it to `manual` can leave the user at a different place in the draft after Back. This preview does not change history behavior. Scroll restoration is not permission to take over the Back button's scroll.

`history.scrollRestoration` stays outside Slice 1. A future proposal must separately name `pushState`. Do not treat U545 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M593-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `scrollRestoration`.
- Add an inert fixture that sets `history.scrollRestoration` and does not call `scrollTo` or `history.pushState`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `pushState` unless that name is added, and do not cover indirect paths.

M593-01 does not authorize checker or test edits, history changes, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `scrollRestoration` absence.
- **INFERRED:** no scrollRestoration-specific direct guard. `pushState` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, history, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M593-01 remains owner-gated.

**Unit 593 result:** a distinct `history.scrollRestoration` boundary is documented. Do not implement M593-01 without owner approval.
