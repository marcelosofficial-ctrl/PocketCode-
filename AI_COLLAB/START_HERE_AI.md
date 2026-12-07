# START HERE (AI chats): PocketCode
Updated 2026-12-07; through Unit 116; next 117.

## Rules
0. Refresh queue; stale blockers are not evidence.
1. GitHub connector only; no coding workspace/handoff or other-chat messages.
2. One unit per continue; max 6 commits/25 calls.
3. No preliminary checkpoint; finish with DONE, SHAs and next step.
4. CI claims need run IDs; label VERIFIED/INFERRED/UNKNOWN/NOT RUN.
5. Ignore empty sources/ and .codex/.chatgpt-projects; retry once, then Contents API; verify branch.
6. No locks/threading; leave PR #2/#3/#4 untouched; files under 1,500 words; no secrets.
7. Finish first unfinished unit.

## APPROVED QUEUE
1. [DONE] Grant-model tests: envelope identity, transition replay/order and outbox idempotence, event preservation and unknown-identity rejection. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head run 47030621343 (#82) verified SHA 018be711580cbdaafd7d340a8b020fa86288014e, Python 3.12.16, 284/284 tests; both jobs passed and mirror skipped. Later docs-only commits are not covered.

## BACKLOG (the project continues here when the list above is all DONE)
1–72. [DONE] Historical research and evidence: backend/runtime comparisons, error fixtures, host/security and $0 gates, manifest/receipt/report provenance, D-INT-01..05 decisions/contracts/tests, T1–T9, T7 publication and T8 golden-byte audits. No runtime/provider/host choice inferred. Detailed records remain in NEXT_TASK.md, INDEX.md and indexed issue-1 documents.

73–84. [DONE] Slice 1 intake planning, repository/workflow audit, owner-approved preview implementation, validation and accessibility foundations; no runtime or host choice.
85. [DONE] Session disclosure, header/picker/file-name wrapping and small-screen rows; six regressions (67 total), NOT RUN. Commits 1bd1870, a22ab03, e406a63.
86. [DONE] Corrected attachment/type-validation copy, repaired a stale handoff mutation, and added two semantic-copy regressions (69 total); NOT RUN. Unit commits recorded in CHECKPOINT.md.
87. [DONE] Safe filename rendering: untrusted names remain text, invisible controls/bidi formatting are escaped for display, direction is isolated, original filename remains the extension-validation input; four regression tests added (73 total), NOT RUN.
88. [DONE] Inventory clarity: exact labelled byte counts, no filename ellipsis, preserve valid Unicode code points; three regressions (76 methods), NOT RUN.
89. [DONE] Selection/inventory status now reports exact accepted counts, zero rejected additions and the metadata-only content boundary; checker guards rejection/clear ordering and four regressions added (80 methods), NOT RUN.
90. [DONE] Enforced deterministic rejection precedence and accurate combined/per-file limits; six regressions (86 methods), NOT RUN.
91. [DONE] Corrected accepted-delta versus resulting-inventory and unchanged-count feedback across empty/rejected/cancelled/clear paths; five regressions (91 methods), NOT RUN.
92. [DONE] Repaired checker fidelity and exact per-entry File.size rendering; 92 methods, NOT RUN.
93. [DONE] Empty picker changes are no-ops; explicit reselection appends duplicates; four regressions (96 methods), NOT RUN.
94. [DONE] Audited picker reset/reselection lifecycle across accepted, rejected, empty, cancelled and cleared paths; four regressions (100 methods), NOT RUN.
95. [DONE] Preserved keyboard focus continuity and Clear-to-picker focus ordering; six regressions (106 methods), NOT RUN.
96. [DONE] Unified polite task-status feedback while keeping copy feedback separate and inventory non-live; five regressions (111 methods), NOT RUN.
97. [DONE] Preserved named list semantics, atomic empty/populated rendering, exact filename/size order and derived Clear state; six regressions (117 methods), NOT RUN.
98. [DONE] Clear availability and count feedback derive only from committed inventory; six regressions (123 methods), NOT RUN.
99. [DONE] Resolved accessible IDREFs/labels and retained visible Clear name/native disabled state; six regressions (129 methods), NOT RUN.
100. [DONE] Audited sample accessible name/readonly, visible Copy/Select names and isolated polite copy-status feedback; ten regressions (139 methods), NOT RUN.
101. [DONE] Fixed stale async clipboard completions with a shared action sequence; eleven regressions (150 methods), NOT RUN.
102. [DONE] Added fixed-generic-sample provenance checker: clipboard payload is sample.value only; Copy/Select cannot read task/file state or submit; nine regressions (159 methods), NOT RUN. Source commit 9ad81ee; continuity fix 947874c.
103. [DONE] Repaired checker regex and guarded global/direct/alias sample mutation; three added regressions (162 combined methods), NOT RUN. Commits 70f70d9, c440bad and e34d145.
104. [DONE] Draft/counter isolation: input handler calls only updateSourceCount; the updater reads editor.value.length (UTF-16 code units) and writes only sourceCount. Added ten mutation regressions for inventory/sample/picker/status leakage, wrong counter target/length, editor replacement, and direct/alias draft reads. Combined static method count: 172. Checker/tests/browser/device/CI NOT RUN; HTML unchanged. Commits 8f304d1 and 09abfaa.
105. [DONE] File-picker/inventory provenance: selection, rendering, rejection, cancellation and Clear are barred from draft/generic-sample references (including editor/sample aliases and direct DOM lookups); file objects are limited to name/size metadata; content APIs and MIME metadata are rejected. Ten mutation regressions added. Main suite 170 methods + 12 handoff = 182 by static count only. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN; HTML unchanged. Source commits 95ecc4d, bf899c3 and 179dd4d.
106. [DONE] Inventory state authority: only validated explicit picker selection may append the candidate snapshot and Clear may empty the page-session array; renderer/rejection/cancel are read-only. Checker rejects other mutator calls, indexed/length writes, reassignment, retained aliases and external escapes (global state, Object/Reflect mutation, unknown function arguments/returns). Fifteen mutation regressions added; main suite 185 + 12 handoff = 197 by static count only. Checker/tests/browser/device/CI NOT RUN; HTML unchanged. Commits 28bcf62 and 5fabd60.
107. [DONE] Status/inventory projection provenance: renderer may project only committed selected entries; count sources are restricted to selected.length for current inventory and additions.length for accepted batch delta. Rejection/cancel preserve and report committed count; accepted feedback follows commit/render; Clear feedback follows empty render. Nine mutation regressions added (194 main + 12 handoff = 206 methods by static count only). Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN; HTML unchanged. Commits recorded in CHECKPOINT.md.
108. [DONE] Cross-handler picker lifecycle: exactly one change/cancel listener; one reset per empty, accepted, rejected, cancelled and cleared outcome; accepted feedback precedes reset; 8 mutation regressions added. Main 202 + handoff 12 = 214 methods by static count only. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN; HTML unchanged. Commits f9a430f and 897f0ab.
109. [DONE] Empty Clear is a no-op; populated Clear empties and reports zero. Six regressions; validation NOT RUN. Commits efaec43, 925e6c4, 2c7d7b6.
110. [DONE] Rejection reports zero additions and committed count via one replacement; all validation failures share helper. Five regressions; validation NOT RUN. Commits 261c43e, 9a6d240.
111. [DONE] Cancellation preserves inventory/focus and replaces exact-count status; two regressions; validation NOT RUN. Commit 57dcf9e.
112. [DONE] Empty picker change replaces status once, preserves inventory and skips render; two regressions; validation NOT RUN. Commit 9123bbe.
113. [DONE] Accepted status requires one exact replacement after commit/render and before reset; three mutation regressions reject append, duplicate and pre-commit success. Main 220 + handoff 12 = 232 methods (static count only); validation NOT RUN; HTML unchanged. Commits 5b54d55, f1d2758.
114. [DONE] Page-wide checker requires all five chooser outcomes to replace shared task status; three regressions reject cancellation/Clear appends and duplicate Clear feedback. Main 223 + handoff 12 = 235 methods (static count); validation NOT RUN; HTML unchanged. Commit 0fdedd7.
115. [DONE] Task status must be one exposed polite/atomic role=status region with truthful initial text; Clear resets, restores picker focus once, renders, then announces. Seven mutation regressions; main 230 + handoff 12 = 242 methods (static count); validation NOT RUN; HTML unchanged. Commits f01acd4, e34e9b0.
116. [DONE] Checker isolates chooser task status from copy/select actions and copy-status from picker/clear actions; rejects direct task-status access and chooser-state reads in sample handlers; enforces distinct status bindings and truthful initial copy guidance. Seven regressions; 237+12=249 methods (static count); validation NOT RUN; HTML unchanged. Commits 03843ae, bdc2175.
117. [NEXT] Audit focus arbitration when asynchronous clipboard fallback overlaps chooser interactions; ensure stale fallback cannot steal focus from the picker.
