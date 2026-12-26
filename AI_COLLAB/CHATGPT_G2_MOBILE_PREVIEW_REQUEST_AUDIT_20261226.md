# Unit 721 — Request boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `Request`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a Request object.

`new Request(input, init)` creates a request that can be passed to `fetch`. The checker's `fetch(` ban does not match this name. U720 covered `Headers`. The preview does not construct a Request.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`Request` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it. It does forbid `\bfetch\s*\(`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `Request` pattern. It does forbid `fetch(`.
2. The test module has no Request fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `Request` use.
4. `SECURITY.md` does not define a Request policy.

**VERIFIED:** no `Request` guard, fixture, preview use, or SECURITY policy was found. The `fetch(` ban exists.

**INFERRED:** a future `new Request(...)` call is not covered by the `fetch(` ban or by U720. No claim covers `Response` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `Request`. A Request object can carry a URL, headers, and a body that could later be sent. This preview does not start requests. Constructing a Request is not permission to package data for a network call.

`Request` stays outside Slice 1. A future proposal must separately name `Response`. Do not treat the `fetch(` ban or U720 as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M721-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `Request`.
- Add an inert fixture that constructs `Request` and does not call `fetch(` or construct `Headers`.
- Keep the existing `fetch(` ban. Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `Response` unless that name is added, and do not cover indirect paths.

M721-01 does not authorize checker or test edits, Request objects, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `Request` absence from `FORBIDDEN_SCRIPT`; `fetch(` ban exists.
- **INFERRED:** no Request-specific direct guard. `Response` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, request, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M721-01 remains owner-gated.

**Unit 721 result:** a distinct `Request` boundary is documented. Do not implement M721-01 without owner approval.
