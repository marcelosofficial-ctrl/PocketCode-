# Unit 637 — requestStorageAccessFor boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `requestStorageAccessFor`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a storage-access request for another origin.

`document.requestStorageAccessFor(origin)` asks for storage access on behalf of a named origin. A `requestStorageAccess` file already exists and is not this method. A `hasStorageAccess` file already exists and is not this method. The preview does not call `requestStorageAccessFor`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`requestStorageAccessFor` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestStorageAccessFor` pattern.
2. The test module has no requestStorageAccessFor fixture. Not a test run.
3. The preview does not call `document.requestStorageAccessFor`.
4. `SECURITY.md` does not define a requestStorageAccessFor policy.

**VERIFIED:** no `requestStorageAccessFor` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `document.requestStorageAccessFor` call is not covered by a `requestStorageAccess` audit that does not spell this longer name. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `requestStorageAccessFor`. The call names another origin and asks for its storage. That is broader than asking for this document's own storage. This preview does not name another origin. The call is not permission to request storage for a different site.

`requestStorageAccessFor` stays outside Slice 1. A future proposal must keep it separate from `requestStorageAccess`. Do not treat that older file as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M637-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestStorageAccessFor`.
- Add an inert fixture that calls `requestStorageAccessFor` and does not call `requestStorageAccess` or `hasStorageAccess`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M637-01 does not authorize checker or test edits, storage prompts, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestStorageAccessFor` absence.
- **INFERRED:** no requestStorageAccessFor-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, storage, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M637-01 remains owner-gated.

**Unit 637 result:** a distinct `requestStorageAccessFor` boundary is documented. Do not implement M637-01 without owner approval.
