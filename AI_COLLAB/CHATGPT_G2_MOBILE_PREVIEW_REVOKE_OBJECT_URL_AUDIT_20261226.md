# Unit 726 — revokeObjectURL boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `URL.revokeObjectURL`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize object-URL revocation.

`URL.revokeObjectURL(url)` releases a blob: URL previously created by `URL.createObjectURL`. It is distinct from U724 `createObjectURL`. The preview does not revoke object URLs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`URL.revokeObjectURL` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `revokeObjectURL` pattern.
2. The test module has no revokeObjectURL fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `revokeObjectURL` use.
4. `SECURITY.md` does not define a revokeObjectURL policy.

**VERIFIED:** no `revokeObjectURL` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `URL.revokeObjectURL(...)` call is not covered by U724. No claim covers other URL methods as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `URL.revokeObjectURL`. Revoking an object URL is only useful after one has been created. This preview does not create object URLs. Revoking an object URL is not permission to create one.

`URL.revokeObjectURL` stays outside Slice 1. A future proposal must keep it separate from `createObjectURL`. Do not treat U724 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M726-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `revokeObjectURL`.
- Add an inert fixture that calls `URL.revokeObjectURL` and does not call `URL.createObjectURL`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other URL methods unless those names are added, and do not cover indirect paths.

M726-01 does not authorize checker or test edits, object-URL revocation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `revokeObjectURL` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no revokeObjectURL-specific direct guard. Other URL methods were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, revoke, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M726-01 remains owner-gated.

**Unit 726 result:** a distinct `revokeObjectURL` boundary is documented. Do not implement M726-01 without owner approval.
