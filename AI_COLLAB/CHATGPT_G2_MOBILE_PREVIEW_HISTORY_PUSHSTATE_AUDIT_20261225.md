# Unit 294 — history.pushState boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not manipulate history. `history.pushState` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize history mutation.

`history.pushState` lets script add an entry to the session history without a full navigation. That can change the URL or store state after static checks have passed. It is distinct from `navigation.navigate` and from ordinary location assignment.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `history.pushState` was re-scanned on 2026-12-25 and remains absent. The prior Navigation API unit does not cover this API.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `history.pushState` or `pushState` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch history mutations made later.
2. The test module has no history.pushState fixture. Not a test run.
3. The preview script does not call `history.pushState`.
4. `SECURITY.md` does not define a history-mutation policy.

**VERIFIED:** no `history.pushState` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `history.pushState(...)` call in inline script is not covered by a history-mutation prohibition. The existing bans can still fail if those names appear in the source text. No claim covers `replaceState` or indirect paths.

## Boundary and threat considerations

The relevant surface is `history.pushState(state, title, url)`. A script can alter the visible URL or store structured state in the history entry. The preview's safety argument depends on the page remaining a single, unchanging intake surface.

History mutation stays outside Slice 1. A future proposal must separately name which history changes are allowed and how the session boundary remains in force. Do not treat the Navigation API ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M294-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pushState` or `replaceState`.
- Add an inert fixture that calls `history.pushState` with a same-document fragment.
- Keep a positive control that the existing dynamic-code bans remain in force.
- State that lexical checks do not cover `location.hash` assignment or indirect paths.

M294-01 does not authorize checker or test edits, history mutation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `history.pushState` absence.
- **INFERRED:** no history-mutation-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, history, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M294-01 remains owner-gated.

**Unit 294 result:** a distinct `history.pushState` boundary is documented. Do not implement M294-01 without owner approval.
