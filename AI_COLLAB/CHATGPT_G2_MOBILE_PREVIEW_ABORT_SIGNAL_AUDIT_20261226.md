# Unit 719 — AbortSignal boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `AbortSignal`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an abort signal.

`AbortSignal` is the signal object produced by an `AbortController`. U715 covered `AbortController`. This is the signal itself. The checker's `fetch(` ban does not match this name. The preview does not use an AbortSignal.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`AbortSignal` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it. It does forbid `\bfetch\s*\(`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `AbortSignal` pattern. It does forbid `fetch(`.
2. The test module has no AbortSignal fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `AbortSignal` use.
4. `SECURITY.md` does not define an AbortSignal policy.

**VERIFIED:** no `AbortSignal` guard, fixture, preview use, or SECURITY policy was found. The `fetch(` ban exists.

**INFERRED:** a future `AbortSignal` use is not covered by the `fetch(` ban or by U715. No claim covers other abortable APIs as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `AbortSignal`. A signal can be passed to an abortable operation. This preview does not start abortable operations. An AbortSignal is not permission to start a request that can later be cancelled.

`AbortSignal` stays outside Slice 1. A future proposal must keep it separate from `AbortController`. Do not treat U715 or the `fetch(` ban as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M719-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `AbortSignal`.
- Add an inert fixture that references `AbortSignal` and does not call `fetch(` or construct an `AbortController`.
- Keep the existing `fetch(` ban. Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other abortable APIs unless those names are added, and do not cover indirect paths.

M719-01 does not authorize checker or test edits, abort signals, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `AbortSignal` absence from `FORBIDDEN_SCRIPT`; `fetch(` ban exists.
- **INFERRED:** no AbortSignal-specific direct guard. Other abortable APIs were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, signal, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M719-01 remains owner-gated.

**Unit 719 result:** a distinct `AbortSignal` boundary is documented. Do not implement M719-01 without owner approval.
