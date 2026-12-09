# PocketCode continuity checkpoint

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-09 after Unit 192.
Verified Unit 192 review HEAD: ff465fd0d695fe7799c1a102133a334e429a721e

## Resume point

Units 90–192 are DONE. Next: Unit 193, exact-head public-helper/checker inventory. Refresh branch HEAD, latest five commits, START_HERE_AI.md, NEXT_TASK.md, CHECKPOINT.md, INDEX.md, STATE.md and Issue #1 before selecting the next distinct gap. Issue #1 is OPEN; all seven acceptance criteria remain unchecked; zero comments at the Unit 192 review.

## Unit 169 — completed audit

Audit: AI_COLLAB/CHATGPT_G2_FAKE_OUTBOX_ACKNOWLEDGEMENT_LEASE_TIME_AUDIT_20261208.md

Exact pins:
- scripts/fake_outbox.py: bc31c2c241ce898374cbb145963e9fd12150c194
- scripts/test_fake_outbox.py: a99bf56978931af92f8823b6301cdd1ca195cf00

Finding: FakeOutboxStore._require_current_lease() rejects non-Lease tokens and negative/non-integer/bool times; mark_dispatching() delegates to it. acknowledge() duplicates a partial predicate, dereferences token attributes before type-checking and omits now < 0. A negative integer timestamp can therefore pass with a valid dispatching lease and positive expiry, then be stored as acknowledged_at; a non-Lease token can raise AttributeError. Existing focused tests cover success, expiry and repeated acknowledgement but not these boundaries. M169-01 proposes fail-closed/no-mutation tests for negative time and invalid token. This is a consistency proposal, not an approved API/error-contract change. No source/test edits or tests/CI/runtime/device actions.

## Unit 170 — completed audit

Audit: AI_COLLAB/CHATGPT_G2_COMPLETE_RELEASE_TRANSFER_DIGEST_GUARD_AUDIT_20261208.md

Pins: scripts/result_receipts.py `fb35c47e5b423f2b56b6631095b24a595b0a8a18`; scripts/test_result_receipts.py `5ddf77b52c3e8419c13e99210a327e0a87d3405e`. `complete_release_transfer()` rejects malformed SHA-256 type/shape before lookup or mutation; focused tests cover a valid-shape wrong digest and successful completion/replay, but not malformed inputs or grant/event non-mutation. M170-01 proposes a malformed type/shape matrix with fully prepared transfer fixtures and snapshot assertions. No source/test edits or tests/CI/runtime/device actions.

## Unit 171 — completed audit

Audit: AI_COLLAB/CHATGPT_G2_STAGE_ARTIFACT_REPORTED_DIGEST_GUARD_AUDIT_20261208.md

Exact pins: scripts/result_receipts.py fb35c47e5b423f2b56b6631095b24a595b0a8a18; scripts/test_result_receipts.py 5ddf77b52c3e8419c13e99210a327e0a87d3405e.

Finding: stage_artifact() permits reported_sha256=None, rejects malformed non-None values with a strict lowercase SHA-256 fullmatch before artifact-map mutation, and quarantines a well-formed mismatch. Tests cover matching and mismatching valid digests but not malformed types/shapes or no-mutation. M171-01 proposes focused cases and artifact snapshot assertions. No source/test edits or tests/CI/runtime/device actions.

## Unit 172 — completed audit

Audit: CHATGPT_G2_RELEASE_GRANT_RECORD_PROGRESS_LEASE_TOKEN_AUDIT_20261208.md

Exact pins: scripts/release_grant_conformance.py `8d41c2052570383eb9388a81fd8d16e38d43dc62`; scripts/test_release_grant_conformance.py `3764e975b2bee7a0d16e777f9f7fdbf9106015da`.

Finding: `ReleaseGrantContractModel.record_progress()` validates time then dereferences `lease.grant_id` without checking WorkerLease type/runtime identity fields. Non-token inputs can raise AttributeError; an unhashable typed `grant_id` can raise TypeError. Existing tests cover valid/expired/superseded leases and progress no-op/atomicity, not malformed tokens. M172-01 proposes fail-closed/no-mutation tests; desired exception contract remains owner-gated. No source/test edits or tests/CI/runtime/device actions.

## Unit 173 — completed audit

Audit: CHATGPT_G2_MARK_OUTBOX_DELIVERED_IDENTITY_GUARD_AUDIT_20261208.md

Exact pins: scripts/release_grant_conformance.py `8d41c2052570383eb9388a81fd8d16e38d43dc62`; scripts/test_release_grant_conformance.py `3764e975b2bee7a0d16e777f9f7fdbf9106015da`.

Finding: `mark_outbox_delivered(source, event_id)` forms a dictionary key without explicit type/nonblank validation. Unhashable components can raise TypeError; hashable malformed values take the unknown-identity path. Existing tests cover valid/repeated delivery and unknown identity but not malformed types or full no-mutation snapshots. M173-01 proposes malformed identity tests; exact identity namespace/exception contract owner-gated. No source/test edits or tests/CI/runtime/device actions.

## Unit 174 — completed audit

Audit: AI_COLLAB/CHATGPT_G2_SAMPLE_HANDOFF_CHECKER_INDIRECT_MUTATION_AUDIT_20261208.md

Exact pins:
- scripts/check_sample_handoff.py: 9468e650f5f26562b8c4f11e3002d608193e0c24
- scripts/test_check_sample_handoff.py: ca80450e18f8f0137ee2834bd1f3287cc2ee29b9
- prototypes/mobile-runner/index.html: ea4715d92c53825e835a54dda21828206e8f2946

Finding: check_sample_handoff() enforces the fixed literal, readonly textarea, isolated Copy/Select handlers, direct-write checks and simple alias assignment checks. Its regexes do not cover indirect textarea value writes such as Object.assign(sample, {value: ...}), Reflect.set(sample, "value", ...) or sample.setRangeText(...). Existing focused suite has 12 methods; direct writes and a simple alias are covered, indirect forms are not. M174-01 proposes narrow mutation regressions. These are inferred static-checker gaps, not evidence that current HTML uses such forms. No source/test/HTML edits; tests, CI, JS and browser NOT RUN; G2 implementation remains unauthorized.

## Unit 175 — completed audit

Audit: AI_COLLAB/CHATGPT_G2_DISPATCH_AUTHORITY_EXACT_BOOLEAN_AUDIT_20261208.md

Exact pins:
- scripts/dispatch_reconciliation.py: 165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d
- scripts/test_dispatch_reconciliation.py: 7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9

Finding: decide_ambiguous_dispatch() requires literal True for ProviderLookup.authoritative and absence_final, plus IdempotencyContract.documented, retention_active, same_request_replay_deduplicated and changed_parameters_rejected. Existing tests cover false values for some flags and positive defaults, but do not cover truthy non-boolean values across the six exact-True gates. M175-01 proposes truthy-nonbool regression cases. Source/test edits and tests/CI/provider/browser/device runs NOT performed; G2 implementation unauthorized.

## Recent G2 sequence

- U134–135: refreshed source/test pins and prepared bounded helper test-delta matrix.
- U136–152: exact-case review; scalar guards and helper audits across projections, reports, journal, coordinator, receipts, dispatch and outbox.
- U153–155: malformed JSON projection/rebuild shape audits.
- U156–160: receipt-snapshot identity, publication key, journal-drift replay, manifest public view, release-grant seed-head identity ordering.
- U161–164: outbox consumer identity, release operation allowlist, manifest bytearray snapshot, report check-list boundaries.
- U165–168: release-grant public-view snapshots, EventJournal collection snapshots, FakeOutboxStore record snapshots, and advance_receipt_head validation.
- U169: FakeOutboxStore acknowledgement lease/time guard audit.
- U170: complete_release_transfer malformed digest guard audit.
- U171: stage_artifact reported-digest guard audit. M135–M171 proposals remain owner-gated. No G2 implementation authorization.

## Product gates and non-negotiable boundaries

- Issue #1: “MVP gate: prove a safe Python run-and-inspect workflow”; OPEN, seven unchecked acceptance criteria. No executable PocketCode host/runtime adapter is established.
- $0 only. No paid accounts/trials/billing, provider workload, public execution endpoint or spend.
- No runtime/provider/database/transport/storage/new host selection without owner decision. GitHub Pages is an owner-approved no-spend preview only.
- Preserve the Pyodios artifact; do not rerun. Native comparator and actual PocketCode host remain unestablished.
- D-INT-04 OPEN; T7 BLOCKED; T8 rendered bytes NOT CAPTURED and golden acceptance BLOCKED.
- Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. Do not edit PR #2/#3/#4. No secrets/private data in the public repo.
- WP-09 first executable profile remains owner-open; unrestricted arbitrary-code execution is not an MVP assumption. WP-08/WP-09 remain BLOCKED.
- G2 source/test implementation is unauthorized. Audits/proposals are not tests, CI, runtime, provider, host, device or canonical acceptance evidence.

## Slice 1 — approved static preview scope

The owner approved bounded source/test changes for the dependency-free static phone-first task-intake preview only:
- Explicit paste/edit and explicit .txt/.csv file selection; no clipboard polling or file-content reads.
- Filename and exact byte-size metadata only; maximum five files, 256 KiB each, 1 MiB aggregate.
- Files are not uploaded or attached to starter source/Python execution.
- Run remains disabled; fixed generic handoff sample does not include current source or file metadata.
- Draft and selected-file metadata are session-only; reload discards them.
- No runtime/provider/framework/API/storage/transport/host choice, deployment, spend or device action is implied. Later slices require separate owner decisions.

## Historical evidence cautions

Source-only/static checks do not prove browser, accessibility, runtime, security, adapter, provider, device or production behavior. Model producer/auth inputs are caller-supplied, stores are in-memory, and frozen dataclasses are not durable/security boundaries. Historical Actions results apply only to their exact pinned SHAs, not later commits. Keep VERIFIED, INFERRED, UNKNOWN, BLOCKED and NOT RUN claims distinct.

## Units 176–180 — mobile-preview checker persistence audits

U176–178 and U180 audited cookie, CacheStorage/OPFS, window.name and History API persistence guards; U179 separately audited EventJournal fence identity and rejection atomicity. Current preview HTML had no matching persistence APIs. Proposals remain owner-gated; no source/test/HTML edits or checker/test/CI/browser/device runs. See individual CHATGPT_G2 audits and INDEX.


## Units 181–187 — exact-head G2 helper audits

- U181–182: execution-projection signal and exit-provenance guard test gaps; M181–182 owner-gated.
- U183–184: duration infinity rendering and notes omission visibility; finite-domain and truncation policy remain owner-open; M183–184 owner-gated.
- U185: publication destination/time validation coverage; M185 owner-gated.
- U186: coordinator observation-lease malformed-input/no-mutation gaps; M186 owner-gated.
- U187: outbox `mark_terminal()` allowlist is explicit, but the only direct test exercises pending; acknowledged/retry-authorized and rejected-state atomicity coverage is absent. M187 owner-gated.
- Audits: CHATGPT_G2_EXECUTION_PROJECTION_SIGNAL_NUMBER_GUARD_AUDIT_20261208.md; CHATGPT_G2_EXECUTION_PROJECTION_EXIT_PROVENANCE_TEXT_GUARD_AUDIT_20261208.md; CHATGPT_G2_REPORT_DURATION_FINITE_VALUE_POLICY_AUDIT_20261208.md; CHATGPT_G2_REPORT_NOTES_TRUNCATION_VISIBILITY_AUDIT_20261208.md; CHATGPT_G2_PUBLICATION_DESTINATION_TIMESTAMP_GUARD_AUDIT_20261208.md; CHATGPT_G2_COORDINATOR_LIVE_OBSERVATION_LEASE_GUARD_AUDIT_20261208.md; CHATGPT_G2_FAKE_OUTBOX_MARK_TERMINAL_TRANSITION_COVERAGE_AUDIT_20261209.md.

No G2 source/test edits or runs. G2 implementation remains unauthorized. Next U189.


## Unit 188 — mobile preview navigation-egress checker coverage

Audit: CHATGPT_G2_MOBILE_PREVIEW_NAVIGATION_EGRESS_GUARD_AUDIT_20261209.md. Exact pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY.md e4009c48bd474b1106e253ea25f1f2fb769f3d7a. The checker blocks fetch and several transports but not window.open, location.assign/replace or location.href navigation. Current HTML has no such use. M188-01 proposes bounded mutation tests; owner-gated. No edits/runs. Next U189.


## Unit 189 — mobile preview form-submission egress checker coverage

Audit: CHATGPT_G2_MOBILE_PREVIEW_FORM_SUBMISSION_EGRESS_GUARD_AUDIT_20261209.md. Pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946. Checker lacks guards for form/action/formaction markup and script-created form submission. Current HTML contains none; focused suite has no form mutation case. M189-01 proposes bounded regressions; owner-gated. No G2 edits/runs. Next U190.


## Unit 190 — completed audit

Audit: CHATGPT_G2_MOBILE_PREVIEW_DECLARATIVE_NAVIGATION_MARKUP_AUDIT_20261209.md

Pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946. The external-asset matcher excludes anchors; no meta-refresh or base-href guard exists. Current HTML contains none; 252 focused tests have no relevant regression fixture. M190-01 proposes owner-gated tests for refresh/anchor/base navigation scope. No source/test edits or runs. G2 implementation unauthorized. Next U191.


## Unit 191 — completed audit

Audit: CHATGPT_G2_MOBILE_PREVIEW_EXTERNAL_RESOURCE_LOADING_AUDIT_20261209.md

Pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY e4009c48bd474b1106e253ea25f1f2fb769f3d7a. Current checker guards external scripts and link/img/iframe; no general media/embedded/SVG/CSS resource guard. Current preview contains none of the candidate resource syntax. M191-01 proposes bounded resource mutation tests; owner-gated. No source/test edits or runs. G2 implementation unauthorized. Next U192.


## Unit 192 — completed reconciliation

Audit: CHATGPT_G2_REQUEST_MANIFEST_REPORT_FIELDS_AUDIT_RECONCILIATION_20261209.md

Current pins: request_manifest.py 134546e1927d8e3c356f29ccc7351f81a9872cc4; test_request_manifest.py e58becceed4445ae8ab973346a58f4829f7e8daa; test_report_fields.py 645ccc22d9f399bdba776dcbae68bc3079ddb8b7. Existing direct wrapper tests predate U143 and cover result key shape, source exclusion, report propagation and changed-source behavior. Remaining test opportunities: exact digest equivalence and ManifestRejected propagation. No source/test edits or runs. Next U193.
