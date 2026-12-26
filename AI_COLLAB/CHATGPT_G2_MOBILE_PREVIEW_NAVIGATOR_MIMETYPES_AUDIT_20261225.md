# Unit 373 — navigator.mimeTypes boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `71ac5ef248944a30867766c6cef3e56af40dd263`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the mimeTypes collection. `navigator.mimeTypes` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize mimeTypes access. Note: navigator.plugins was audited as U372.

`navigator.mimeTypes` lets script enumerate supported MIME types. That can expose environment details after static checks have passed. It is distinct from plugins and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `mimeTypes` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `mimeTypes` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch mimeTypes queries made later.
2. The test module has no mimeTypes fixture. Not a test run.
3. The preview script does not access `navigator.mimeTypes`.
4. `SECURITY.md` does not define a mimeTypes policy.

**VERIFIED:** no `navigator.mimeTypes` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.mimeTypes` access in inline script is not covered by a mimeTypes prohibition. The U372 plugins audit does not cover this. No claim covers other MIME paths.

## Boundary and threat considerations

The relevant surface is `navigator.mimeTypes`. A script can enumerate MIME types. The preview's safety argument depends on no unexpected MIME queries beyond the current page session.

MimeTypes stays outside Slice 1. A future proposal must separately name which mimeTypes operations may be used and how the no-telemetry boundary remains in force. Do not treat plugins as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M373-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `mimeTypes`.
- Add an inert fixture that checks for `navigator.mimeTypes` without accessing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other environment APIs or indirect paths.

M373-01 does not authorize checker or test edits, mimeTypes access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `mimeTypes` absence.
- **INFERRED:** no mimeTypes-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, mimeTypes, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M373-01 remains owner-gated.

**Unit 373 result:** a distinct `navigator.mimeTypes` boundary is documented. Do not implement M373-01 without owner approval.
