# Unit 455 — storage.persist boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `storage.persist`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize persistent origin storage.

`navigator.storage.persist()` asks the browser to keep this origin's stored data from being evicted. U454 is the estimate. U452 is the storage object. The checker forbids `indexedDB` and `localStorage`. It does not spell `persist`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`storage.persist` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `storage.persist` pattern.
2. The test module has no persist fixture. Not a test run.
3. The preview does not request persistent storage. The draft stays in the textarea.
4. `SECURITY.md` does not define a persistent-storage policy.

**VERIFIED:** no `storage.persist` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `navigator.storage.persist()` call is not covered by the `indexedDB` ban or by U454. No claim covers `storage.persisted()`, which was not this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `persist()`. A granted request lets later storage survive eviction. This preview does not store the draft at all. Asking for persistence is a step toward keeping data after the page closes. That is outside the current contract. A persist request is not permission to store the draft.

`storage.persist` stays outside Slice 1. A future proposal must separately name what would be stored and for how long. Do not treat U454 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M455-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `storage.persist`.
- Add an inert fixture that calls `persist()` and does not call `estimate()` or name `indexedDB`.
- Keep the existing storage-name bans.
- State that lexical checks do not cover `persisted()` unless that name is added, and do not cover indirect paths.

M455-01 does not authorize checker or test edits, persistent storage, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `storage.persist` absence.
- **INFERRED:** no persist-specific direct guard. `persisted()` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, storage, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M455-01 remains owner-gated.

**Unit 455 result:** a distinct `storage.persist` boundary is documented. Do not implement M455-01 without owner approval.
