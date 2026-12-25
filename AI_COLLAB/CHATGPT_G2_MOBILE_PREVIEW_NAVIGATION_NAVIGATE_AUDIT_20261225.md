# Unit 291 — navigation.navigate boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Navigation API. `navigation.navigate` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize programmatic navigation.

`navigation.navigate(url)` lets script start a navigation that can replace the current page. That can leave the intake preview after static checks have passed. It is distinct from ordinary `<a href>` links (which are also absent) and from `window.open`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigation.navigate` was re-scanned on 2026-12-25 and remains absent. The prior `window.open` unit does not cover this API.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `navigation.navigate` or `Navigation` pattern. The checker bans certain dynamic and network APIs. Those checks read the file text. They do not watch navigations started later.
2. The test module has no navigation.navigate fixture. Not a test run.
3. The preview script does not call `navigation.navigate`.
4. `SECURITY.md` does not define a Navigation-API policy.

**VERIFIED:** no `navigation.navigate` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigation.navigate(...)` call in inline script is not covered by a navigation prohibition. The existing bans can still fail if those names appear in the source text. No claim covers ordinary location assignment or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigation.navigate(url, options)`. A script can navigate away from the intake preview, discarding the session-only draft without an explicit user action the checker can see. The preview's safety argument depends on the page remaining the only surface.

Navigation API use stays outside Slice 1. A future proposal must separately name which navigations are allowed and how the session boundary remains in force. Do not treat the `window.open` ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M291-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigation.navigate` or `navigation`.
- Add an inert fixture that calls `navigation.navigate` with a same-document fragment.
- Keep a positive control that the existing dynamic-code bans remain in force.
- State that lexical checks do not cover `location.href` assignment or indirect paths.

M291-01 does not authorize checker or test edits, Navigation API use, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigation.navigate` absence.
- **INFERRED:** no Navigation-API-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, navigation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M291-01 remains owner-gated.

**Unit 291 result:** a distinct `navigation.navigate` boundary is documented. Do not implement M291-01 without owner approval.
