# Unit 267 — Shared Storage API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Shared Storage API. `sharedStorage` is absent from the checker, tests, preview, and `SECURITY.md`. The checker bans `localStorage`, `sessionStorage`, and `indexedDB`. Those are different stores. This audit does not authorize cross-site shared storage.

Shared Storage is a Privacy Sandbox surface that lets a site write key-value data and later read it from a restricted worklet, including for cross-site selection. It is distinct from U260 Cookie Store, U261 `document.cookie`, and from Protected Audience (`runAdAuction`), which is a separate unit.

## Exact source pins

Fetched from commit `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`. Git blob SHAs recomputed from those bytes. Later documentation commits did not change these four blobs. Re-scanned on 2026-12-25.

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `sharedStorage` pattern. It does include `localStorage`, `sessionStorage`, and `indexedDB`.
2. The test module has 252 statically counted `test_*` methods and no `sharedStorage` fixture for `set`, `delete`, `selectURL`, or a worklet. Not a test run.
3. The preview keeps the file list in a page-local array. It does not write shared storage.
4. `SECURITY.md` does not define a cross-site storage or shared-storage worklet policy.

**VERIFIED:** no Shared Storage guard, fixture, preview use, or SECURITY policy was found. The named storage bans are different rules.

**INFERRED:** a future direct `sharedStorage.set` or `sharedStorage.selectURL` call in inline script is not covered by a shared-storage-specific prohibition. No claim covers worklets loaded another way, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.sharedStorage.set`, `append`, `delete`, `clear`, and worklet operations such as `selectURL` and `run`. Values can outlive the tab and be used across sites under the browser's privacy rules. A browser budget is not an application decision to store draft text, file names, or a cross-site identifier.

This preview's contract is no draft persistence beyond the page. Shared Storage stays outside Slice 1. A future proposal must separately name keys, lifetime, and whether any value may leave the page. Do not treat the localStorage ban as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M267-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `sharedStorage`.
- Add inert fixtures for `set` and `selectURL`.
- Keep a positive control that the in-memory `selected` array remains allowed.
- State that lexical checks do not cover indirect paths.

M267-01 does not authorize checker or test edits, shared storage, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `sharedStorage` absence; localStorage / sessionStorage / indexedDB bans exist.
- **INFERRED:** no Shared Storage-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, worklet, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M267-01 remains owner-gated.

**Unit 267 result:** a distinct Shared Storage boundary is documented. Do not implement M267-01 without owner approval.
