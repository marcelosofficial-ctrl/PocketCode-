# Unit 438 — createWritable boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `createWritable`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize writable file streams.

`handle.createWritable()` returns a writable stream for a `FileSystemFileHandle`. It is the write side of the File System Access API. Distinct from U429 `showSaveFilePicker` (the picker). The checker's bans do not name this method. The preview does not save the draft.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`createWritable` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `createWritable` pattern.
2. The test module has no createWritable fixture. Not a test run.
3. The preview does not create a writable stream. The draft stays in the textarea.
4. `SECURITY.md` does not define a createWritable policy.

**VERIFIED:** no createWritable guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `handle.createWritable()` call in inline script is not covered by existing bans or by U429. No claim covers other File System Access write paths.

## Boundary and threat considerations

The relevant surface is creating a writable stream on a file handle. The preview's contract is that the draft exists only in the current page session. A scripted writable is a real export, even without a picker, and is not named by the existing forbidden list. Writing to disk is outside the intake design.

createWritable stays outside Slice 1. A future proposal must separately name what bytes may be written and whether a handle may be kept. Do not treat U429 or the clipboard copy as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M438-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `createWritable`.
- Add an inert fixture that calls `createWritable` and does not call `showSaveFilePicker`.
- Keep a positive control that the existing Copy handler remains allowed.
- State that lexical checks do not cover other write paths unless those units are added.

M438-01 does not authorize checker or test edits, writable streams, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `createWritable` absence.
- **INFERRED:** no createWritable-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M438-01 remains owner-gated.

**Unit 438 result:** a distinct `createWritable` boundary is documented. Do not implement M438-01 without owner approval.
