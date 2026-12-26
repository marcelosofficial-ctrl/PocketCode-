# Unit 458 — webkitdirectory boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `webkitdirectory`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a directory file input.

`webkitdirectory` is an attribute on `<input type="file">`. When set, the picker selects a folder and the input receives every file in it. That is distinct from U435 `showDirectoryPicker`, which returns a directory handle, and from the preview's current file input, which selects files and records names and sizes only.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | file-input checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview file input |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`webkitdirectory` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. The checker requires the file input. It has no `webkitdirectory` pattern.
2. The test module has no `webkitdirectory` fixture. Not a test run.
3. The preview's file input does not set `webkitdirectory`. It does not receive a folder.
4. `SECURITY.md` does not define a directory-input policy.

**VERIFIED:** no `webkitdirectory` guard, fixture, preview attribute, or SECURITY policy was found.

**INFERRED:** a future `webkitdirectory` attribute is not covered by U435 or by the file-input id check. No claim covers the `directory` attribute without the webkit prefix, which was not this token, or indirect paths.

## Boundary and threat considerations

The relevant surface is the attribute and the resulting `FileList`. One gesture can add every file in a folder. The preview would then list those names and sizes. It still would not read bytes unless another change did. The current contract is an explicit file selection, not a whole folder. A directory attribute is not permission to import a folder.

`webkitdirectory` stays outside Slice 1. A future proposal must separately name whether a folder may be selected and whether any byte may be read. Do not treat U435 as this attribute.

Upstream specification and browser support were **NOT RESEARCHED**.

## M458-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `webkitdirectory`.
- Add an inert fixture that sets the attribute on a file input and still has the required input id.
- Keep a positive control that the current input, without the attribute, remains allowed.
- State that lexical checks do not cover a bare `directory` attribute unless that name is added, and do not cover indirect paths.

M458-01 does not authorize checker or test edits, folder selection, content reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `webkitdirectory` absence.
- **INFERRED:** no webkitdirectory-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, picker, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M458-01 remains owner-gated.

**Unit 458 result:** a distinct `webkitdirectory` boundary is documented. Do not implement M458-01 without owner approval.
