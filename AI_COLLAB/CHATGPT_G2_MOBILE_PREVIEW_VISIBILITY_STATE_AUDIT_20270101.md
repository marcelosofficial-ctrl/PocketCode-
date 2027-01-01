# Unit 1011 — document.visibilityState boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not query page visibility. `document.visibilityState` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize visibility queries.

`document.visibilityState` and `document.hidden` let script detect when the page is hidden. That can trigger background behavior after static checks have passed. It is distinct from focus queries and from ordinary events.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `visibilityState` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `visibilityState` or `hidden` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch visibility queries made later.
2. The test module has no visibilityState fixture. Not a test run.
3. The preview script does not access `document.visibilityState` or `document.hidden`.
4. `SECURITY.md` does not define a visibility policy.

**VERIFIED:** no `visibilityState` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.visibilityState` read in inline script is not covered by a visibility prohibition. The existing bans can still fail if those names appear. No claim covers the visibilitychange event.

## Boundary and threat considerations

The relevant surface is `document.visibilityState` and `document.hidden`. A script can pause or resume work when the tab is hidden. The preview's safety argument depends on no background activity beyond the current page session.

Visibility queries stay outside Slice 1. A future proposal must separately name which visibility checks are allowed and how the no-background boundary remains in force. Do not treat ordinary events as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1011-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `visibilityState` or `document.hidden`.
- Add an inert fixture that reads `document.visibilityState` without acting on it.
- Keep a positive control that the existing event listeners remain allowed.
- State that lexical checks do not cover the visibilitychange event.

M1011-01 does not authorize checker or test edits, visibility queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `visibilityState` absence.
- **INFERRED:** no visibility-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, visibility, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1011-01 remains owner-gated.

**Unit 1011 result:** a distinct `document.visibilityState` boundary is documented. Do not implement M1011-01 without owner approval.
