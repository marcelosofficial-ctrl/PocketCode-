# Unit 472 — cookieStore boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `cookieStore`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize the Cookie Store API.

`cookieStore.get`, `set`, and `delete` read and write cookies without spelling `document.cookie`. U470 covered `document.cookie`. This is the async store. The checker forbids `localStorage` and `indexedDB`. It does not name `cookieStore`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`cookieStore` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `cookieStore` pattern.
2. The test module has no Cookie Store fixture. Not a test run.
3. The preview does not read or write cookies through `cookieStore`.
4. `SECURITY.md` does not define a Cookie Store policy.

**VERIFIED:** no `cookieStore` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `cookieStore.set(...)` call is not covered by U470 or by the `localStorage` ban. No claim covers every spelling of the word cookie, or indirect paths.

## Boundary and threat considerations

The relevant surface is `cookieStore`. A cookie can carry the draft to later requests on this origin, including after the page closes. The user may not see a save step. This preview keeps the draft in the textarea. A cookie store is not permission to persist the draft.

`cookieStore` stays outside Slice 1. A future proposal must separately name which cookie may be set and who may read it. Do not treat U470 as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M472-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `cookieStore`.
- Add an inert fixture that calls `cookieStore.get` and does not spell `document.cookie`.
- Keep the existing `localStorage` and `indexedDB` bans.
- State that lexical checks do not cover every cookie spelling unless those names are added, and do not cover indirect paths.

M472-01 does not authorize checker or test edits, cookies, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `cookieStore` absence.
- **INFERRED:** no cookieStore-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, cookies, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M472-01 remains owner-gated.

**Unit 472 result:** a distinct `cookieStore` boundary is documented. Do not implement M472-01 without owner approval.
