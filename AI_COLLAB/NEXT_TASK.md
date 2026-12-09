# NEXT TASK — PocketCode

Updated 2026-12-08 after Unit 186. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Current state

Units 90–186 are DONE; see START_HERE_AI.md and CHECKPOINT.md. Units 121–132 audited WP-00–WP-09; execution-host, trust, durability and device gates remain blocked by owner decisions/evidence. Unit 133 prepared the WP-09 profile decision packet; no execution profile or hostile-code boundary was selected. Units 134–186 refreshed the exact-head G2 inventory: helper/scalar gaps, projection shapes, journal/receipt/outbox guards, public snapshots, dispatch/checker boundaries, browser persistence, report/publication formatting and coordinator observation-lease gates. M135–M186 remain owner-gated proposals only; no G2 source/test edits or runs. WP-09 BLOCKED; Issue #1 OPEN with seven unchecked criteria. Next Unit 187: continue exact-head public-helper/checker inventory without duplication.

## Unit 174 — sample handoff checker

Audit: CHATGPT_G2_SAMPLE_HANDOFF_CHECKER_INDIRECT_MUTATION_AUDIT_20261208.md. Exact pins: check_sample_handoff.py 9468e650f5f26562b8c4f11e3002d608193e0c24; test_check_sample_handoff.py ca80450e18f8f0137ee2834bd1f3287cc2ee29b9; mobile-runner/index.html ea4715d92c53825e835a54dda21828206e8f2946. The checker covers direct writes and simple aliases, but not Object.assign/Reflect.set/setRangeText mutation forms. M174-01 is owner-gated; no edits or runs.

## Unit 175 — dispatch authority flags

Audit: CHATGPT_G2_DISPATCH_AUTHORITY_EXACT_BOOLEAN_AUDIT_20261208.md. Exact pins: dispatch_reconciliation.py 165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d; test_dispatch_reconciliation.py 7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9. The helper requires literal True for lookup authority/finality and four idempotency-contract flags. Existing tests lack truthy-nonboolean rejection coverage. M175-01 is owner-gated; no edits/runs.

## Unit 179 — EventJournal.advance_fence identity and rejection atomicity

Audit: `CHATGPT_G2_EVENT_JOURNAL_ADVANCE_FENCE_IDENTITY_AUDIT_20261208.md`. Exact pins: `event_journal.py` e64d18be2821a595fa417c1d61a15e6d7674cb8b; `test_event_journal.py` d30d95e2b9ea0e994f286903777f9bde17d07300. The helper validates nonblank string effect/attempt IDs and a positive non-boolean integer fence before key lookup/update. Tests cover repeated/zero/bool/string fence rejection but not invalid identities or post-rejection fence preservation. M179-01 proposes targeted identity and rejection-atomicity regressions. No source/test edits or tests run; G2 implementation remains unauthorized.


## Unit 180 — mobile preview History API session-state persistence guard

Audit: `CHATGPT_G2_MOBILE_PREVIEW_HISTORY_STATE_PERSISTENCE_GUARD_AUDIT_20261208.md`. Exact pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946. The checker has no `history.pushState`/`replaceState` persistence pattern and its focused test injects only localStorage; current HTML has neither API. M180-01 proposes two inline-script mutation regressions. Source/test/HTML unchanged; no checker/test/CI/browser/device runs; G2 remains unauthorized.

## Unit 178 — mobile preview window.name persistence guard

Audit: `CHATGPT_G2_MOBILE_PREVIEW_WINDOW_NAME_PERSISTENCE_GUARD_AUDIT_20261208.md`. Exact pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946. `FORBIDDEN_SCRIPT` and its focused persistence fixture omit `window.name`; current HTML has no such reference. Same-origin reload can retain this browsing-context string, so a future write could violate the page-session-only disclosure. M178-01 proposes one direct-write mutation regression; no source/test/HTML edits or checker/test/CI/browser/device runs. G2 implementation remains unauthorized.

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



## Owner research authorization

Public web searches are pre-authorized whenever useful; no further permission request is needed. This does not authorize spend, account creation, provider workloads, external submissions or private-data disclosure. Repository state must still be read and changed through GitHub.


## Unit 181 — execution-projection signal-number guard

Audit: `CHATGPT_G2_EXECUTION_PROJECTION_SIGNAL_NUMBER_GUARD_AUDIT_20261208.md`. Exact pins: `execution_projection.py` f32237c8c5ee5d62b0416b3dd867515ce567c21b; `test_execution_projection.py` cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1. `signal_terminated` requires a positive non-bool integer signal number and no exit code; invalid values return INCOMPLETE. Existing tests cover valid signal 9 but omit malformed signal values and the exit-code exclusion. M181-01 proposes focused cases only. No source/test edits or runs; G2 remains unauthorized. Next U182.


## Unit 182 — execution-projection exit provenance text guards

Audit: CHATGPT_G2_EXECUTION_PROJECTION_EXIT_PROVENANCE_TEXT_GUARD_AUDIT_20261208.md. Pins: execution_projection.py f32237c8c5ee5d62b0416b3dd867515ce567c21b; test_execution_projection.py cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1. project_verdict() requires nonblank string producer/kind fields; malformed values return INCOMPLETE / exit_provenance_fields_invalid. Tests cover well-formed unauthorized producers but not malformed producer/kind values. M182-01 proposes focused malformed-value cases and semantic controls. No source/test edits or runs; G2 remains unauthorized. Next U183.


## Unit 183 — report duration finite-value policy

Audit: CHATGPT_G2_REPORT_DURATION_FINITE_VALUE_POLICY_AUDIT_20261208.md. Pins: report_contract.py a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205; test_report_contract.py 94769a987c4981e20f423b400e01b3eeae8dde78; proposed execution contract 128a00a9b2a335514814cab76fb5781fe8f9f858. Current duration predicate excludes bool/negative/NaN but accepts positive infinity, rendering inf s. M183-01 asks the owner to define finite-domain and invalid-value behavior before tests/source changes. No edits or runs. Next U184.


## Unit 184 — report notes truncation visibility

Audit: CHATGPT_G2_REPORT_NOTES_TRUNCATION_VISIBILITY_AUDIT_20261208.md. Pins: report_contract.py a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205; test_report_contract.py 94769a987c4981e20f423b400e01b3eeae8dde78; proposed execution contract 128a00a9b2a335514814cab76fb5781fe8f9f858. Formatter renders notes[:20] at 500 chars each but silently omits later notes; truncation summary has no notes field and focused tests omit notes. M184-01 proposes explicit omission disclosure and 20/21 boundary tests, owner-gated. No edits/runs. Next U185.


## Unit 185 — publication destination and timestamp guards

Audit: CHATGPT_G2_PUBLICATION_DESTINATION_TIMESTAMP_GUARD_AUDIT_20261208.md. Pins: result_receipts.py fb35c47e5b423f2b56b6631095b24a595b0a8a18; test_result_receipts.py 5ddf77b52c3e8419c13e99210a327e0a87d3405e. publish_report() requires nonblank string destination and nonnegative non-bool integer observation time. Tests cover success=1 and boolean time, but omit malformed destinations, negative/noninteger times and zero. M185-01 proposes focused guard/no-mutation tests; owner-gated. No edits/runs. Next U186.


## Unit 186 — coordinator live-observation lease guard

Audit: `CHATGPT_G2_COORDINATOR_LIVE_OBSERVATION_LEASE_GUARD_AUDIT_20261208.md`. Pins: `fake_coordinator.py` 6d1b82b911a46963d571f1b78d5e64eaa816df72; `test_fake_coordinator.py` bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271. The shared guard protects five observation routes with current-fence, dispatch-state, lease-presence and integer-time checks. Existing expiry coverage exercises lifecycle only; malformed fence/time, missing-attempt and pre-dispatch rejection snapshots are absent. `record_program_failure_observation()` has no direct test call. M186-01 is owner-gated; no edits or tests run. Next U187.
