# Unit 512 — reportError boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `reportError`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a synthetic error report.

`reportError(error)` reports a value to the window as if it were an uncaught exception. Listeners on `error` can see it. It does not throw out of the caller. This is not `console` output, and it is not a network call by itself.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`reportError` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `reportError` pattern.
2. The test module has no reportError fixture. Not a test run.
3. The preview does not report a synthetic error.
4. `SECURITY.md` does not define a reportError policy.

**VERIFIED:** no `reportError` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `reportError(draft)` call is not covered by the `fetch(` ban. No claim covers an `error` event listener, which was not this function, or indirect paths.

## Boundary and threat considerations

The relevant surface is `reportError`. The reported value can be the draft or a stack that includes it. Any `error` listener on the page, including one added later, can read that value. This preview does not emit synthetic errors. A report is not permission to publish the draft through the error path.

`reportError` stays outside Slice 1. A future proposal must separately name `error` listeners. Do not treat a console call as this function.

Upstream specification and browser support were **NOT RESEARCHED**.

## M512-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `reportError`.
- Add an inert fixture that calls `reportError` and does not call `fetch(`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover an `error` event listener unless that unit is added, and do not cover indirect paths.

M512-01 does not authorize checker or test edits, error reporting, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `reportError` absence.
- **INFERRED:** no reportError-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, errors, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M512-01 remains owner-gated.

**Unit 512 result:** a distinct `reportError` boundary is documented. Do not implement M512-01 without owner approval.
