# Unit 1037 — PushManager boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Push API. `PushManager` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize push subscriptions.

`registration.pushManager.subscribe` lets script subscribe to push messages. That can open a background channel after static checks have passed. It is distinct from ordinary service-worker registration.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `PushManager` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `PushManager` or `pushManager` pattern. The checker bans service-worker registration. Those checks read the file text. They do not watch push subscriptions made later.
2. The test module has no PushManager fixture. Not a test run.
3. The preview script does not access `pushManager`.
4. `SECURITY.md` does not define a push policy.

**VERIFIED:** no `PushManager` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `registration.pushManager.subscribe(...)` call in inline script is not covered by a push prohibition. The existing service-worker ban can still fail if that name appears. No claim covers ordinary service workers.

## Boundary and threat considerations

The relevant surface is `pushManager.subscribe`. A script can receive messages while the page is closed. The preview's safety argument depends on no background messaging beyond the current page.

Push stays outside Slice 1. A future proposal must separately name which subscriptions are allowed and how the no-background boundary remains in force. Do not treat the service-worker ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1037-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pushManager`.
- Add an inert fixture that checks for `pushManager` without subscribing.
- Keep a positive control that the existing service-worker ban remains in force.
- State that lexical checks do not cover ordinary service workers.

M1037-01 does not authorize checker or test edits, push, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `PushManager` absence.
- **INFERRED:** no push-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, push, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1037-01 remains owner-gated.

**Unit 1037 result:** a distinct `PushManager` boundary is documented. Do not implement M1037-01 without owner approval.
