# Unit 428 — showOpenFilePicker boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `showOpenFilePicker`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize the File System Access open picker.

`window.showOpenFilePicker()` opens a picker and returns file handles. A handle can be read again later. That is different from the preview's `<input type="file">`, which yields a one-shot `File` list for the names and sizes the page already shows. The preview never reads file bytes. U429 covers `showSaveFilePicker` separately.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | file-input checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview file input |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`showOpenFilePicker` was re-scanned across those bytes on 2026-12-25. `showDirectoryPicker` was also absent in that scan and is not this unit.

## Verified repository observations

1. The checker requires the file input by id. It has no `showOpenFilePicker` pattern.
2. The test module has no File System Access picker fixture. Not a test run.
3. The preview uses the file input. It records name and size only. It does not call `showOpenFilePicker` or `getFile`.
4. `SECURITY.md` does not define a file-handle policy.

**VERIFIED:** no `showOpenFilePicker` guard, fixture, preview call, or SECURITY policy was found. The existing file input is a different control.

**INFERRED:** a future `showOpenFilePicker()` call is not covered by the file-input id check. No claim covers `getFile()` or `createWritable`, which were not this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is the picker and the `FileSystemFileHandle` it returns. `handle.getFile()` reads bytes. A persisted handle, where the browser allows it, can outlive the page. The preview's contract is explicit import of names and sizes, not contents, and not a durable permission. A system file picker is not permission to read the user's files.

`showOpenFilePicker` stays outside Slice 1. A future proposal must separately name whether any handle may be kept and whether any byte may be read. Do not treat the file input as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M428-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `showOpenFilePicker`.
- Add an inert fixture that calls it and still contains the required file input.
- Keep a positive control that the existing input, which records name and size only, remains allowed.
- State that lexical checks do not cover `showDirectoryPicker` unless that unit is added, and do not cover indirect paths.

M428-01 does not authorize checker or test edits, file handles, content reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `showOpenFilePicker` and `showDirectoryPicker` absence.
- **INFERRED:** no open-picker-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, picker, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M428-01 remains owner-gated.

**Unit 428 result:** a distinct `showOpenFilePicker` boundary is documented. Do not implement M428-01 without owner approval.
