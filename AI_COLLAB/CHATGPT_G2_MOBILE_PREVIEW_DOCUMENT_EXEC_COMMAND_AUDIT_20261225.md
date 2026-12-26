# Unit 471 — document.execCommand boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `document.execCommand`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize execCommand.

`document.execCommand(command)` executes a command on the current document, selection, or given range. It is part of the deprecated Editing APIs. Distinct from ordinary textContent updates. The checker's bans do not name this method. The preview does not execute commands.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.execCommand` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `execCommand` pattern.
2. The test module has no execCommand fixture. Not a test run.
3. The preview does not execute commands. Updates are ordinary textContent.
4. `SECURITY.md` does not define an execCommand policy.

**VERIFIED:** no execCommand guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.execCommand(...)` call in inline script is not covered by existing bans. No claim covers the modern Clipboard API.

## Boundary and threat considerations

The relevant surface is executing editing commands. The preview is a static intake page with no need for rich-text commands. A scripted execCommand is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. execCommand can insert HTML or trigger browser UI the intake design does not require.

execCommand stays outside Slice 1. A future proposal must separately name why an editing command would be required. Do not treat ordinary textContent as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M471-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `execCommand`.
- Add an inert fixture that calls `execCommand` and does not use textContent.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover the modern Clipboard API unless that unit is added.

M471-01 does not authorize checker or test edits, execCommand, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `execCommand` absence.
- **INFERRED:** no execCommand-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M471-01 remains owner-gated.

**Unit 471 result:** a distinct `document.execCommand` boundary is documented. Do not implement M471-01 without owner approval.
