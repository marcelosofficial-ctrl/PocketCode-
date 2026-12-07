# NEXT TASK — PocketCode

Updated 2026-12-07 after Unit 145. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Current state

Units 90–145 are DONE; see START_HERE_AI.md and CHECKPOINT.md. Units 121–129 audited WP-00 through WP-08; Units 130–132 audited WP-09 browser boundary, private protocol and trust scope. Unit 133 prepared CHATGPT_WP09_FIRST_EXECUTABLE_PROFILE_OWNER_DECISION_PACKET_20261207.md. Options A (fixed task), B (user-submitted convenience) and D (defer) remain unselected; C (hostile-code execution) is a distinct future capability requiring external OS/VM evidence. No runtime/origin/host/storage choice, execution, tests or browser/device action. WP-08/WP-09 BLOCKED / NOT IMPLEMENTED / NOT RUN. Unit 134 refreshed G2 source/test pins. Unit 135 prepared CHATGPT_G2_PURE_HELPER_TEST_DELTA_MATRIX_20261207.md: settled scalar cases are proposed, duplicate coverage is excluded, and report-flag, duration, manifest-schema and expiry choices remain OPEN. No source/test edits or runs; G2 implementation remains unauthorized. Unit 136 exact-branch review: CHATGPT_G2_M135_MATRIX_EXACT_CASE_REVIEW_20261207.md. Duplicate cases removed; refined matrix is authoritative. No source/test edits or runs. Unit 137 added CHATGPT_G2_DIRECT_VERDICT_HELPER_SCALAR_AUDIT_20261207.md: direct classify_verdict lacks explicit float/string exit-code and non-string status tests; three current-behavior cases proposed. No source/test edits or runs. Unit 138 added CHATGPT_G2_REPORT_FILE_LIST_CAP_AUDIT_20261207.md: MAX_FILES=50 and the 51st-entry omission marker lack a direct test; one boundary case proposed. No edits/runs. Unit 139 added CHATGPT_G2_DIRECT_RELEASE_AUTHORIZATION_SCALAR_AUDIT_20261207.md: direct release_artifact non-boolean authorization flags and malformed timestamps lack scalar tests. No edits/runs. Unit 140 added CHATGPT_G2_RELEASE_GRANT_PROGRESS_SCALAR_AUDIT_20261207.md: direct record_progress rejects bool/non-integer progress values, but focused tests only cover boolean timestamp; one narrow scalar candidate. No edits/runs. Unit 141 added CHATGPT_G2_RELEASE_GRANT_LOOKUP_IDENTITY_AUDIT_20261207.md: `get_release_grant` rejects blank/non-string request, principal and tenant identity fields, but focused tests lack direct invalid-identity vectors. M141-01 is a narrow current-behavior candidate. No edits/runs. Unit 142 added CHATGPT_G2_OUTBOX_NEW_ATTEMPT_AUTHORIZATION_AUDIT_20261207.md: FakeOutboxStore.reserve requires literal True for a new attempt after terminal state; truthy non-boolean coverage is absent. M142-01 proposes a rejection/state/sequence regression. No edits/runs. Unit 143 added CHATGPT_G2_REQUEST_MANIFEST_REPORT_FIELDS_AUDIT_20261207.md: public report_fields delegates to build_request_manifest and returns the sole request_manifest_sha256 field; focused tests do not directly cover the wrapper. M143-01 proposes mapping-shape, privacy and error-propagation tests. No edits/runs. Unit 144 added CHATGPT_G2_VERDICT_PROJECTION_SEQUENCE_AUDIT_20261207.md: project_verdict's positive-integer/non-boolean sequence guard lacks focused invalid-value vectors across lifecycle, exit and program-failure observations. M144-01 proposes zero/negative/float/string cases plus boolean exit/failure cases. No source/test edits or runs. Unit 145 added CHATGPT_G2_EVENT_JOURNAL_REQUIRE_FENCE_TYPE_AUDIT_20261207.md: EventJournal.append requires literal bool for require_fence before mutation; focused tests cover True/False paths but not non-boolean rejection. M145-01 proposes truthy/falsey non-bool values, exact ValueError and unchanged journal state. No source/test edits or runs. Next Unit 146: continue exact-head helper inventory.

## Slice 1/ — approved scope and behavior

The owner approved bounded source/test changes for a dependency-free, static, phone-first task-intake preview. It provides:
- Editable Python draft with illustrative starter text only; 65,536 UTF-16 code-unit limit.
- Explicit user-selected `.txt`/`.csv` filename-extension checks only; MIME labels and file contents are not inspected or read.
- Metadata-only inventory of filename and exact byte size; selected files are not attached to source or available to Python.
- Combined limits: five entries, 256 KiB per file and 1 MiB total. Re-selecting intentionally adds another entry.
- Named semantic list with a visible heading; empty placeholder and populated rows are list items. The list itself is not a live region. One polite/atomic task-status region announces chooser outcomes; copy feedback uses a separate polite/atomic region.
- Permanently disabled Run and fixed generic selectable/copyable example handoff unrelated to current draft.
- Source and selected-file metadata exist in page memory only; reload/leave discards them.

No Python execution, file-content reads, upload, network, persistence, fake IDs/results/artifacts, runtime/provider/framework/API/storage/transport/host choice, deployment, Actions run, spend or device action is part of Slice 1. Later slices require separate owner decisions.

## Historical architecture and evidence (Units 53–72)

T7/T8 source and evidence reconciliation is recorded in INDEX and historical checkpoints. D-INT-04 remains open; T7 BLOCKED; T8 bytes NOT CAPTURED and golden acceptance BLOCKED. No runtime/host choice inferred.

## Durable gates and safety boundaries

- Issue #1 OPEN: “MVP gate: prove a safe Python run-and-inspect workflow”; all seven acceptance criteria unchecked. This preview does not establish an executable PocketCode host/runtime adapter.
- $0 only. No paid accounts, trials, billing, provider workloads, public execution endpoint or spend.
- Preserve the Pyodios artifact; do not rerun. Native comparator and actual PocketCode host remain unestablished.
- D-INT-04 OPEN; T7 BLOCKED; T8 rendered bytes NOT CAPTURED/golden acceptance BLOCKED.
- Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13 exactly. PR #2/#3/#4 remain untouched.
- Static source assertions are not browser, runtime, accessibility or security proof. No CI/test/device/host/deployment/security-proof claim without exact evidence.

## Recent Slice 1 audits (Units 97–108)

- 97–100: semantic inventory list, Clear projection, accessible names, generic handoff/copy-status separation.
- 101–103: stale async clipboard completion protection and fixed-sample provenance; checker regex repair and alias/global mutation guards.
- 104–105: draft/counter isolation and filename/size-only picker metadata boundaries; no file content/MIME reads.
- 106–107: selected array is sole inventory authority; renderer/counts derive from committed state; only validated selection and Clear mutate.
- 108: one picker change and cancel listener; exactly one reset for each terminal outcome (empty, accepted, rejected, cancelled, cleared); accepted feedback precedes reset. Eight mutation regressions; 202 main + 12 handoff = 214 methods by static count only. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN; HTML unchanged. Source/test commits f9a430f and 897f0ab.
- 109: Clear snapshots whether committed inventory is empty. Empty Clear reports no entries cleared and skips mutation/rerender; populated Clear empties, resets/focuses picker, rerenders and reports zero remaining. Six regressions; 208 main + 12 handoff = 220 methods by static count only. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN. HTML changed. Commits efaec43, 925e6c4 and checker-scope fix 2c7d7b6.
- 110: rejection feedback is now guarded as one replacement status update, explicit zero additions, and exact committed selected.length; all four validation failures must use the shared helper. Five mutation regressions; main 213 + handoff 12 = 225 static methods. A stale fixture was corrected. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN; HTML unchanged. Commits 261c43e7d73048ec1e42cc11075b3891da5230d4 and 9a6d240c8bbaf345d0d0ab13105b68e57d0c5abb.
- Unit 111: cancellation exact-count replacement/no-op, two regressions; 227 static methods. Validation NOT RUN; HTML unchanged. Commit `57dcf9effbebfd3faecec3f5f81e12caf3b72996`.
- Unit 112: empty change requires exactly one replacing status write; no append/duplicate, mutation or rerender; reset then return. Two regressions; 217 main + 12 handoff = 229 static methods. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN; HTML unchanged. Commit `9123bbe4a9c584eefb1bd101afc7d81f200d69c0`.
- Unit 113: accepted status is one exact replacement after commit/render and before reset; three regressions reject append, duplicate and pre-commit success. Main 220 + handoff 12 = 232 methods by static count; validation NOT RUN; HTML unchanged. Commits `5b54d559033111bbebe125dde101bb215e67f772` and `f1d2758e7c303ea599ad4e7ce4d2d3c7db8b6c0d` (mutation-fixture assertion alignment).
- Unit 114: page-wide replacement-only task status across empty, accepted, rejected, cancelled and Clear outcomes; three regressions.
- Unit 115: task status is explicitly role=status/polite/atomic, exposed and initialized truthfully; Clear focus/reset/render/announce order is enforced. Seven regressions; main 230 + handoff 12 = 242 static methods. Validation NOT RUN; HTML unchanged. Commits f01acd48e99438e62e4596faa77fce9730a4f992 and e34e9b0fe985f081bc96f2fbbfc258aed0cc1bc4. Unit 116 DONE: isolated copy/select and chooser status channels and their state references; seven regressions. Commits 03843ae and bdc2175. Next Unit 117: audit focus arbitration when asynchronous clipboard fallback overlaps chooser interactions; prevent stale fallback from stealing picker focus.

