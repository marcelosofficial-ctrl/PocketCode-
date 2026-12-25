# Unit 262 — Background Fetch API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not name the Background Fetch API. `backgroundFetch` and `BackgroundFetch` are absent from the checker, tests, preview, and `SECURITY.md`. The checker does forbid a direct `fetch(` call and the identifier `serviceWorker`. Those are adjacent rules, not a Background Fetch policy. This audit does not authorize background downloads.

Background Fetch asks a service worker to download one or more requests that can continue after the page closes, with a user-visible progress UI. That is distinct from a page `fetch()` and from U231 Push.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. Identifiers were re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` includes `\bfetch\s*\(` and `serviceWorker`. It has no `backgroundFetch` or `BackgroundFetch` pattern. The pattern `\bfetch\s*\(` matches a call spelled `.fetch(`. It does not match the identifier `backgroundFetch`, because there is no word boundary before the inner `fetch`.
2. The test module has no inspected Background Fetch identifier and no fixture for `backgroundFetch.fetch`, a registration id, progress events, or `match`. Not a test run.
3. The preview does not start a download, name a service worker, or call `fetch`.
4. `SECURITY.md` requires network restriction before public execution. It does not define a background-download, large-file, or resumable-fetch policy.

**VERIFIED:** no Background Fetch identifier, fixture, preview use, or SECURITY policy was found. A generic `fetch(` ban and a `serviceWorker` ban exist and are different rules.

**INFERRED:** a future call written `something.fetch(` is rejected by the existing fetch pattern, including a call whose receiver is a Background Fetch manager. A mention of `registration.backgroundFetch` that does not contain `fetch(` is not covered by a dedicated rule. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `registration.backgroundFetch.fetch(id, requests, options)`, the resulting registration, progress and abort events, and reading downloaded responses from the service worker. A background fetch can move a large payload after the tab closes and can show an operating-system progress UI. The existing page-level `fetch(` ban does not by itself decide download size, destination, or whether a result may re-enter the draft.

This intake preview does not upload or download task files. Background Fetch stays outside Slice 1. A future proposal must separately name request URLs, size limits, the service-worker role, and retention of the downloaded bytes. Do not treat the `fetch(` pattern as a complete Background Fetch policy.

Upstream specification and browser support were **NOT RESEARCHED**.

## M262-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `backgroundFetch`.
- Add an inert fixture that names the manager without relying only on `.fetch(`.
- Keep the existing `fetch(` and `serviceWorker` bans. Keep a positive control that the current preview, which does neither, remains allowed.
- State that lexical checks do not cover indirect paths.

M262-01 does not authorize checker or test edits, downloads, service workers, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `backgroundFetch` absence; `fetch(` and `serviceWorker` patterns exist.
- **INFERRED:** `.fetch(` is already caught; the manager identifier alone is not a dedicated rule.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, download, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M262-01 remains owner-gated.

**Unit 262 result:** a distinct Background Fetch boundary is documented beside the existing fetch ban. Do not implement M262-01 without owner approval.
