# Unit 194 — mobile preview browser file-write API guard audit

**Status:** DONE — exact-head static source/test inventory only  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `65d55813d65cd11b51256cd2ac0f1f2ef9e55ff3`

## Scope and prior-work separation

This audit checks whether the mobile-preview static checker prevents inline JavaScript from using the browser File System Access API to create or write persistent user files. It is distinct from U176–U178 browser persistence APIs (cookies, CacheStorage/OPFS and `window.name`), U188–U191 navigation/form/resource egress, and U190's declarative markup checks. It also does not repeat the existing HTML `download`-attribute guard.

No source or test implementation changes are authorized by this audit. Existing G2 implementation remains owner-gated.

## Exact source and test pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |

All three files were fetched from the reviewed branch. The branch resolved to the reviewed HEAD above.

## Verified source facts

1. `check_html()` scans inline script blocks against `FORBIDDEN_SCRIPT`. The list covers network, browser persistence, workers/dynamic code, clipboard reads, drag/drop and file-content-reading APIs, including `indexedDB`, `localStorage`, `sessionStorage`, `FileReader`, `.arrayBuffer()`, `.stream()` and `.text()`.
2. The checker separately rejects markup with a `download=` attribute as “Downloadable output artifact control is not allowed.”
3. Neither the script-pattern list nor the separate markup rule names `showSaveFilePicker()`, `showDirectoryPicker()`, `createWritable()` or `createSyncAccessHandle()`. The focused tests contain no corresponding mutation fixtures.
4. The pinned preview HTML contains no File System Access API references and no `download=` attribute. This is a static-checker mutation gap, not evidence that the current page writes files.

## Finding — script-driven persistent file writes are not covered by the current guard

**INFERRED checker gap:** an inline-script mutation that calls `showSaveFilePicker()` and then `createWritable()` / `write()` / `close()` is not named by the current forbidden-script patterns. The API can create or overwrite a user-selected file, persisting page-derived content outside the current page session. A directory-handle route can similarly obtain writable file handles. The existing `download=` markup check does not cover these JavaScript API calls.

This matters because the preview makes an explicit no-save/no-persistence promise and says the draft and selected-file metadata are session-only. The static checker currently catches several other persistence routes, but does not establish a complete browser sandbox or exhaustive ban on every filesystem capability.

## Bounded regression proposal

**M194-01 — owner-gated only:** add focused inline-script mutation fixtures for:
- `showSaveFilePicker()` followed by `createWritable()`;
- `showDirectoryPicker()` followed by a file-handle writable path, if the chosen checker pattern is intended to cover directory-based writes.

Each injected mutation should produce a persistence/file-write checker error while the unmodified baseline remains accepted. Keep the existing markup `download=` regression separate. Do not claim exhaustive coverage of aliases, computed property access, retained handles, browser-specific legacy filesystem APIs, or all possible file-export techniques.

Before implementation, decide whether the guard should reject only the named picker/write APIs or a broader, documented filesystem capability family. Do not add a pattern that accidentally rejects the existing permitted `input[type=file]` selection path or ordinary text editing/copy behavior.

## Evidence classification and boundaries

- **VERIFIED:** exact branch/HEAD and blob pins; checker pattern inventory; existing download-attribute rule; absence of these APIs in current preview HTML and focused test source.
- **INFERRED:** the two proposed script mutation forms are not matched by the currently inspected checker rules.
- **NOT RUN:** checker, Python tests, CI, browser, accessibility, device, runtime, provider, storage or host validation.
- **UNCHANGED:** no source, test, preview HTML, runtime, provider, storage, transport, origin or host edits. No owner decision, G2 implementation authorization, spend or external action.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

**Unit 194 result:** completed a distinct static-checker audit of browser File System Access write surfaces. M194-01 is a bounded, owner-gated test proposal. Next: Unit 195, refresh the live queue and continue the exact-head inventory without duplicating M135–M194.
