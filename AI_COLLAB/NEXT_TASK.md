# NEXT TASK — PocketCode

Updated 2026-12-09 after Unit 192. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Current state

Units 90–192 are DONE; see START_HERE_AI.md and CHECKPOINT.md. Units 121–132 audited WP-00–WP-09; execution-host, trust, durability and device gates remain blocked by owner decisions/evidence. Unit 133 prepared the WP-09 profile decision packet; no execution profile or hostile-code boundary was selected. Units 134–192 refreshed the exact-head G2 inventory: helper/scalar gaps, projection shapes, journal/receipt/outbox guards, public snapshots, dispatch/checker boundaries, browser persistence, report/publication formatting, coordinator observation leases and outbox terminal transitions and mobile-preview navigation, form-submission and external-resource-loading egress. M135–M192 remain owner-gated proposals only; no G2 source/test edits or runs. WP-09 BLOCKED; Issue #1 OPEN with seven unchecked criteria. Unit 192 reconciled U143's report_fields test gap: dedicated wrapper tests existed before U143, covering output shape, source exclusion and changed-source behavior; exact digest equivalence and ManifestRejected propagation remain unasserted. Next Unit 193: refresh the live queue and continue exact-head public-helper/checker inventory without duplication.

## Units 174–175 — checker and dispatch guards

U174 found indirect mutation forms outside the sample-handoff checker (Object.assign/Reflect.set/setRangeText); U175 found missing truthy-nonboolean rejection cases for literal-True dispatch authority gates. M174–175 remain owner-gated; no edits/runs.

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

## Slice 1 implementation history (Units 97–120)

Completed static-preview accessibility, metadata-only inventory, picker lifecycle, validation atomicity, copy/status separation, draft/inventory isolation and focus arbitration. Detailed historical commits and regression counts remain in Git history; no browser/device/runtime proof is implied. Slice 1 scope and limits above remain authoritative.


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


## Unit 187 — FakeOutboxStore.mark_terminal transition coverage

Audit: `CHATGPT_G2_FAKE_OUTBOX_MARK_TERMINAL_TRANSITION_COVERAGE_AUDIT_20261209.md`. Pins: fake_outbox.py bc31c2c241ce898374cbb145963e9fd12150c194; test_fake_outbox.py a99bf56978931af92f8823b6301cdd1ca195cf00. Allowlist is acknowledged/pending/retry_authorized; sole direct test exercises pending and omits resulting-field assertions. M187-01 proposes accepted-state and rejected-state/no-mutation cases, owner-gated. No edits/runs. Next U188.


## Unit 188 — mobile preview navigation-egress checker coverage

Audit: CHATGPT_G2_MOBILE_PREVIEW_NAVIGATION_EGRESS_GUARD_AUDIT_20261209.md. Pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY.md e4009c48bd474b1106e253ea25f1f2fb769f3d7a. Existing network guard catches fetch and other transports but omits script-driven popup/top-level navigation (window.open, location.assign/replace, location.href). Current preview contains none; M188-01 proposes mutation tests and targeted guard coverage. No edits or tests/CI/browser/device runs. G2 remains unauthorized. Next U189.


## Unit 189 — mobile preview form-submission egress checker coverage

Audit: CHATGPT_G2_MOBILE_PREVIEW_FORM_SUBMISSION_EGRESS_GUARD_AUDIT_20261209.md. Pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946. Checker does not reject form/action/formaction markup or script-created form submission; current HTML and tests contain no such constructs/cases. M189-01 proposes separate static and script mutation regressions; owner-gated. No edits/runs. G2 remains unauthorized. Next U190.


## Unit 190 — mobile preview declarative-navigation markup audit

Audit: `CHATGPT_G2_MOBILE_PREVIEW_DECLARATIVE_NAVIGATION_MARKUP_AUDIT_20261209.md`. Pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946. External-asset matching omits anchors; no meta-refresh/base-href guard exists. Current HTML contains none; 252 focused test methods have no such regression. M190-01 proposes separately scoped declarative-navigation tests; owner-gated. No G2 edits/runs. Next U191.


## Unit 191 — mobile preview external-resource loading audit

Audit: `CHATGPT_G2_MOBILE_PREVIEW_EXTERNAL_RESOURCE_LOADING_AUDIT_20261209.md`. Pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY e4009c48bd474b1106e253ea25f1f2fb769f3d7a. Current checker covers external script and link/img/iframe only; current preview has no media/embedded/SVG/CSS resource loading. 252 focused test methods have no targeted matrix. M191-01 proposes owner-gated tests for media, SVG and CSS resource references. No G2 edits/runs. Next U192.


## Unit 192 — report_fields test-gap reconciliation

Audit: `CHATGPT_G2_REQUEST_MANIFEST_REPORT_FIELDS_AUDIT_RECONCILIATION_20261209.md`. Current pins: request_manifest.py 134546e1927d8e3c356f29ccc7351f81a9872cc4; test_request_manifest.py e58becceed4445ae8ab973346a58f4829f7e8daa; test_report_fields.py 645ccc22d9f399bdba776dcbae68bc3079ddb8b7. The dedicated wrapper tests were introduced 2026-12-05, before U143's 2026-12-07 audit, and directly cover one-key shape, source exclusion, report propagation and changed-source behavior. U143's broad coverage conclusion missed this sibling module. Remaining narrow assertions: equality to independently built manifest digest and ManifestRejected propagation. No edits/runs. Next U193.
