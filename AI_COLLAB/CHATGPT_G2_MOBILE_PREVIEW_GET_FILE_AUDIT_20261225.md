# Unit 439 — getFile boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getFile`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize reading file bytes from a handle.

`handle.getFile()` returns a `File` object from a `FileSystemFileHandle`. It is the read side of the File System Access API. Distinct from U428 `showOpenFilePicker` (the picker) and from the preview's native file input, which yields a one-shot `File` list for metadata only. The checker's file-input checks do not name this method. The preview never reads file bytes.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | file-input checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview file input |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getFile` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. The checker requires the file input by id. It has no `getFile` pattern.
2. The test module has no getFile fixture. Not a test run.
3. The preview uses the file input for names and sizes only. It does not call `getFile`.
4. `SECURITY.md` does not define a getFile policy.

**VERIFIED:** no getFile guard, fixture, preview use, or SECURITY policy was found. The existing file input is a different control.

**INFERRED:** a future `handle.getFile()` call in inline script is not covered by the file-input checks or by U428. No claim covers other handle methods.

## Boundary and threat considerations

The relevant surface is reading bytes from a file handle. The preview's contract is explicit import of names and sizes, not contents. A scripted getFile reads the user's file content, even after a one-shot picker, and is not named by the existing forbidden list. Content reads are outside the intake design.

getFile stays outside Slice 1. A future proposal must separately name whether any byte may be read. Do not treat the file input or U428 as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M439-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getFile`.
- Add an inert fixture that calls `getFile` and still contains the required file input.
- Keep a positive control that the existing input, which records name and size only, remains allowed.
- State that lexical checks do not cover other handle methods unless those units are added.

M439-01 does not authorize checker or test edits, file content reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getFile` absence.
- **INFERRED:** no getFile-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M439-01 remains owner-gated.

**Unit 439 result:** a distinct `getFile` boundary is documented. Do not implement M439-01 without owner approval.
