# Issue #1 — deterministic interoperability test specification

**Date:** 2026-12-04  
**Status:** Design-only; NOT IMPLEMENTED / NOT RUN.  
**Inputs:** Unit 17 interoperability contract and Unit 18 conformance inventory.  
**Authority:** Future model-test specification only. No code/test edits or execution, schema freeze, migration, host/provider/runtime/storage/transport selection or live proof authorized.

## 1. Prerequisite decisions

Do not invent defaults. Resolve these before tests depend on them:

1. **Manifest canonicalization:** schema/version, canonical byte encoding and field order, input-name normalization/case sensitivity/duplicates, empty-input policy, unavailable runtime/entrypoint/policy representation, and semantic fingerprint fields.
2. **Attempt authority:** model location for explicit user authorization, command/effect/correction lineage, exact manifest reservation before dispatch, and definition of transport redelivery.
3. **Current projection:** which attempt is current for a command/effect and how prior attempts remain queryable without changing current view.
4. **Report payload:** receipt projection, deterministic UTF-8 serialization, format identifier, byte bounds, publication-key scope, and separation of local copy result from receiver acknowledgement.
5. **Artifact provenance:** evidence boundary that binds output bytes to an execution rather than merely associating caller-supplied bytes with an attempt.

If a decision remains open, mark its dependent test BLOCKED; do not freeze a provisional schema.

## 2. Ordered deterministic model-test plan

Proposed test names are future identifiers, not existing tests.

| Order / proposed test | Preconditions and operation sequence | Required assertions | Source seam / guard |
|---|---|---|---|
| **T1** `test_manifest_canonicalization_golden_vectors_and_versions` | Fixed source/input byte fixtures: same bytes, changed bytes, reordered inputs, empty input, duplicate and unsafe/non-ASCII names; repeat for each supported schema/canonicalization version. | Golden canonical bytes/digest stable; order and every semantic field affect identity as specified; version change is explicit and cannot alias; ambiguous names reject. | `request_manifest.py:build_request_manifest`. Retain same-bytes, changed-source/input, order and unsafe-name tests. Public view must not expose source bytes. Requires decision 1. |
| **T2** `test_attempt_reservation_binds_exact_manifest_and_effect` | Create command/effect intent; reserve A with M1; try dispatch/receipt using M2, missing manifest, another effect or command. | Reservation binds exact manifest version/fingerprint and effect; mismatch/missing required binding fails closed; no dispatch before reservation; provider IDs remain correlation-only. | New minimal model seam after decision 2. Existing fake-coordinator reservation tests are adjacent, not proof of semantic-manifest binding. |
| **T3** `test_redelivery_reuses_attempt_but_explicit_rerun_mints_new_attempt` | Reserve A/M1; simulate lost acknowledgement and exact transport redelivery; separately authorize user rerun with unchanged M1; try changed M2 under A's key. | Redelivery reuses EffectId, DispatchAttemptId, fingerprint and idempotency identity. Explicit rerun gets a new attempt despite identical bytes. Changed semantics cannot reuse A/key. Unknown lookup stays UNKNOWN. | Pair attempt model with `decide_ambiguous_dispatch`; preserve `retry_same_attempt`, `hold_unknown`, `conflict`. Helper must not mint attempts. |
| **T4** `test_correction_links_new_attempt_and_preserves_prior_evidence` | Observe A/M1; authorize correction; create B/M2 linked to A; add B evidence/receipt; query both. Also test identical-byte rerun. | B is distinct and correction-linked; changed semantics changes manifest identity; A receipts/artifacts/report remain unchanged; receipt predecessor cannot cross attempts; B cannot inherit A verdict/artifacts without evidence. | New command/effect/attempt lineage seam. Preserve `ResultReceiptStore.create_receipt` same-effect/same-attempt revision rule; do not overload `predecessor_receipt_id`. |
| **T5** `test_reverse_completion_keeps_late_old_attempt_out_of_current_projection` | Create A then current B; deliver B terminal result first, then late A result; test both success/failure combinations and rebuild/replay orders. | Current view stays B; A remains queryable only as A; late A cannot replace B verdict/receipt/artifact; accepted sequence and attempt identity, not producer wall clock, govern; contradictions remain INCOMPLETE. | Compose `project_verdict`, fake coordinator and receipt builder after decision 3. Existing stale-attempt/fence tests remain; this is not UI concurrency proof. |
| **T6** `test_receipt_rejects_missing_or_mismatched_reserved_manifest` | Reserve A/M1; create receipt with M1, M2, missing and malformed digest; replay with altered manifest. | Required binding equals reservation; mismatch/missing rejects; exact replay idempotent; changed manifest cannot be introduced as A's new receipt revision. | Extend `ResultReceiptStore.create_receipt` after T2. Preserve legacy digest-omission fingerprint tests until explicit compatibility decision; no silent tightening. |
| **T7** `test_publication_binds_exact_report_payload_and_receipt_revision` | Render from immutable receipt projection; UTF-8 encode; publish to D with key K; retry identical payload; vary byte, format, receipt revision, destination and key separately. | Stable bytes/length/SHA-256 for same receipt+format. Same K+payload replays same attempt. Changed payload/receipt/format conflicts per decided key scope. New key may retry copy without execution. No unselected source/private input leaks. | New pure value/formatter seam around `format_report` and `publish_report`; formatter currently accepts arbitrary mapping. Preserve format 1; no receiver acknowledgement without receiver evidence. |
| **T8** `test_report_format_1_golden_bytes_and_verdict_precedence` | Freeze pass, nonzero exit overriding script pass, program failure, timeout/cancel/rejection/infrastructure, missing exit, simulated, truncation and hostile multiline fixtures. | Exact legacy bytes/marker stable; precedence, escaping and bounds unchanged; no v2 fields leak into format 1. | `format_report`, `classify_verdict`, `test_report_contract.py`. Capture baseline from current source before snapshot. No migration or CASE-04 reinterpretation. |
| **T9** `test_artifact_execution_attempt_and_receipt_binding_matrix` | Two attempts/effects; stage bytes; try wrong effect/attempt/receipt/version/digest/length, quarantine and stale authorization. | Existing object-version, digest/length, membership, quarantine, attempt and latest-receipt gates continue to reject mismatches; same filename cannot make A output appear as B; exact replay remains idempotent. | Gap-focused extension of `stage_artifact`, `create_receipt`, `release_artifact` only where missing coverage is confirmed. Existing coverage is strong; avoid duplication. Does not prove real process provenance. |

## 3. Adapter/host proof is a separate track

Pure tests cannot establish authenticated producer/channel; provider lookup authority, idempotency or retention; durable atomic reservation/outbox/journal across crashes; real child exit or externally enforced resource/network/filesystem limits; storage durability/read-back under eviction; fresh external authorization atomically checked before release; actual clipboard/selectable fallback; or receiver acknowledgement bound to exact digest.

Each adapter/host claim needs separate authorization, target/build/environment, boundary/threat model, repeatable procedure, raw logs/artifact digests, negative controls and VERIFIED/UNKNOWN/NOT RUN disposition. Never promote a model test to host or Issue #1 acceptance.

## 4. Execution order and stop conditions

1. Resolve T1 decisions, then freeze golden vectors.
2. Define minimal attempt/correction model for T2–T4; dispatch reconciliation remains a decision helper, not an identity allocator.
3. Add T5 only after current-attempt semantics are explicit.
4. Add T6 after reservation binding.
5. Define payload/key contract before T7; capture T8 format-1 baseline before formatter changes.
6. Extend T9 only for verified gaps.
7. Review traceability and adapter-only evidence separately.

Fail closed on ambiguous identity, absent required manifest, stale attempt, changed same-key payload, invalid version or contradictory observation. No sleeps, wall-clock races, provider calls, network, subprocesses or device dependencies in model tests.

## 5. Preservation and disposition

Keep LOOP-01..14, CASE-01..16, D-IDs and OD-01..13 unchanged. Preserve report format 1 and CASE-04 INCOMPLETE / timed_out semantics. Do not modify PR #2/#3/#4. Preserve Pyodios artifact; no rerun. No code/tests edited or executed for this plan.

**Disposition:** ordered future test design prepared; NOT IMPLEMENTED / NOT RUN. Issue #1 remains OPEN; C0 BLOCKED / INCOMPLETE. This plan is not authorization, schema freeze, architecture choice or acceptance evidence.
