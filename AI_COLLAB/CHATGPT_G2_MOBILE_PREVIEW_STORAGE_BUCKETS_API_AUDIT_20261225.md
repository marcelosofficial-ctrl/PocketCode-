# Unit 269 — Storage Buckets API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Storage Buckets API. `storageBuckets` is absent from the checker, tests, preview, and `SECURITY.md`. The checker bans the identifier `indexedDB`. That ban is not a bucket policy. This audit does not authorize durable named storage buckets.

Storage Buckets lets a site create named buckets with their own persistence, quota, and eviction behavior, and then open IndexedDB, Cache, or a file system inside a bucket. It is distinct from the earlier Storage Manager audit, which concerned `navigator.storage` persistence estimates rather than named buckets.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `storageBuckets` was re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `storageBuckets` pattern. It does include `indexedDB`.
2. The test module has no inspected bucket identifier and no fixture for `open`, `delete`, `persist`, or `durability`. Not a test run.
3. The preview does not create a storage bucket. The file inventory stays in memory.
4. `SECURITY.md` does not define a named-bucket, durability, or bucket-quota policy.

**VERIFIED:** no Storage Buckets guard, fixture, preview use, or SECURITY policy was found. The `indexedDB` ban is a different rule.

**INFERRED:** a future direct `navigator.storageBuckets.open` call in inline script is not covered by a bucket-specific prohibition. If that call's script also contains the identifier `indexedDB`, the existing ban can still reject it. No claim covers a bucket used only through Cache Storage or the origin private file system without the `indexedDB` spelling, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.storageBuckets.open(name, options)`, `keys`, `delete`, and bucket `persist`. A persisted bucket can keep draft text or file bytes after the tab closes and can resist eviction. A browser quota is not an application decision to retain the draft.

This preview must not persist the draft beyond the page. Storage Buckets stay outside Slice 1. A future proposal must separately name the bucket, durability, and which client (IndexedDB, cache, or files) may be opened. Do not treat the IndexedDB ban as complete bucket coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M269-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `storageBuckets`.
- Add an inert fixture for `open` that does not rely only on the word `indexedDB`.
- Keep the existing `indexedDB` ban. Keep the in-memory file list as the positive control.
- State that lexical checks do not cover indirect paths.

M269-01 does not authorize checker or test edits, buckets, persistence, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `storageBuckets` absence; `indexedDB` ban exists.
- **INFERRED:** no bucket-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, bucket, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M269-01 remains owner-gated.

**Unit 269 result:** a distinct Storage Buckets boundary is documented. Do not implement M269-01 without owner approval.
