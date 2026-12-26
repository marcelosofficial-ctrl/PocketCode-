# Unit 452 — navigator.storage boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `navigator.storage`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize StorageManager access.

`navigator.storage` returns a `StorageManager` that can estimate, persist, or manage buckets. It is the entry point to the StorageManager API. Distinct from any prior storage or cookie units. The checker's bans do not name this property. The preview does not access storage manager. An older file with a similar name may exist; this is the sequential unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.storage` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `navigator.storage` pattern.
2. The test module has no navigator.storage fixture. Not a test run.
3. The preview does not access navigator.storage. The draft stays in the textarea.
4. `SECURITY.md` does not define a navigator.storage policy.

**VERIFIED:** no navigator.storage guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.storage` access in inline script is not covered by existing bans. No claim covers individual StorageManager methods.

## Boundary and threat considerations

The relevant surface is accessing the StorageManager. The preview is a static intake page with no need for storage estimates or persistence. A scripted access is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. StorageManager can reveal quota and request persistence the intake design does not require.

navigator.storage stays outside Slice 1. A future proposal must separately name why StorageManager access would be required. Do not treat prior storage or cookie units as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M452-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.storage`.
- Add an inert fixture that accesses `navigator.storage` and does not call individual methods.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover individual StorageManager methods unless those units are added.

M452-01 does not authorize checker or test edits, StorageManager access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.storage` absence.
- **INFERRED:** no navigator.storage-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M452-01 remains owner-gated.

**Unit 452 result:** a distinct `navigator.storage` boundary is documented. Do not implement M452-01 without owner approval.
