# Unit 715 — AbortController boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `AbortController`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an abort controller.

`new AbortController()` creates a controller whose `signal` can cancel a `fetch` or other abortable operation. The checker's `fetch(` ban does not match this name. The preview does not create an AbortController.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`AbortController` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it. It does forbid `\bfetch\s*\(`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `AbortController` pattern. It does forbid `fetch(`.
2. The test module has no AbortController fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `AbortController` use.
4. `SECURITY.md` does not define an AbortController policy.

**VERIFIED:** no `AbortController` guard, fixture, preview use, or SECURITY policy was found. The `fetch(` ban exists.

**INFERRED:** a future `new AbortController()` call is not covered by the `fetch(` ban. No claim covers `AbortSignal` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `AbortController`. A controller can be used to cancel an in-flight request. This preview does not start requests. An AbortController is not permission to start a request that can later be cancelled.

`AbortController` stays outside Slice 1. A future proposal must separately name `AbortSignal`. Do not treat the `fetch(` ban as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M715-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `AbortController`.
- Add an inert fixture that constructs `AbortController` and does not call `fetch(`.
- Keep the existing `fetch(` ban.
- State that lexical checks do not cover `AbortSignal` unless that name is added, and do not cover indirect paths.

M715-01 does not authorize checker or test edits, abort controllers, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `AbortController` absence from `FORBIDDEN_SCRIPT`; `fetch(` ban exists.
- **INFERRED:** no AbortController-specific direct guard. `AbortSignal` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, abort, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M715-01 remains owner-gated.

**Unit 715 result:** a distinct `AbortController` boundary is documented. Do not implement M715-01 without owner approval.
