# Unit 343 — navigator.hardwareConcurrency boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `5754126ab7079b1303e36824336f2e63c94b969d`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use hardware concurrency. `navigator.hardwareConcurrency` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize concurrency reads.

`navigator.hardwareConcurrency` lets script read the number of logical processors. That can expose device characteristics after static checks have passed. It is distinct from ordinary worker bans and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `hardwareConcurrency` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `hardwareConcurrency` pattern. The checker bans Workers. Those checks read the file text. They do not watch concurrency queries made later.
2. The test module has no hardwareConcurrency fixture. Not a test run.
3. The preview script does not access `navigator.hardwareConcurrency`.
4. `SECURITY.md` does not define a concurrency policy.

**VERIFIED:** no `navigator.hardwareConcurrency` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.hardwareConcurrency` read in inline script is not covered by a concurrency prohibition. Existing Worker bans do not cover this. No claim covers other device paths.

## Boundary and threat considerations

The relevant surface is `navigator.hardwareConcurrency`. A script can read processor count. The preview's safety argument depends on no unexpected device-characteristic queries beyond the current page session.

Hardware concurrency stays outside Slice 1. A future proposal must separately name which concurrency reads may be used and how the no-telemetry boundary remains in force. Do not treat Worker bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M343-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `hardwareConcurrency`.
- Add an inert fixture that checks for `navigator.hardwareConcurrency` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other device APIs or indirect paths.

M343-01 does not authorize checker or test edits, concurrency queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `hardwareConcurrency` absence.
- **INFERRED:** no hardwareConcurrency-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, hardwareConcurrency, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M343-01 remains owner-gated.

**Unit 343 result:** a distinct `navigator.hardwareConcurrency` boundary is documented. Do not implement M343-01 without owner approval.
