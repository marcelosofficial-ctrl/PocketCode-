# Unit 1087 — transferControlToOffscreen boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use transferControlToOffscreen. `transferControlToOffscreen` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize control transfer.

`canvas.transferControlToOffscreen` lets script move a canvas to a worker. That can detach drawing from the main thread after static checks have passed. It is distinct from ordinary canvas and from OffscreenCanvas.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `transferControlToOffscreen` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `transferControlToOffscreen` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch transfer calls made later.
2. The test module has no transferControlToOffscreen fixture. Not a test run.
3. The preview script does not call `transferControlToOffscreen`.
4. `SECURITY.md` does not define a transfer-control policy.

**VERIFIED:** no `transferControlToOffscreen` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `canvas.transferControlToOffscreen()` call in inline script is not covered by a transfer-control prohibition. The existing bans can still fail if those names appear. No claim covers ordinary canvas or OffscreenCanvas.

## Boundary and threat considerations

The relevant surface is `transferControlToOffscreen`. A script can move canvas control to a worker. The preview's safety argument depends on no worker-based drawing beyond the current page.

transferControlToOffscreen stays outside Slice 1. A future proposal must separately name which transfers may be used and how the no-worker-drawing boundary remains in force. Do not treat ordinary canvas as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1087-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `transferControlToOffscreen`.
- Add an inert fixture that checks for `transferControlToOffscreen` without calling it.
- Keep a positive control that the existing canvas remains allowed.
- State that lexical checks do not cover OffscreenCanvas.

M1087-01 does not authorize checker or test edits, transferControlToOffscreen, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `transferControlToOffscreen` absence.
- **INFERRED:** no transfer-control-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, transfer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1087-01 remains owner-gated.

**Unit 1087 result:** a distinct `transferControlToOffscreen` boundary is documented. Do not implement M1087-01 without owner approval.
