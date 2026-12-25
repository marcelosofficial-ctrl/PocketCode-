# Unit 259 — File System Access picker boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `showOpenFilePicker`, `showSaveFilePicker`, or `showDirectoryPicker`. The checker has no File System Access picker pattern, the tests have no picker-handle fixture, and `SECURITY.md` has no persistent file-handle or directory-write policy. The checker scans inline script text only.

File System Access can return read/write handles to files and directories the user picks, including handles that outlive the gesture. That is distinct from the preview's `<input type="file">`, which exposes a `File` list for filename and size only, and from U255 File Handling, which is OS launch rather than an in-page picker. It is unused, and this audit does not authorize it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `showOpenFilePicker`, `showSaveFilePicker`, `showDirectoryPicker`, or `FileSystemHandle` pattern. It does forbid `FileReader` and `Blob` `text` / `arrayBuffer` / `stream` calls. Those are content-read bans, not a handle-picker prohibition. `indexedDB` is also forbidden, which blocks one common way to persist handles, not the picker call itself.
2. The test module has no inspected File System Access identifier and no fixture for open, save, or directory handles. Not a test run.
3. The preview uses a native file input and states that contents are not read or uploaded. It does not request a writable handle or a directory.
4. `SECURITY.md` does not define a File System Access handle, save-picker, or directory-access policy.

**VERIFIED:** no File System Access picker-specific guard, fixture, preview use, or SECURITY policy was found. Broader content-read and IndexedDB bans exist and are different rules.

**INFERRED:** a future direct `showOpenFilePicker()` call in inline script is not covered by a picker-specific prohibition. A follow-on `getFile().text()` may trip the existing `\.text\s*\(` ban. No claim covers indirect paths or handles obtained without those method names.

## Boundary and threat considerations

The relevant surface is `showOpenFilePicker`, `showSaveFilePicker`, `showDirectoryPicker`, `FileSystemFileHandle`, `FileSystemDirectoryHandle`, `createWritable`, and `queryPermission` / `requestPermission`. A directory handle can read or write many files. A writable stream can replace user files. Permission grants can be persisted. A browser picker is not an application decision to read contents, to write, or to keep a handle.

This preview's contract is metadata-only selection. File System Access stays outside Slice 1. A future proposal must separately name read versus write, file versus directory, permission persistence, and byte bounds. Do not treat the existing file input as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M259-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider forbidden patterns for `showOpenFilePicker`, `showSaveFilePicker`, and `showDirectoryPicker`.
- Add inert fixtures for each picker and for `createWritable`.
- Keep a positive control that the existing metadata-only file input remains allowed.
- State that lexical checks do not cover indirect paths, and do not remove the existing content-read bans.

M259-01 does not authorize checker or test edits, file writes, directory access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; picker-identifier absence in the four files; existing content-read patterns are present in the checker.
- **INFERRED:** no picker-specific direct guard. Content-read bans are a different rule.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, picker, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M259-01 remains owner-gated.

**Unit 259 result:** a distinct File System Access picker and handle boundary is documented. Do not implement M259-01 without owner approval.
