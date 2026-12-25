# Unit 357 — window.frameElement boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `66250dcd63a242984bd80827fe81981a8625fdb8`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the frame element. `window.frameElement` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize frame-element reads. Note: window.opener was audited as U353.

`window.frameElement` lets script access the element that embeds the current context. That can expose framing details after static checks have passed. It is distinct from opener and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `frameElement` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `frameElement` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch frame-element queries made later.
2. The test module has no frameElement fixture. Not a test run.
3. The preview script does not access `window.frameElement`.
4. `SECURITY.md` does not define a frame-element policy.

**VERIFIED:** no `window.frameElement` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.frameElement` read in inline script is not covered by a frame-element prohibition. The U353 opener audit does not cover this. No claim covers other framing paths.

## Boundary and threat considerations

The relevant surface is `window.frameElement`. A script can access the embedding element. The preview's safety argument depends on no unexpected framing queries beyond the current page session.

Frame element stays outside Slice 1. A future proposal must separately name which frame-element reads may be used and how the no-telemetry boundary remains in force. Do not treat opener as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M357-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `frameElement`.
- Add an inert fixture that checks for `window.frameElement` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other framing APIs or indirect paths.

M357-01 does not authorize checker or test edits, frame-element queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `frameElement` absence.
- **INFERRED:** no frameElement-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, frameElement, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M357-01 remains owner-gated.

**Unit 357 result:** a distinct `window.frameElement` boundary is documented. Do not implement M357-01 without owner approval.
