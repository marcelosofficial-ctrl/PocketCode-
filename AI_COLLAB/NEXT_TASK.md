# NEXT TASK — PocketCode

Updated 2026-12-08 after Unit 172. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Current state

Units 90–172 are DONE; see START_HERE_AI.md and CHECKPOINT.md. Units 121–132 audited WP-00–WP-09; execution-host, trust, durability and device gates remain blocked by owner decisions/evidence. Unit 133 prepared the WP-09 profile decision packet; no execution profile or hostile-code boundary was selected. Units 134–166 refreshed exact-head G2 helper coverage. U135–143 established the test-delta matrix and scalar/helper gaps; U144–152 audited sequence, journal, coordinator, receipt, dispatch and outbox guards; U153–155 identified malformed JSON projection/rebuild gaps. U156 audited receipt-snapshot identity; U157 publication idempotency keys; U158 journal-drift receipt replay; U159 manifest public-view coverage; U160 seed-head identity ordering; U161 consumer identity guard; U162 release_artifact operation allowlist; U163 build_request_manifest bytearray input snapshot semantics; U164 format_report check-list input-shape and 100-entry boundary coverage; U165 release-grant public-view snapshot coverage. U165 confirmed direct get_release_grant latest-state coverage and proposed retained release-grant/event tuple snapshot assertions (M165-01). U166 audits EventJournal events/conflicts tuple views and proposes a separate retained-view snapshot regression (M166-01). U167 audited FakeOutboxStore.records: the property returns a fresh tuple of frozen OutboxRecord values; tests only check collection length and do not retain prior views across state replacement. M167-01 proposes a narrow pending→leased→dispatching retained-view regression. U168 audited `ReleaseGrantContractModel.advance_receipt_head()`: source guards six identity fields and positive non-bool revision before lookup, then checks CAS, new successor identity and nonnegative non-bool artifact length. Focused tests cover valid successor/CAS behavior but no malformed-input matrix. M168-01 proposes direct guard/no-mutation tests; no edits/runs. U169 audited FakeOutboxStore.acknowledge(): unlike _require_current_lease(), it omits the negative-time guard and dereferences the lease token before type validation. A negative now can be recorded as acknowledged_at with a current positive-expiry lease; malformed token can raise AttributeError. M169-01 proposes fail-closed/no-mutation regressions; owner-gated, not implemented. U170 audited ResultReceiptStore.complete_release_transfer(): the existing fullmatch SHA-256 guard lacks direct malformed type/shape and no-mutation assertions; M170-01 proposes focused regressions without changing the guard. M135–M171 proposals remain owner-gated; WP-09 BLOCKED; Issue #1 OPEN. U171 audited ResultReceiptStore.stage_artifact() optional reported_sha256 validation: malformed non-None type/shape raises before artifact-map mutation; None remains allowed and well-formed mismatch quarantines. Existing tests cover matching/mismatching valid digests but not malformed values or no-mutation. M171-01 proposes the malformed matrix and snapshot assertions; no edits/runs. U172 audited ReleaseGrantContractModel.record_progress(): source validates now, then dereferences the supplied lease without checking WorkerLease type or runtime identity fields. None/unrelated tokens can raise AttributeError; an unhashable grant_id can raise TypeError. Existing tests cover valid, expired and superseded leases but not malformed tokens. M172-01 proposes fail-closed/no-mutation tests; exception contract owner-gated, no edits/runs. Next Unit 173: continue exact-head public-helper inventory without duplicating M135–M172.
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
- Unit 115: task status is explicitly role=status/polite/atomic, exposed and initialized truthfully; Clear focus/reset/render/announce order is enforced. Seven regressions; main 230 + handoff 12 = 242 static methods. Validation NOT RUN; HTML unchanged. Commits f01acd48e99438e62e4596faa77fce9730a4f992 and e34e9b0fe985f081bc96f2fbbfc258aed0cc1bc4. Unit 116 DONE: isolated copy/select and chooser status channels and their state references; seven regressions. Commits 03843ae and bdc2175. Historical Unit 116 next-step note; superseded by completed Units 117–164 and the current G2 queue.

