Historical Units 82–85: accessibility labels/help, chooser-filter wording, clear focus, honest starter/file/handoff boundaries, session lifecycle and responsive layout were completed. All associated source/checker/tests remained NOT RUN; no browser, keyboard, screen-reader, device, CI, deployment or host validation was claimed. Unit 86 onward has detailed completion records below.

DONE: Unit 86 — audit remaining task-intake semantics and copy clarity.
Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Starting HEAD: e406a638e0e38171b223ca1e0a54ea93c46f010b

Changes:
- Hero copy now describes reviewing metadata for selected files and explicitly says files are not attached; removed the misleading suggestion that users choose files to attach.
- Picker help/label now describes .txt/.csv filename extensions. It says explicitly that only the filename extension is checked and MIME labels/content are not inspected.
- Visible limits now clarify that five inventory entries and 1 MiB apply to the combined inventory, including existing entries and additions.
- README aligned with metadata-only, filename-extension-only semantics.
- Checker now guards hero attachment semantics, filename-only validation disclosure and visible combined-inventory limits.
- Repaired a stale handoff regression whose mutation targeted a phrase absent from the current HTML; it now asserts the actual replacement occurred before checking rejection. Added two semantic-copy regressions. Test-method count: 69 (static source count).

Validation: checker/tests authored but NOT RUN. No Python execution, browser, keyboard, screen-reader, mobile device, CI/Actions, deployment or host validation. Static source checks do not prove rendered browser behavior or accessibility.

Scope: Slice 1 only. Issue #1 remains OPEN with seven unchecked criteria. $0 only; no runtime/provider/host/storage/transport/API choice, execution, persistence, network, upload, spend, deployment or device action. Preserve Pyodios artifact; do not rerun. D-INT-04 OPEN; T7 BLOCKED; T8 bytes NOT CAPTURED/golden BLOCKED. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. PR #2/#3/#4 untouched.

Implementation commit: c73f133e76874b0083c04aa156c031f8c498ee93
Compare from starting HEAD e406a638e0e38171b223ca1e0a54ea93c46f010b: 1 commit ahead, 0 behind; 8 files changed. All eight changed files were re-fetched from the live branch and their blob SHAs verified:
- prototypes/mobile-runner/index.html — 2c6f2d06d8fbcab13dfbc29ecec8e68c1788616f
- prototypes/mobile-runner/README.md — 937d3dba8f036f754f4b583263a0c555864f86fa
- scripts/check_mobile_prototype.py — 9ad4f779bfedb30d9672a523341994bb3966040d
- scripts/test_check_mobile_prototype.py — 5b70bd85d9b70b6c3fc0c4d8d11f811a0a71b496
- AI_COLLAB/START_HERE_AI.md — 4866bb997977951019539c0fc2d56bfb69a1118e
- AI_COLLAB/NEXT_TASK.md — 170096c17c702efc775ecce7fd298827b6175193
- AI_COLLAB/CHECKPOINT.md — f6d7828bc743deb4a5f57642de27426f00b68ee5
- AI_COLLAB/INBOX_chatgpt.md — 9ce7450a0d603906692654e3c05d9d0a596f6dc5

Next: Unit 87 — audit safe rendering of untrusted selected filenames and metadata; source-only, no browser/device/CI.


DONE: Unit 87 — safe rendering of untrusted selected filenames and metadata.
Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Starting HEAD: 919644e0681545916cfd3fa43f874649bfa76475

Changes:
- Kept the browser-provided filename on a text-only rendering path (textContent); no filename is interpreted as HTML.
- Added a display-only formatter that renders C0/C1 controls, selected invisible formatting characters, line separators and bidirectional control characters as visible \u{HEX} code-point notation. Original file.name remains the input to extension validation; display normalization does not change acceptance semantics.
- Set each filename's direction to auto and isolated its bidi rendering from neighboring size/metadata; retained wrapping for long names.
- Documented the display transformation and original-name validation distinction in the picker rules and README.
- Extended the static checker to require the formatter, textContent sink, direction isolation and disclosure; it now rejects innerHTML, outerHTML, insertAdjacentHTML and document.write in inline scripts.
- Added four regression methods covering HTML insertion, formatter presence, direction isolation and validation against the original filename. Focused suite now has 73 methods (static count only).

Validation: checker/tests authored but NOT RUN. No Python execution, browser, screen reader, keyboard, device, CI/Actions, deployment or host validation. Source-level guards do not prove browser rendering or assistive-technology behavior. This remains Slice 1 intake only; Issue #1 remains OPEN with seven unchecked criteria.

Implementation commit: 11cc09f5a1297a70e13e12bb24e1cd200ba089f4 (https://github.com/marcelosofficial-ctrl/PocketCode-/commit/11cc09f5a1297a70e13e12bb24e1cd200ba089f4). Compare from starting HEAD: 1 ahead, 0 behind; 8 files changed. All eight changed files were re-fetched from the live branch after the commit and their blob SHAs verified.
Next: Unit 88 — audit remaining metadata and inventory presentation edge cases; source-only, no browser/device/CI.


DONE: Unit 88 — metadata and inventory presentation fidelity.
Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Starting HEAD: 7d71aad7172adeb3d13e1f1d4b09e31ba97f6aa7

Changes:
- Inventory sizes now read “Size: N bytes”, using the exact browser File.size integer and locale grouping; no rounded KiB/MB conversion.
- Filename CSS explicitly preserves normal whitespace and wrapping; checker rejects ellipsis, line clamping and nowrap truncation.
- Display formatting preserves valid Unicode code points without normalization; original filename remains the extension-validation input.
- README explains exact byte display, wrapping and Unicode preservation. Three regression methods added; focused suite now has 76 methods (static count only).

Validation: checker/tests NOT RUN. No browser, screen-reader, keyboard, device, CI/Actions, deployment or host validation. Issue #1 OPEN; seven criteria unchecked. Slice 1 only; no execution/runtime/provider/host choice.

Implementation commit: afc2da169c8a0fa2dbbc58988b37862edeed230b
Continuity documentation commit: a2e4b5f47f545d127d9f72e2a79177728b0988f9
Compare from starting HEAD 7d71aad7172adeb3d13e1f1d4b09e31ba97f6aa7: 3 commits ahead, 0 behind; 8 files changed. The intermediate 7f839986f8e7154ecef9b87af554c2713cd00600 was an empty no-op commit; source and continuity changes are in afc2da1 and a2e4b5f.

Next: Unit 89 — audit selection-batch and inventory state semantics against visible status copy; source-only, no browser/device/CI.


DONE: Unit 89 — selection-batch and inventory status semantics.
Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Starting HEAD: 236ed4e3e5c79198072a280ee252c646ba0ecd4a

Changes:
- Accepted batches now announce the exact number of entries with grammatical singular/plural wording and explicitly identify the destination as a metadata-only inventory; the status says file contents were not read or uploaded.
- Rejected batches explicitly say no entries from the incoming selection were added and existing inventory is unchanged; rejection helper source guards forbid inventory mutation or rerendering.
- Checker now enforces accepted-count/content-boundary wording, rejection immutability, and clear order (empty inventory, reset picker, render empty state, then announce).
- Four regression methods added; focused suite now has 80 methods (static count only). README documents the lifecycle/status semantics.

Validation: static checker and tests NOT RUN. No browser, screen-reader, keyboard, device, CI/Actions, deployment or host validation. Issue #1 OPEN; seven criteria unchecked. Slice 1 only; no execution/runtime/provider/host choice.

Implementation commits: 4ccaa4f0a4661d221be5fc18aaf32a73b8422ce7; e23fa6b7d12502bba9080fa734f0048c41bab29a; 26cecd45dde7c1fc16e254dd1631802c180eceb2; 07f70585d3f9ce8ff149deb499eb6d9fae2e46ab.
Continuity documentation commit: 9a96460f129a3a20cd894db17a9e91c3f5faad40. Compare from starting HEAD 236ed4e3e5c79198072a280ee252c646ba0ecd4a: 5 commits ahead, 0 behind; 8 files changed (4 implementation and 4 continuity files).
Checkpoint pin commit: 7dbb3dc6ba2d060da03b656ca2edeeebe239b90f (subsequent verification compared 6 commits ahead, 0 behind; 8 files changed).

Next: Unit 90 — audit file-size limit feedback and batch rejection precedence; source-only, no browser/device/CI.


DONE: Unit 90 — size-limit feedback and rejection precedence.
Starting HEAD: 0bc7270b296a5112eea3f6aa67c76237bcb1ebd6
Precedence: count → extension → per-file → aggregate → mutation. Copy names 5-entry, 256 KiB/file and 1 MiB combined-inventory limits. Aggregate sums candidates; exact upper bounds remain inclusive. Rejected batches remain atomic. README/checker updated; six regressions (86 methods, static count).
NOT RUN: checker/tests/browser/device/CI/host. Issue #1 OPEN; seven criteria unchecked.
Implementation commits: 7c502671461baf96d84205cfa7f6418b0bdcae96; bd4023bdbd5993fd075942e147d6ee80bb8b953c; 75e19a76d6c7b836628e4d77897fa5ffba859c3e; c93ba817cb4c6944a21ac392884ae1e1be1f4d24.
Continuity docs commit: bc86d7491b01dede1f1255818ad0812fde936138; compare from starting HEAD: 6 ahead, 0 behind, 8 files changed. Commit 878b7c9545fdc66dff11944065c2aa8627e44ee7 was an empty no-op.
Unit 91 completion is recorded below.

Checkpoint pin commit: ead92d5f082e8cf94da637131c470e05abec6116; final comparison: 7 ahead, 0 behind, 8 files changed.


DONE: Unit 91 — combined-inventory count reporting across append/clear lifecycle.
Starting HEAD: 9df16c25458edb2d85a7daae1b6742c167d22da9
Changes: added shared grammatical entry-count formatting; accepted status reports batch additions separately from resulting combined-inventory count; empty, rejected and cancelled outcomes report unchanged count; clear explicitly reports zero remaining. Existing combined byte arithmetic, repeated-entry append semantics, rejection atomicity and validation order were preserved. README/checker updated; five regressions added (91 methods, static count only).
NOT RUN: static checker/tests/browser/keyboard/screen-reader/device/CI/host/deployment. Issue #1 OPEN; seven criteria unchecked. Slice 1 only.
Implementation commit: 6f6257be37f0c5699b1ad11f9c40dfd9de158266.
Checker/test precision correction: 5f3f6c74c87dd74f9886d528d64ad01d69484629 (guards the exact resulting selected.length value and successful status/reset order).
Compare from starting HEAD 9df16c25458edb2d85a7daae1b6742c167d22da9: 2 commits ahead, 0 behind; 8 files changed. All eight final file blobs were re-fetched from the branch; hashes are listed in the latest continuity pin.
Next: Unit 92 — audit remaining selection metadata/status edge cases and static-checker fidelity; source-only.


Unit 91 final pin: 576ca281fe553599ffad12d9ebff529ab5905ad5; three commits ahead, zero behind from its starting HEAD, with all eight changed-file blobs verified at that checkpoint.


DONE: Unit 92 — selection metadata/status edge cases and static-checker fidelity.
Starting HEAD: 576ca281fe553599ffad12d9ebff529ab5905ad5
- Removed a stale cancellation assertion that required the old “Existing inventory is unchanged” phrase; the live UI instead reports the exact unchanged count. The later exact-count and no-mutation guards remain authoritative.
- Moved selection-handler extraction before its first use in accepted-status assertions, eliminating a checker ordering defect.
- Added a checker guard that every populated row renders the selected File's exact byte size alongside its safely rendered filename.
- Added one regression for a row that substitutes a constant size. Focused suite now has 92 methods (static count only).
NOT RUN: checker/tests/browser/keyboard/screen-reader/device/CI/host/deployment. Issue #1 OPEN; seven criteria unchecked. Slice 1 only.
Implementation commit: a2f38a8a9978842a9d51bd020e5ad049c045bdc5.
Next: Unit 93 — audit empty-selection no-op and repeated-selection lifecycle invariants; source-only.


Unit 92 final pin (starting HEAD 576ca281fe553599ffad12d9ebff529ab5905ad5): three commits ahead, zero behind; six files changed. Refetched final non-checkpoint blobs:
- scripts/check_mobile_prototype.py — 71419c20d3f988cbe3a7cd2679cf2059aa55ea4e
- scripts/test_check_mobile_prototype.py — 721c96c8a4e39f28cd5393fac879ab8ef003dc4b
- AI_COLLAB/START_HERE_AI.md — 5b800d151181c8eb4d4454be8e747dd1a6019f6a
- AI_COLLAB/NEXT_TASK.md — 70ca5d647948ec5dfe6171f2b74678554310c199
- AI_COLLAB/INBOX_chatgpt.md — fc5883cf020d049c056b673bc7232acdf41c38e8
The mobile runner HTML and README are unchanged from the Unit 91 verified blobs. CHECKPOINT.md is re-fetched after this final pin commit.
