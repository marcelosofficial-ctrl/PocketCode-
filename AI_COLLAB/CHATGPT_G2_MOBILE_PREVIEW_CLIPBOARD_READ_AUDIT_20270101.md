# Unit 1005 — navigator.clipboard.read boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read the clipboard. `navigator.clipboard.read` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize clipboard reads.

`navigator.clipboard.read` lets script read arbitrary clipboard items. That can import data after static checks have passed. It is distinct from the existing `clipboard.readText` ban and from `writeText`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `clipboard.read` was re-scanned on 2027-01-01 and remains absent. The existing `clipboard.readText` ban does not cover this method.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has a pattern for `clipboard.readText` but none for `clipboard.read` without Text. The checker bans certain clipboard reads. Those checks read the file text. They do not watch other clipboard methods used later.
2. The test module has no clipboard.read fixture. Not a test run.
3. The preview script does not call `navigator.clipboard.read`.
4. `SECURITY.md` does not define a clipboard-read policy beyond the existing bans.

**VERIFIED:** no `clipboard.read` (non-Text) guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.clipboard.read()` call in inline script is not covered by a general clipboard-read prohibition. The existing readText ban can still fail if that name appears. No claim covers writeText.

## Boundary and threat considerations

The relevant surface is `navigator.clipboard.read()`. A script can obtain arbitrary clipboard contents. The preview's safety argument depends on explicit paste only.

General clipboard reads stay outside Slice 1. A future proposal must separately name which clipboard operations are allowed and how the explicit-paste boundary remains in force. Do not treat the readText ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1005-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `clipboard.read` that does not match only readText.
- Add an inert fixture that calls `clipboard.read` without using the result.
- Keep a positive control that the existing readText ban remains in force.
- State that lexical checks do not cover writeText.

M1005-01 does not authorize checker or test edits, clipboard reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `clipboard.read` (non-Text) absence. readText is already banned.
- **INFERRED:** no general clipboard-read-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, clipboard, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1005-01 remains owner-gated.

**Unit 1005 result:** a distinct `navigator.clipboard.read` boundary is documented. Do not implement M1005-01 without owner approval.
