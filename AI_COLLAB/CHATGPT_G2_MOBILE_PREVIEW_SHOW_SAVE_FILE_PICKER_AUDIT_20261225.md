# Unit 429 — showSaveFilePicker boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `showSaveFilePicker`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize saving a file to the user's disk.

`window.showSaveFilePicker()` opens a save picker and returns a handle. `handle.createWritable()` can then write bytes. That is the save side of the File System Access API. U428 is the open picker. The preview does not save the draft. Copy writes an illustrative sample to the clipboard, not to a file.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`showSaveFilePicker` was re-scanned across those bytes on 2026-12-25. `createWritable` was also absent in that scan and is not a separate unit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `showSaveFilePicker` pattern and no `createWritable` pattern.
2. The test module has no save-picker fixture. Not a test run.
3. The preview does not save a file. The draft stays in the textarea.
4. `SECURITY.md` does not define a save-picker policy.

**VERIFIED:** no `showSaveFilePicker` guard, fixture, preview call, or SECURITY policy was found. `createWritable` is also absent.

**INFERRED:** a future `showSaveFilePicker()` call is not covered by U428 or by the clipboard checks. No claim covers an `<a download>` element, which was not this scan, or indirect paths.

## Boundary and threat considerations

The relevant surface is the save picker and the writable stream. Script could write the textarea value into a file the user names. That is a real export, even without `fetch`. This preview does not offer it. A save picker is not permission to write the draft to disk.

`showSaveFilePicker` stays outside Slice 1. A future proposal must separately name what bytes may be written and whether a handle may be kept. Do not treat Copy or U428 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M429-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `showSaveFilePicker`.
- Add an inert fixture that calls it and does not call `showOpenFilePicker` or `clipboard.writeText`.
- Keep a positive control that the existing Copy handler remains allowed.
- State that lexical checks do not cover `<a download>` unless that unit is added, and do not cover indirect paths.

M429-01 does not authorize checker or test edits, saving files, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `showSaveFilePicker` and `createWritable` absence.
- **INFERRED:** no save-picker-specific direct guard. `<a download>` was not scanned.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, save, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M429-01 remains owner-gated.

**Unit 429 result:** a distinct `showSaveFilePicker` boundary is documented. Do not implement M429-01 without owner approval.
