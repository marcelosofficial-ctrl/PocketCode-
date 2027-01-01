# Unit 1117 — clipboard.write boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use clipboard.write. `write` is absent from the checker, tests, preview, and `SECURITY.md` in a clipboard context. This audit does not authorize clipboard writes of arbitrary data.

`clipboard.write` lets script place ClipboardItem objects on the clipboard. That can copy images or other formats after static checks have passed. It is distinct from ordinary text selection.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `write` was re-scanned on 2027-01-01 and remains absent in a clipboard context.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no clipboard `write` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch clipboard.write calls made later.
2. The test module has no clipboard.write fixture. Not a test run.
3. The preview script does not call `clipboard.write`.
4. `SECURITY.md` does not define a clipboard.write policy.

**VERIFIED:** no clipboard.write guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `clipboard.write(...)` call in inline script is not covered by a clipboard.write prohibition. The existing bans can still fail if those names appear. No claim covers ordinary text selection.

## Boundary and threat considerations

The relevant surface is `clipboard.write`. A script can push rich data to the clipboard. The preview's safety argument depends on no rich clipboard writes beyond the current page.

clipboard.write stays outside Slice 1. A future proposal must separately name which rich writes may be used and how the no-rich-write boundary remains in force. Do not treat ordinary text selection as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1117-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for clipboard `write`.
- Add an inert fixture that checks for `clipboard.write` without calling it.
- Keep a positive control that the existing text selection remains allowed.
- State that lexical checks do not cover ordinary text selection.

M1117-01 does not authorize checker or test edits, clipboard.write, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; clipboard.write absence.
- **INFERRED:** no clipboard.write-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, clipboard.write, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1117-01 remains owner-gated.

**Unit 1117 result:** a distinct clipboard.write boundary is documented. Do not implement M1117-01 without owner approval.
