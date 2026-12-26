# Unit 755 — storage manager boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.storage`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize storage-manager access.

`navigator.storage` provides persistence and estimate methods for origin storage. It is distinct from the existing `localStorage` and `sessionStorage` bans. The preview does not access the storage manager.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.storage` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `storage` pattern for the navigator property.
2. The test module has no storage-manager fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `navigator.storage` use.
4. `SECURITY.md` does not define a storage-manager policy.

**VERIFIED:** no `navigator.storage` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.storage` access is not covered by the `localStorage` or `sessionStorage` bans. No claim covers `indexedDB` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.storage`. Script can request persistent storage or estimate usage. This preview does not access the storage manager. Accessing the storage manager is not permission to persist the draft or to query storage quotas.

`navigator.storage` stays outside Slice 1. A future proposal must keep it separate from the existing storage bans. Do not treat the `localStorage` ban as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M755-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.storage`.
- Add an inert fixture that references `navigator.storage` and does not call `persist` or `estimate`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `indexedDB` unless that name is already covered, and do not cover indirect paths.

M755-01 does not authorize checker or test edits, storage-manager access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.storage` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no storage-manager-specific direct guard. `indexedDB` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, storage, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M755-01 remains owner-gated.

**Unit 755 result:** a distinct `navigator.storage` boundary is documented. Do not implement M755-01 without owner approval.
