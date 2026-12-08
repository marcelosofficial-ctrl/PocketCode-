# PocketCode continuity checkpoint

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-08 after Unit 182.
Verified HEAD: 6d3b0b7066924fa33a09733153f93d66dced204d

## Resume point

Units 90–182 are DONE. Next: Unit 183, exact-head public-helper inventory. Refresh branch HEAD, latest five commits, START_HERE_AI.md, NEXT_TASK.md, CHECKPOINT.md, INDEX.md, STATE.md and Issue #1 before selecting the next distinct gap. Issue #1 is OPEN; all seven acceptance criteria remain unchecked; zero comments at the Unit 181 review.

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

## Unit 176 — mobile preview cookie-persistence guard

Audit: `CHATGPT_G2_MOBILE_PREVIEW_COOKIE_PERSISTENCE_GUARD_AUDIT_20261208.md`.

Exact pins: `check_mobile_prototype.py` c001976cca4e243d762e4fc3274d3f0cc6556890; `test_check_mobile_prototype.py` 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; `index.html` ea4715d92c53825e835a54dda21828206e8f2946.

Finding: FORBIDDEN_SCRIPT and the persistence test cover local/session storage and IndexedDB but omit direct `document.cookie` writes and `cookieStore.set()`. Current HTML has no cookie API references; this is a static-checker regression gap, not active storage behavior. M176-01 proposes two mutation tests and guard coverage. No source/test/HTML edits; checker, tests, CI, browser and device NOT RUN; G2 implementation remains unauthorized.

## Unit 177 — CacheStorage and OPFS persistence guard

Audit: `CHATGPT_G2_MOBILE_PREVIEW_CACHE_OPFS_PERSISTENCE_GUARD_AUDIT_20261208.md`.

Pins: `check_mobile_prototype.py` c001976cca4e243d762e4fc3274d3f0cc6556890; `test_check_mobile_prototype.py` 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview `index.html` ea4715d92c53825e835a54dda21828206e8f2946.

Finding: persistence patterns omit CacheStorage calls such as `caches.open()` and OPFS access through `navigator.storage.getDirectory()`; focused persistence regression only injects localStorage. Current HTML has no such references. M177-01 proposes targeted mutation regressions. No source/test/HTML edits or checker/test/CI/browser/device runs; G2 implementation remains unauthorized.


## Unit 178 — mobile preview window.name persistence guard

Audit: `CHATGPT_G2_MOBILE_PREVIEW_WINDOW_NAME_PERSISTENCE_GUARD_AUDIT_20261208.md`.

Pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946.

Finding: the inline-script persistence guard and focused mutation test omit `window.name`. Current HTML has no such reference, but same-origin reload can retain this browsing-context string, so a future write could violate the page-session-only disclosure. M178-01 proposes a direct-write mutation regression. No source/test/HTML edits or checker/test/CI/browser/device runs; G2 remains unauthorized.


## Unit 179 — EventJournal.advance_fence identity and rejection atomicity

Audit: `CHATGPT_G2_EVENT_JOURNAL_ADVANCE_FENCE_IDENTITY_AUDIT_20261208.md`.

Pins: `event_journal.py` e64d18be2821a595fa417c1d61a15e6d7674cb8b; `test_event_journal.py` d30d95e2b9ea0e994f286903777f9bde17d07300.

Finding: `advance_fence` validates nonblank string effect/attempt IDs and positive non-boolean integer fences before lookup/update. Tests cover repeated/zero/bool/string fence rejection but not invalid identities or post-rejection fence preservation. M179-01 proposes focused regression cases. No source/test edits or tests run; G2 remains unauthorized.


## Unit 180 — mobile preview History API session-state persistence guard

Audit: `CHATGPT_G2_MOBILE_PREVIEW_HISTORY_STATE_PERSISTENCE_GUARD_AUDIT_20261208.md`.

Exact pins: checker `c001976cca4e243d762e4fc3274d3f0cc6556890`; tests `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`; preview `ea4715d92c53825e835a54dda21828206e8f2946`.

Finding: the checker and focused persistence fixture omit `history.pushState` and `history.replaceState`; the current preview HTML contains neither call. Session-history state can retain draft/inventory values in the browsing context. M180-01 proposes two narrow inline-script mutation cases. No source/test/HTML edits, checker/test/CI/browser/device runs or external actions. G2 implementation remains unauthorized. Next U181.


## Unit 181 — execution-projection signal-number guard

Audit: `AI_COLLAB/CHATGPT_G2_EXECUTION_PROJECTION_SIGNAL_NUMBER_GUARD_AUDIT_20261208.md`.

Exact pins: `scripts/execution_projection.py` `f32237c8c5ee5d62b0416b3dd867515ce567c21b`; `scripts/test_execution_projection.py` `cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1`.

Finding: `signal_terminated` accepts only a positive non-boolean integer signal number and requires `exit_code=None`; invalid fields return INCOMPLETE. Tests cover valid signal 9 but omit malformed signal values and explicit exit-code rejection. M181-01 proposes those narrow regressions. No source/test edits or tests run; G2 remains unauthorized. Next U182.


## Unit 182 — execution-projection exit provenance text guards

Audit: CHATGPT_G2_EXECUTION_PROJECTION_EXIT_PROVENANCE_TEXT_GUARD_AUDIT_20261208.md.

Pins: execution_projection.py f32237c8c5ee5d62b0416b3dd867515ce567c21b; test_execution_projection.py cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1.

Finding: project_verdict() rejects malformed/blank ExitObservation.producer or .kind with INCOMPLETE / exit_provenance_fields_invalid. Tests cover well-formed unauthorized producer and semantic branches but omit malformed text values. M182-01 proposes focused malformed-value tests with semantic controls. No source/test edits or tests run; G2 remains unauthorized. Next U183.
