# Unit 1099 — storage.persist boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use storage.persist. `persist` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize persistent storage requests.

`navigator.storage.persist` lets script ask the browser to keep data from being evicted. That can change storage lifetime after static checks have passed. It is distinct from ordinary localStorage.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `persist` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `persist` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch persist calls made later.
2. The test module has no persist fixture. Not a test run.
3. The preview script does not call `navigator.storage.persist`.
4. `SECURITY.md` does not define a persist policy.

**VERIFIED:** no `persist` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.storage.persist()` call in inline script is not covered by a persist prohibition. The existing bans can still fail if those names appear. No claim covers ordinary localStorage.

## Boundary and threat considerations

The relevant surface is `storage.persist`. A script can request durable storage. The preview's safety argument depends on no storage-lifetime changes beyond the current page.

storage.persist stays outside Slice 1. A future proposal must separately name which persist requests may be used and how the no-persist boundary remains in force. Do not treat ordinary localStorage as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1099-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `persist`.
- Add an inert fixture that checks for `persist` without calling it.
- Keep a positive control that the existing localStorage remains allowed.
- State that lexical checks do not cover ordinary localStorage.

M1099-01 does not authorize checker or test edits, storage persist, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `persist` absence.
- **INFERRED:** no persist-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, persist, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1099-01 remains owner-gated.

**Unit 1099 result:** a distinct `persist` boundary is documented. Do not implement M1099-01 without owner approval.
