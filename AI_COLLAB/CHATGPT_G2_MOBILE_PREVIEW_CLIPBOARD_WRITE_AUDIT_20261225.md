# Unit 330 — navigator.clipboard.write boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `76963111609529f681ac502b0a7871eff02fba94`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use clipboard write. `navigator.clipboard.write` (or `.writeText`) is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize clipboard writes. Note: clipboard.read is already banned; write is separate.

`navigator.clipboard.write` lets script place data on the clipboard. That can affect the system clipboard after static checks have passed. It is distinct from the banned read and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `clipboard.write` was re-scanned on 2026-12-25 and remains absent. The existing ban is only for `clipboard.read`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` bans `navigator.clipboard.read` but has no `clipboard.write` or `writeText` pattern. The checker bans the read path. Those checks read the file text. They do not watch write operations made later.
2. The test module has no clipboard-write fixture. Not a test run.
3. The preview script does not call `navigator.clipboard.write` or `writeText`.
4. `SECURITY.md` does not define a clipboard-write policy.

**VERIFIED:** no `clipboard.write` guard, fixture, preview use, or SECURITY policy was found. Read remains banned.

**INFERRED:** a future `navigator.clipboard.write(...)` call in inline script is not covered by a write prohibition. The existing read ban does not cover this. No claim covers other clipboard paths.

## Boundary and threat considerations

The relevant surface is `navigator.clipboard.write` / `writeText`. A script can place content on the clipboard. The preview's safety argument depends on no unexpected clipboard mutation beyond the current page session.

Clipboard write stays outside Slice 1. A future proposal must separately name which writes may be used and how the no-telemetry boundary remains in force. Do not treat the read ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M330-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `clipboard.write` or `writeText`.
- Add an inert fixture that checks for `clipboard.write` without writing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other clipboard APIs or indirect paths.

M330-01 does not authorize checker or test edits, clipboard writes, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `clipboard.write` absence; read ban present.
- **INFERRED:** no write-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, clipboard, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M330-01 remains owner-gated.

**Unit 330 result:** a distinct `clipboard.write` boundary is documented. Do not implement M330-01 without owner approval.
