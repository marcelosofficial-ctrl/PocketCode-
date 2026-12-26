# Unit 454 — storage.estimate boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `storage.estimate`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a storage-quota estimate.

`navigator.storage.estimate()` returns how much origin storage is used and what the quota is. U452 covered the `navigator.storage` object. This method is the estimate call. The checker already forbids `indexedDB` and `localStorage`. Those bans do not spell `estimate`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`storage.estimate` was re-scanned across those bytes on 2026-12-25. The checker contains `indexedDB` and `localStorage`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `estimate` storage pattern. It does forbid `indexedDB` and `localStorage`.
2. The test module has no `storage.estimate` fixture. Not a test run.
3. The preview does not ask for a quota. It does not store the draft.
4. `SECURITY.md` does not define a storage-estimate policy.

**VERIFIED:** no `storage.estimate` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `navigator.storage.estimate()` call is not covered by the `indexedDB` ban or by merely naming `navigator.storage` in U452. `storage.persist` is a different method. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is the promise of `{usage, quota}`. Those numbers describe how much this origin has stored and how much the browser may allow. This preview stores nothing past the page. A quota reading is not permission to store the draft, and it is a small fingerprint of the origin's storage use.

`storage.estimate` stays outside Slice 1. A future proposal must separately name who may see the numbers. Do not treat the `indexedDB` ban as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M454-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `storage.estimate` that does not rely on `indexedDB`.
- Add an inert fixture that calls `estimate()` and does not name `indexedDB` or `localStorage`.
- Keep those existing bans.
- State that lexical checks do not cover `storage.persist` unless that unit is added, and do not cover indirect paths.

M454-01 does not authorize checker or test edits, storage estimates, persistence, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `storage.estimate` absence; `indexedDB` and `localStorage` bans exist.
- **INFERRED:** no estimate-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, storage, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M454-01 remains owner-gated.

**Unit 454 result:** a distinct `storage.estimate` boundary is documented. Do not implement M454-01 without owner approval.
