# START HERE (AI chats): PocketCode
Updated 2026-12-06; through Unit 103; next 104.

## Rules
0. Refresh queue; stale blockers are not evidence.
1. GitHub connector only; no coding workspace/handoff or other-chat messages.
2. One unit per continue; max 6 commits/25 calls.
3. No preliminary checkpoint; finish with DONE, SHAs and next step.
4. CI claims need run IDs; label VERIFIED/INFERRED/UNKNOWN/NOT RUN.
5. Ignore empty sources/ and .codex/.chatgpt-projects; retry once, then Contents API; verify branch.
6. No locks/threading; leave PR #2/#3/#4 untouched; files under 1,500 words; no secrets.
7. Finish first unfinished unit.

## APPROVED QUEUE (first unfinished unit; then first BACKLOG item)
1. [DONE] Grant-model tests: envelope identity, transition replay/order and outbox idempotence, event preservation and unknown-identity rejection. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head run 47030621343 (#82) verified SHA 018be711580cbdaafd7d340a8b020fa86288014e, Python 3.12.16, 284/284 tests; both jobs passed and mirror skipped. Later docs-only commits are not covered.

## BACKLOG (the project continues here when the list above is all DONE)
1–72. [DONE] Historical research and evidence: backend/runtime comparisons, error fixtures, host/security and $0 gates, manifest/receipt/report provenance, D-INT-01..05 decisions/contracts/tests, T1–T9, T7 publication and T8 golden-byte audits. No runtime/provider/host choice inferred. Detailed records remain in NEXT_TASK.md, INDEX.md and indexed issue-1 documents.

73. [DONE] Planned intake; no runtime/host choice.
74. [DONE] Verified files/workflows; no Actions/deployment.
75. [DONE] Owner-approved Slice 1 intake: editable draft, metadata inventory, disabled Run and generic handoff; no execution.
76. [DONE] Corrected filename-only extension checks and file identity semantics; four regressions, NOT RUN.
77. [DONE] Atomic selection/rejection, repeats, clear and inclusive limits; seven regressions, NOT RUN.
78. [DONE] Accessibility, keyboard flow, live feedback and responsive layout; four regressions, NOT RUN.
79. [DONE] Checker fixture fidelity, static source guards and mutation coverage; eight regressions, NOT RUN.
80. [DONE] Cancellation, zero-byte files, UTF-16 limit and clipboard fallback; five regressions, NOT RUN.
81. [DONE] Single-channel polite status feedback and code-unit wording; seven regressions, NOT RUN.
82. [DONE] Editor/picker labels, help associations, chooser-filter distinction and focus; seven regressions, NOT RUN.
83. [DONE] Starter/file boundaries and generic handoff clarified; five regressions, NOT RUN.
84. [DONE] Session lifecycle and selection transitions audited; five regressions, NOT RUN.
85. [DONE] Session disclosure, header/picker/file-name wrapping and small-screen rows; six regressions (67 total), NOT RUN. Commits 1bd1870, a22ab03, e406a63.
86. [DONE] Corrected attachment/type-validation copy, repaired a stale handoff mutation, and added two semantic-copy regressions (69 total); NOT RUN. Unit commits recorded in CHECKPOINT.md.
87. [DONE] Safe filename rendering: untrusted names remain text, invisible controls/bidi formatting are escaped for display, direction is isolated, original filename remains the extension-validation input; four regression tests added (73 total), NOT RUN.
88. [DONE] Inventory clarity: exact labelled byte counts, no filename ellipsis, preserve valid Unicode code points; three regressions (76 methods), NOT RUN.
89. [DONE] Selection/inventory status now reports exact accepted counts, zero rejected additions and the metadata-only content boundary; checker guards rejection/clear ordering and four regressions added (80 methods), NOT RUN.
90. [DONE] Deterministic rejection precedence (combined count → incoming extension → incoming per-file size → combined-inventory aggregate) and accurate 5-entry/256 KiB/1 MiB messages; six regressions (86 methods), NOT RUN.
91. [DONE] Audited append/repeat/empty/cancel/reject/clear status arithmetic. Accepted status separates batch additions from resulting inventory count; empty/rejected/cancelled outcomes report unchanged count; clear reports zero remaining. Five regressions added (91 methods, static count only); NOT RUN.
92. [DONE] Corrected checker fidelity: removed stale cancellation-copy assertion that contradicted exact-count feedback; initialized selection-handler source before delta assertions; retained exact cancellation count/no-mutation guards; added exact per-entry File.size rendering guard and regression (92 methods, static count only); NOT RUN.
93. [DONE] Empty change events now report the exact unchanged count, reset the picker and return before inventory mutation/rendering; checker guards no-op ordering and append-with-duplicates semantics. Repaired stale empty/cancel mutation tests and added four regressions (96 methods, static count only); NOT RUN.
94. [DONE] Audited picker reset/reselection and empty-selection transitions: accepted, rejected, empty, cancelled and cleared paths reset the chooser in their defined order; cancellation resets before feedback without inventory mutation; four lifecycle mutation regressions (100 methods, static count only); NOT RUN.
95. [DONE] Audited keyboard focus continuity: selection/rejection/cancellation handlers do not force focus changes; Clear empties, resets, focuses the enabled picker exactly once, then rerenders/disables Clear. Checker rejects focus-stealing handlers and any tabindex/autofocus override; six mutation regressions (106 methods, static count only); NOT RUN. Native chooser focus restoration still needs browser/device validation.
96. [DONE] Audited selection live-region semantics and focus continuity: one polite/atomic task-status channel handles chooser outcomes, copy feedback remains separate, the named inventory list is not live, and accepted feedback follows the committed/rendered inventory. Five mutation regressions added (111 methods by static count); NOT RUN. Native screen-reader/browser behavior remains unverified.
97. [DONE] Audited dynamic inventory list semantics across initial/empty/populated/cleared rendering. The named list is rebuilt atomically, its empty placeholder and each populated row remain exposed list items, filename and exact size stay in reading order, and Clear disabled state derives from the resulting inventory. Six mutation regressions added (117 methods by static count); NOT RUN. Browser/screen-reader behavior remains unverified.
98. [DONE] Audited Clear availability as a single projection of committed inventory, plus exact accepted/unchanged counts across append, repeat, reject, cancel, empty and clear transitions. Six mutation regressions added (123 methods by static count); NOT RUN. No direct Clear-state writes outside the shared renderer.
99. [DONE] Audited accessible control relationships and state descriptions for editor, picker, inventory and Clear. Static checker now resolves every aria-labelledby/aria-describedby IDREF and rejects missing, empty, hidden or responsively hidden targets; associated labels must retain visible names; Clear retains its visible name and native disabled state rather than aria-disabled. Six mutation regressions added (129 test methods by static count only). Checker/tests NOT RUN; browser/keyboard/screen-reader/device/CI NOT RUN. Source HTML unchanged.
100. [DONE] Audited the sample handoff's accessible name and native read-only state, visible copy/select button names, and separate polite/atomic copy-status channel. Checker guards clipboard success only after awaited write, truthful failure/manual-selection fallback, and all three copy/select outcomes staying out of task status. Ten mutation regressions added (139 test methods by static count only). Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN; HTML unchanged.
101. [DONE] Audited repeated copy/select actions and fixed stale asynchronous clipboard completions. Each copy starts a shared monotonic action sequence and announces a pending state before clipboard work; success/failure results are ignored if a newer action superseded them. Select invalidates pending copy work before focus/selection, so stale failures cannot steal focus or overwrite newer status. Eleven mutation regressions added (150 test methods by static count). Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN.
102. [DONE] Audited sample handoff provenance and immutability. Added a dedicated static checker and nine mutation regressions: exact fixed generic textarea literal, copy payload restricted to sample.value, Copy/Select isolated from editor/file inventory/task state, no sample mutation or submission side effects. Test methods: 159 by static count only. Checker/tests/browser/device/CI NOT RUN; sample HTML unchanged. Implementation: 9ad81ee668e563d7bb94ce8e36c2d3e6395d4bd0; continuity line-break correction: 947874c616a7364fedab0d79189294706d6be48f.
103. [DONE] Repaired the Unit 102 checker’s malformed quoted regex, then hardened global sample immutability checks for direct DOM lookup and both action handlers. Added three mutation regressions for direct lookup assignment, Select-side sample mutation and local-alias mutation. Total test methods: 162 by static count only. Checker/tests/browser/device/CI NOT RUN. HTML unchanged. Source/test commits: 70f70d997ad60406e6b7b8f3cfc5835a31afbfaa, c440bad0e221dcf361248511b5076ad57161c7b6, e34d1454b29b4e980df5d9061fd48f8db82790da.
104. [NEXT] Audit draft editor and source-counter provenance/session lifecycle: edits must affect only the draft/counter, never sample handoff or selected-file inventory; retain the 65,536 UTF-16 code-unit boundary. Source-only; no browser/device/CI.
