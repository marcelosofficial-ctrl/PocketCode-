# Unit 720 — Headers boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `Headers`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a Headers object.

`new Headers(init)` creates a headers map that can be passed to `fetch` or a `Request`. The checker's `fetch(` ban does not match this name. The preview does not construct Headers.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`Headers` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it. It does forbid `\bfetch\s*\(`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `Headers` pattern. It does forbid `fetch(`.
2. The test module has no Headers fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `Headers` use.
4. `SECURITY.md` does not define a Headers policy.

**VERIFIED:** no `Headers` guard, fixture, preview use, or SECURITY policy was found. The `fetch(` ban exists.

**INFERRED:** a future `new Headers(...)` call is not covered by the `fetch(` ban. No claim covers `Request` or `Response` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `Headers`. A Headers object can carry draft text or other data that could later be sent. This preview does not start requests. Constructing Headers is not permission to package data for a request.

`Headers` stays outside Slice 1. A future proposal must separately name `Request` and `Response`. Do not treat the `fetch(` ban as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M720-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `Headers`.
- Add an inert fixture that constructs `Headers` and does not call `fetch(`.
- Keep the existing `fetch(` ban. Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `Request` or `Response` unless those names are added, and do not cover indirect paths.

M720-01 does not authorize checker or test edits, Headers, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `Headers` absence from `FORBIDDEN_SCRIPT`; `fetch(` ban exists.
- **INFERRED:** no Headers-specific direct guard. `Request` and `Response` were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, headers, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M720-01 remains owner-gated.

**Unit 720 result:** a distinct `Headers` boundary is documented. Do not implement M720-01 without owner approval.
