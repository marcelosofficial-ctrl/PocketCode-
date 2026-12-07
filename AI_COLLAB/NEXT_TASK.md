# NEXT TASK — PocketCode

Updated 2026-12-07 after Unit 160. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Current state

Units 90–159 are DONE; see START_HERE_AI.md and CHECKPOINT.md. Units 121–132 audited WP-00–WP-09; all execution-host, trust, durability and device gates remain blocked by owner decisions/evidence. Unit 133 prepared the WP-09 profile decision packet; no execution profile or hostile-code boundary was selected. Units 134–158 refreshed exact-head G2 helper coverage. U135–143 established the refined test-delta matrix and scalar/helper gaps; U144–152 audited sequence, journal, coordinator, receipt, dispatch and outbox guards; U153–155 identified malformed JSON shape crashes in report/verdict/rebuild projections. Unit 156 audited `EventJournal.receipt_snapshot`: both effect and attempt IDs must be nonblank strings; no direct malformed-identity regression was identified. M156-01 proposes invalid identity vectors, exact ValueError and unchanged journal state. Unit 157 audited publish_report: supplied keys must be nonblank strings; None opts out; exact scoped replay returns the original attempt. M157-01 proposes missing non-string/empty-key tests; owner-gated. No edits or runs; M135–159 remain owner-gated. WP-09 BLOCKED; Issue #1 OPEN. Unit 159 audited RequestManifest.public_view(): fresh output containers and metadata-only fields are explicit, but no direct call exists in the three inspected focused suites. M159-01 proposes shape/order, metadata-only, detached-mutation and empty-input tests; no edits or runs. Unit 160 audited ReleaseGrantContractModel.seed_head(): identity validation follows tuple-key membership, so unhashable effect/attempt values can raise TypeError before the existing invalid-head ValueError. M160-01 proposes malformed identity/no-mutation tests; no edits or runs. Next Unit 161: continue exact-head inventory without duplicating M135–M160.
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

