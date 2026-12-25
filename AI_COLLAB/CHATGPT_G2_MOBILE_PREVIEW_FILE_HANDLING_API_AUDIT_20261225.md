# Unit 255 — File Handling API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned mobile intake preview does not use the File Handling API. The static checker has no `launchQueue` pattern, the focused tests have no launch-queue fixture, and `SECURITY.md` has no OS file-launch policy. The checker is a finite inline-script scan, not a launch monitor.

File Handling lets an installed web app register as a handler for file types and receive those files through `launchQueue.setConsumer` when the operating system launches the app. That is distinct from the preview's explicit `<input type="file">` inventory, which records filename and size only. It is unused here, and this audit does not authorize it.

## Exact source pins

Fetched from commit `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`. Git blob SHAs recomputed from those bytes. Later documentation commits did not change these four blobs.

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

## Verified repository observations

1. `FORBIDDEN_SCRIPT` contains no `launchQueue` or `LaunchParams` pattern. It does forbid `FileReader` and `Blob` `text` / `arrayBuffer` / `stream` calls. Those rules are content-read bans, not a file-launch prohibition.
2. The test module has 252 statically counted `test_*` methods and no inspected `launchQueue` identifier. No fixture covers `setConsumer`, `LaunchParams.files`, or a file-handler launch. This is a source inventory, not a test run.
3. The preview accepts only user-chosen `.txt` and `.csv` files through a native picker and keeps filename plus size. It does not register an operating-system file handler.
4. `SECURITY.md` does not define a file-handler, launch-queue, or OS-opened-file policy.

**VERIFIED:** no File Handling-specific guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `launchQueue.setConsumer` call in inline script is not covered by a launch-queue-specific prohibition. Existing content-read bans may still reject a consumer that immediately calls `file.text()`. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `launchQueue.setConsumer(callback)` and `LaunchParams.files`, which are `FileSystemHandle` objects for files the operating system opened with the app. That path can deliver file contents the user did not pick inside the page, including types outside the preview allowlist. A browser install manifest is not an application decision about which files may enter the draft, whether bytes may be read, or whether a launch may be treated as an intentional import.

This intake preview requires an explicit in-page selection. OS file launch stays outside Slice 1. A future proposal must separately name accepted types, handle-to-bytes rules, and the difference between a launch and a picker selection. Do not treat the existing file input as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M255-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `launchQueue`.
- Add an inert fixture for `setConsumer` and reading `LaunchParams.files`.
- Keep a positive control that the existing metadata-only file input remains allowed.
- State that lexical checks do not cover indirect paths.

M255-01 does not authorize checker or test edits, file-handler registration, content reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no File Handling-specific direct guard in the checker tuple. Existing blob-read bans are a different rule.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, launch queue, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M255-01 remains owner-gated.

**Unit 255 result:** a distinct File Handling / launch-queue boundary is documented. Do not implement M255-01 without owner approval.
