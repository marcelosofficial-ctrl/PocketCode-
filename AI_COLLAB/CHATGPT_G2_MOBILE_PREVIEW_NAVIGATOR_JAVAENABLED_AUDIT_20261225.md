# Unit 376 — navigator.javaEnabled boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `459ed384cd277d7f6b1506a93686ec016d900326`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the javaEnabled method. `navigator.javaEnabled` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize javaEnabled calls.

`navigator.javaEnabled` lets script check whether Java is enabled. That can expose environment details after static checks have passed. It is distinct from other environment queries and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `javaEnabled` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `javaEnabled` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch javaEnabled calls made later.
2. The test module has no javaEnabled fixture. Not a test run.
3. The preview script does not call `navigator.javaEnabled`.
4. `SECURITY.md` does not define a javaEnabled policy.

**VERIFIED:** no `navigator.javaEnabled` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.javaEnabled` call in inline script is not covered by a javaEnabled prohibition. Prior environment audits do not cover this. No claim covers other capability paths.

## Boundary and threat considerations

The relevant surface is `navigator.javaEnabled`. A script can query Java support. The preview's safety argument depends on no unexpected capability queries beyond the current page session.

JavaEnabled stays outside Slice 1. A future proposal must separately name which javaEnabled calls may be used and how the no-telemetry boundary remains in force. Do not treat other environment properties as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M376-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `javaEnabled`.
- Add an inert fixture that checks for `navigator.javaEnabled` without calling.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other capability APIs or indirect paths.

M376-01 does not authorize checker or test edits, javaEnabled calls, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `javaEnabled` absence.
- **INFERRED:** no javaEnabled-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, javaEnabled, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M376-01 remains owner-gated.

**Unit 376 result:** a distinct `navigator.javaEnabled` boundary is documented. Do not implement M376-01 without owner approval.
