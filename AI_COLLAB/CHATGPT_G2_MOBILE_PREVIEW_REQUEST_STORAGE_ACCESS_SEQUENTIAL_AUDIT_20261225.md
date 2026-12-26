# Unit 451 — requestStorageAccess boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `requestStorageAccess`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize storage-access requests.

`document.requestStorageAccess()` requests access to unpartitioned cookies. It is the request side of the Storage Access API. Distinct from U441 `hasStorageAccess` (the query). The checker's bans do not name this method. The preview does not request storage access. An older file with a similar name may exist; this is the sequential unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`requestStorageAccess` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestStorageAccess` pattern.
2. The test module has no requestStorageAccess fixture. Not a test run.
3. The preview does not request storage access. The draft stays in the textarea.
4. `SECURITY.md` does not define a requestStorageAccess policy.

**VERIFIED:** no requestStorageAccess guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.requestStorageAccess()` call in inline script is not covered by existing bans or by U441. No claim covers other storage paths.

## Boundary and threat considerations

The relevant surface is requesting unpartitioned cookie access. The preview is a static intake page with no need for storage-access requests. A scripted request is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Storage access is a privileged partition-crossing signal the intake design does not require.

requestStorageAccess stays outside Slice 1. A future proposal must separately name why a storage-access request would be required. Do not treat U441 as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M451-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestStorageAccess`.
- Add an inert fixture that calls `requestStorageAccess` and does not call `hasStorageAccess`.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover the query path unless that unit is considered.

M451-01 does not authorize checker or test edits, storage-access requests, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestStorageAccess` absence.
- **INFERRED:** no requestStorageAccess-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M451-01 remains owner-gated.

**Unit 451 result:** a distinct `requestStorageAccess` boundary is documented. Do not implement M451-01 without owner approval.
