# Unit 724 — createObjectURL boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `URL.createObjectURL`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize object URLs.

`URL.createObjectURL(object)` creates a blob: URL for a Blob or File. It is distinct from U718 the `URL` constructor and from U717 `Blob`. The preview does not create object URLs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`URL.createObjectURL` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `createObjectURL` pattern.
2. The test module has no createObjectURL fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `createObjectURL` use.
4. `SECURITY.md` does not define a createObjectURL policy.

**VERIFIED:** no `createObjectURL` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `URL.createObjectURL(...)` call is not covered by U718 or by U717. No claim covers `URL.revokeObjectURL` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `URL.createObjectURL`. An object URL can be used to navigate or to load content that holds draft text or file contents. This preview does not create object URLs. Creating an object URL is not permission to package the draft or file contents as a navigable URL.

`URL.createObjectURL` stays outside Slice 1. A future proposal must separately name `URL.revokeObjectURL`. Do not treat U718 or U717 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M724-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `createObjectURL`.
- Add an inert fixture that calls `URL.createObjectURL` and does not assign `location.href` or construct a `Blob` or `File`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `URL.revokeObjectURL` unless that name is added, and do not cover indirect paths.

M724-01 does not authorize checker or test edits, object URLs, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `createObjectURL` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no createObjectURL-specific direct guard. `URL.revokeObjectURL` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, object URL, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M724-01 remains owner-gated.

**Unit 724 result:** a distinct `createObjectURL` boundary is documented. Do not implement M724-01 without owner approval.
