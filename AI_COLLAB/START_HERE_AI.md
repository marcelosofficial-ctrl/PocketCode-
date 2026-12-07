# START HERE (AI chats): PocketCode
Updated 2026-12-07; through Unit 143; next 144.

## Rules
0. Refresh queue; stale blockers are not evidence.
1. GitHub connector only; no coding workspace/handoff or other-chat messages.
2. One unit per continue; max 6 commits/25 calls.
3. No preliminary checkpoint; finish with DONE, SHAs and next step.
4. CI claims need run IDs; label VERIFIED/INFERRED/UNKNOWN/NOT RUN.
5. Ignore empty sources/ and .codex/.chatgpt-projects; retry once, then Contents API; verify branch.
6. No locks/threading; leave PR #2/#3/#4 untouched; files under 1,500 words; no secrets.
7. Finish first unfinished unit; owner-open decisions remain gates, not permission to guess.

## APPROVED QUEUE
1. [DONE] Grant-model tests: envelope identity, transition replay/order and outbox idempotence, event preservation and unknown-identity rejection. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head run 47030621343 (#82) verified SHA 018be711580cbdaafd7d340a8b020fa86288014e, Python 3.12.16, 284/284 tests; both jobs passed and mirror skipped. Later docs-only commits are not covered.

## BACKLOG (the project continues here when the list above is all DONE)
1–72. [DONE] Historical research, security/$0, provenance, D-INT and T1–T9; see INDEX and Issue #1.

73–84. [DONE] Slice 1 planning, preview implementation, validation and accessibility foundations.
85–100. [DONE] Preview disclosure, inventory, safe rendering, metadata, picker/status/accessibility.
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
117. [DONE] Shared focus token invalidated by picker activation/change/cancel and Clear; stale clipboard fallback cannot focus the sample. Five regressions; validation NOT RUN.
118. [DONE] Copy may focus/select only in its guarded failure fallback; explicit Select focuses/selects exactly once after invalidating pending work. Four regressions; validation NOT RUN.
119. [DONE] Keyboard Space/Enter activation invalidates pending clipboard fallback before native picker default action; pointer/label activation retains input-click invalidation. Two mutation regressions; checker/tests/browser/keyboard/device/CI NOT RUN. HTML changed.
120. [DONE] Document-capture pointerdown and focusin invalidation supersede pending clipboard fallback on any pointer interaction or focus change, not only picker actions. Four mutation regressions guard missing/duplicate listeners. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN; HTML changed.
121. [DONE] WP-00 source-grounded readiness review: nine identity, policy, provider, durability, time, artifact, publication, retention and authentication findings. No tests/CI/integration or external review consensus. Review: CHATGPT_WP00_IMPLEMENTATION_READINESS_REVIEW_20261207.md.
122. [DONE] WP-01 ChatGPT D-01..D-04 packet delta audit. All four remain OPEN; clarified CASE-04 timeout wording, D-03 case/output matrix gap, D-04 tenant/authentication/sequence boundary and distinct D-INT/OD namespaces. No owner decisions, schema freeze, tests or implementation. Audit: CHATGPT_WP01_D01_D04_DECISION_PACKET_DELTA_AUDIT_20261207.md.
123. [DONE] WP-02 pure contract/reducer test inventory; source-pinned suites and validation gaps. No source/test edits or runs. Audit: CHATGPT_WP02_PURE_CONTRACT_REDUCER_TEST_INVENTORY_20261207.md.
124. [DONE] WP-03 policy-at-dispatch audit; fake dispatch has no required/applied revision binding; D-05 BLOCKED. Audit: CHATGPT_WP03_POLICY_AT_DISPATCH_AUDIT_20261207.md.
125. [DONE] WP-04 D-06/DR-01..12 audit. Fake outbox and pure reconciliation helper cover model branches only; no tenant-scoped persistence, process restart/concurrency or provider proof. D-06 proposed/owner review required; WP-04 BLOCKED. Timestamp-gap packet is stale: active source/tests reject missing/invalid reconciliation times. Audit: CHATGPT_WP04_DURABLE_RESERVATION_RECOVERY_AUDIT_20261207.md.
126. [DONE] WP-05 trusted evidence/report-history audit: producer identity is caller-supplied, tenant scope absent and report history is in-memory only. D-04/D-08 OPEN; WP-05 BLOCKED. Audit: CHATGPT_WP05_TRUSTED_EVIDENCE_REPORT_HISTORY_AUDIT_20261207.md.
127. [DONE] WP-06 D-03/D-07 AR-01..14 source audit; in-memory release only, no trusted tenant/auth, durable read-back or safe HTTP delivery. D-03/D-07/D-INT-05 OPEN; WP-06 BLOCKED. Audit: CHATGPT_WP06_ARTIFACT_PUBLICATION_RELEASE_AUDIT_20261207.md.
128. [DONE] WP-07 device/canonical readiness audit; LOOP/CASE mapped, no host/device acceptance. WP-07 BLOCKED. Audit: CHATGPT_WP07_DEVICE_ACCEPTANCE_READINESS_AUDIT_20261207.md.
129. [DONE] WP-08 PC-EXT-02/04/08/09 source audit; RES/TDN designs only, no host/provider evidence. WP-08 BLOCKED. Audit: CHATGPT_WP08_RESOURCE_CONTAINMENT_TEARDOWN_AUDIT_20261207.md.
130–144. [DONE] WP-09 audits and G2 reviews; Units 137–144 add eight helper-test candidates. Unit 144: project_verdict sequence-validator coverage across three observation types; tests NOT RUN. Audit: CHATGPT_G2_VERDICT_PROJECTION_SEQUENCE_AUDIT_20261207.md. WP-09 BLOCKED; G2 unauthorized. Next Unit 145: exact-head inventory.
