# Unit 316 — navigator.share boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `2eb4c4f4c91d9e477e046ee532cd30a8f08564b7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Web Share API. `navigator.share` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize share sheet invocation.

`navigator.share` lets script open the system share sheet with text or files. That can leak content after static checks have passed. It is distinct from ordinary clipboard write and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.share` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `share` or `canShare` pattern. The checker bans certain clipboard reads. Those checks read the file text. They do not watch share requests made later.
2. The test module has no share fixture. Not a test run.
3. The preview script does not call `navigator.share`. It uses `navigator.clipboard.writeText` for the sample.
4. `SECURITY.md` does not define a share policy.

**VERIFIED:** no `navigator.share` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.share(...)` call in inline script is not covered by a share prohibition. Existing clipboard bans do not cover this method. No claim covers other sharing paths.

## Boundary and threat considerations

The relevant surface is `navigator.share` and `navigator.canShare`. A script can invoke the system share sheet. The preview's safety argument depends on no unexpected content egress beyond the current page session.

Web Share stays outside Slice 1. A future proposal must separately name which content may be shared and how the no-telemetry boundary remains in force. Do not treat clipboard rules as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M316-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `share` or `canShare`.
- Add an inert fixture that checks for `navigator.share` without opening a sheet.
- Keep a positive control that the existing clipboard-write code remains allowed.
- State that lexical checks do not cover other sharing APIs or indirect paths.

M316-01 does not authorize checker or test edits, sharing, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.share` absence.
- **INFERRED:** no share-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, share, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M316-01 remains owner-gated.

**Unit 316 result:** a distinct `navigator.share` boundary is documented. Do not implement M316-01 without owner approval.
