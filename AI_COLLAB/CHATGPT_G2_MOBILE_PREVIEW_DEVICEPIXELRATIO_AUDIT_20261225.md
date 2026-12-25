# Unit 336 — window.devicePixelRatio boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `d3cebb9ffdcaf8ea54aee33ddd4c86775a525a0a`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use device pixel ratio. `window.devicePixelRatio` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize pixel-ratio reads.

`window.devicePixelRatio` lets script read the device pixel ratio. That can expose display characteristics after static checks have passed. It is distinct from ordinary CSS media queries and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `devicePixelRatio` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `devicePixelRatio` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch pixel-ratio queries made later.
2. The test module has no devicePixelRatio fixture. Not a test run.
3. The preview script does not access `devicePixelRatio`.
4. `SECURITY.md` does not define a pixel-ratio policy.

**VERIFIED:** no `devicePixelRatio` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.devicePixelRatio` read in inline script is not covered by a pixel-ratio prohibition. Existing CSS does not cover this. No claim covers other display paths.

## Boundary and threat considerations

The relevant surface is `window.devicePixelRatio`. A script can read the pixel ratio. The preview's safety argument depends on no unexpected display-characteristic queries beyond the current page session.

Device pixel ratio stays outside Slice 1. A future proposal must separately name which pixel-ratio reads may be used and how the no-telemetry boundary remains in force. Do not treat CSS media queries as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M336-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `devicePixelRatio`.
- Add an inert fixture that checks for `devicePixelRatio` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other display APIs or indirect paths.

M336-01 does not authorize checker or test edits, pixel-ratio queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `devicePixelRatio` absence.
- **INFERRED:** no devicePixelRatio-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, devicePixelRatio, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M336-01 remains owner-gated.

**Unit 336 result:** a distinct `devicePixelRatio` boundary is documented. Do not implement M336-01 without owner approval.
