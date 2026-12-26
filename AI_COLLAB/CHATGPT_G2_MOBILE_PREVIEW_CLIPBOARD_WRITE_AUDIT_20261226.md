# Unit 728 — clipboard.write boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.clipboard.write` or `navigator.clipboard.writeText`. Those identifiers are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize clipboard write.

`navigator.clipboard.write(data)` and `navigator.clipboard.writeText(text)` place data on the system clipboard. The checker's clipboard-read ban does not match these write methods. The preview does not write to the clipboard.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Clipboard write methods were re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` names clipboard read. It does not name write methods.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `clipboard.write` or `clipboard.writeText` pattern. It does name clipboard read.
2. The test module has no clipboard-write fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no clipboard-write use.
4. `SECURITY.md` does not define a clipboard-write policy.

**VERIFIED:** no clipboard-write guard, fixture, preview use, or SECURITY policy was found. The clipboard-read ban exists.

**INFERRED:** a future `navigator.clipboard.write(...)` or `navigator.clipboard.writeText(...)` call is not covered by the clipboard-read ban. No claim covers other clipboard methods as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is clipboard write. Script can place the draft on the system clipboard. This preview does not write to the clipboard. Writing to the clipboard is not permission to place the draft outside the page.

Clipboard write stays outside Slice 1. A future proposal must keep it separate from clipboard read. Do not treat the clipboard-read ban as these write methods.

Upstream specification and browser support were **NOT RESEARCHED**.

## M728-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider forbidden patterns for `clipboard.write` and `clipboard.writeText`.
- Add an inert fixture that calls `navigator.clipboard.writeText` and does not call a clipboard-read method.
- Keep the existing clipboard-read ban. Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other clipboard methods unless those names are added, and do not cover indirect paths.

M728-01 does not authorize checker or test edits, clipboard write, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; clipboard-write absence from `FORBIDDEN_SCRIPT`; clipboard-read ban exists.
- **INFERRED:** no clipboard-write-specific direct guard. Other clipboard methods were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, clipboard, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M728-01 remains owner-gated.

**Unit 728 result:** a distinct clipboard-write boundary is documented. Do not implement M728-01 without owner approval.
