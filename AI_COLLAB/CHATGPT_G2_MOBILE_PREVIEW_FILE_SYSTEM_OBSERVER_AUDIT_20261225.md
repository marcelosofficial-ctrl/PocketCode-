# Unit 690 — FileSystemObserver boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `FileSystemObserver`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize watching a file-system handle.

`new FileSystemObserver(callback)` reports changes to a file or a directory the page already holds. A `showDirectoryPicker` file already exists and is not this observer. The preview does not observe the file system.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`FileSystemObserver` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `FileSystemObserver` pattern.
2. The test module has no FileSystemObserver fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `FileSystemObserver` use.
4. `SECURITY.md` does not define a file-system-observer policy.

**VERIFIED:** no `FileSystemObserver` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new FileSystemObserver` call is not covered by a directory-picker audit that does not spell this name. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `FileSystemObserver`. After a folder is granted, the page can learn when files appear, change, or disappear. This preview does not watch folders. A file-system observer is not permission to watch the disk.

`FileSystemObserver` stays outside Slice 1. A future proposal must keep it separate from `showDirectoryPicker`. Do not treat a file input as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M690-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `FileSystemObserver`.
- Add an inert fixture that constructs a `FileSystemObserver` and does not call `showDirectoryPicker`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M690-01 does not authorize checker or test edits, file watching, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `FileSystemObserver` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no FileSystemObserver-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, files, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M690-01 remains owner-gated.

**Unit 690 result:** a distinct `FileSystemObserver` boundary is documented. Do not implement M690-01 without owner approval.
