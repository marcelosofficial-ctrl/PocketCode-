# Unit 1076 — EyeDropper boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use EyeDropper. `EyeDropper` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize color picking.

`new EyeDropper` lets script pick a color from the screen. That can sample pixel data after static checks have passed. It is distinct from ordinary canvas reads.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `EyeDropper` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `EyeDropper` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch EyeDropper construction made later.
2. The test module has no EyeDropper fixture. Not a test run.
3. The preview script does not construct an `EyeDropper`.
4. `SECURITY.md` does not define an eye-dropper policy.

**VERIFIED:** no `EyeDropper` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new EyeDropper()` call in inline script is not covered by an EyeDropper prohibition. The existing bans can still fail if those names appear. No claim covers ordinary canvas reads.

## Boundary and threat considerations

The relevant surface is `eyedropper.open`. A script can sample any pixel on the screen. The preview's safety argument depends on no screen sampling beyond the current page.

EyeDropper stays outside Slice 1. A future proposal must separately name which sampling is allowed and how the no-screen-read boundary remains in force. Do not treat ordinary canvas reads as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1076-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `EyeDropper`.
- Add an inert fixture that constructs an EyeDropper without opening it.
- Keep a positive control that the existing canvas remains allowed.
- State that lexical checks do not cover ordinary canvas reads.

M1076-01 does not authorize checker or test edits, EyeDropper, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `EyeDropper` absence.
- **INFERRED:** no EyeDropper-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, EyeDropper, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1076-01 remains owner-gated.

**Unit 1076 result:** a distinct `EyeDropper` boundary is documented. Do not implement M1076-01 without owner approval.
