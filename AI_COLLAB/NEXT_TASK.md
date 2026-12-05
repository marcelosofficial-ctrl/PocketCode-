# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed — Units 26–30: D-INT source audits and owner-decision delta reconciliation

Detailed source pins and findings are retained in the indexed Unit 26–30 audit documents. Unit 26 (D-INT-05): no authenticated producer-to-bytes provenance, independent object read-back, backend-issued version proof or recipient acknowledgement. Unit 27 (D-INT-03): private in-memory active-attempt selector only; no owner-defined durable/current-history policy. Unit 28 (D-INT-01): ordered digest construction but no canonicalization version/vectors or reservation binding. Unit 29 (D-INT-02): caller-supplied IDs, no coordinator new-attempt authorization path, EffectId-only receiver idempotency and no correction parent. Unit 30 reconciled T1–T9 dependencies and duplicate-test guards. D-INT-01..05 remain OPEN; relevant tests BLOCKED; NOT RUN.

## Completed — Unit 31: owner response packet source-fact update

Updated `AI_COLLAB/ISSUE1_INTEROPERABILITY_OWNER_RESPONSE_PACKET_20261204.md` to add three source-verifiable composition facts while preserving all D-INT-01..05 A/B/C choices, grouped decisions, dependency gates, legacy compatibility and separate-authorization boundaries:
1. `FakeCoordinator.reserve` does not expose/forward `FakeOutboxStore.reserve`'s `new_attempt_authorized`; the lower-level literal boolean is not authenticated user authorization.
2. `FakeOutboxStore.consume` has no AttemptId input; receiver deduplication is keyed by EffectId, with same-fingerprint duplicate and changed-fingerprint conflict behavior.
3. `FakeCoordinator.create_result_receipt` does not accept/forward optional `request_manifest_sha256`; no reservation-to-receipt digest comparison is performed.
Also retained explicit facts that request fingerprint is caller-supplied/not recomputed from bytes and transport retry preserves existing attempt identity.

Packet update commit: 0dfeeb52d226b6fff25a3c18710d287ecded2af9; INDEX description update commit: f03c6f12d51779dce6d32eeaeac2b89ef2b5896b. Packet re-fetched at final verification: 1,483 words (<1,500); no owner choices or permissions inferred. No contract/register/spec/source/test/ID/PR changes. Tests/CI/device/host execution NOT RUN.

D-INT-01..05 remain OPEN. T1–T7 remain BLOCKED on recorded prerequisites; T8 golden assertions BLOCKED; T9 existing coverage preserved and extensions BLOCKED. Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.

## Completed — Unit 32: coordinator/receiver composition test-coverage audit

Created and indexed `AI_COLLAB/ISSUE1_COORDINATOR_RECEIVER_COMPOSITION_TEST_COVERAGE_AUDIT_20261204.md` (983 words). Audited exact source/test blobs at HEAD `1741590f`: fake coordinator/outbox and tests, result receipt store/tests, request-manifest receipt tests and manifest builder.

Findings:
- Lower-level new-attempt authorization is tested in `test_effect_id_new_attempt_requires_terminal_and_explicit_authorization`; coordinator initial reservation/replay/repair is tested, but `FakeCoordinator.reserve` has no authorization parameter. No coordinator-level authorized-new-attempt composition test exists.
- Receiver same-EffectId/same-fingerprint duplicate and changed-fingerprint conflict are already tested. `consume` has no AttemptId parameter, so cross-attempt behavior cannot be asserted without D-INT-02 identity-scope policy.
- Direct receipt-store tests cover omitted-digest legacy shape, digest binding, changed-source digest and malformed digest. Coordinator receipt creation does not accept/forward the digest; no reservation-to-receipt manifest comparison exists.
- T2/T3/T4/T6 coverage and dependencies are mapped precisely. No new assertion is safe before D-INT-01/02 decisions; duplicate lower-level tests are not proposed.

Audit commit: e356027f73a62be952e7146a045d7a72b3221509; INDEX commit: f2aaa0d8b17b5563598947c3465317d1928e573a (INDEX 1,196 words). No source, test, contract, decision-register, T1–T9, D-status, canonical ID or PR changes. Tests/CI/device/host execution NOT RUN.

D-INT-01..05 remain OPEN. T1–T7 remain BLOCKED on recorded prerequisites; T8 golden assertions BLOCKED; T9 existing coverage preserved and extensions BLOCKED. Issue #1 OPEN; seven acceptance criteria unchecked; C0 BLOCKED / INCOMPLETE.

## Completed — Unit 33: conformance inventory T2/T3/T4/T6 existing-test map

Updated only the existing-test map in `ISSUE1_INTEROPERABILITY_CONFORMANCE_GAP_TEST_INVENTORY_20261204.md` using Unit 32's exact audit. T2/T6 distinguish lower-level outbox authorization and direct receipt-store digest/legacy tests from missing coordinator authorization, digest forwarding and reservation comparison. T3 records same-attempt retry and EffectId+fingerprint receiver duplicate/conflict tests; AttemptId/cross-attempt scope remains unresolved. T4 records same-effect/same-attempt receipt revision guards, not correction-parent lineage. Inventory is 1173 words. No status/policy changed; no code/tests/spec/register/ID/PR edits. Tests/CI/device/host NOT RUN.

## Completed — Unit 34: decision/evidence traceability T2/T3/T4/T6 test map

Updated only existing-test and blocked-test descriptions in `ISSUE1_INTEROPERABILITY_DECISION_EVIDENCE_TRACEABILITY_20261204.md`. D-INT-01/T2/T6 distinguish direct optional digest/legacy tests from missing coordinator digest forwarding and reservation comparison. D-INT-02 records the lower-level outbox authorization test, coordinator initial reserve/replay/repair, EffectId+fingerprint receiver tests and missing AttemptId/coordinator composition. T2/T6 remain blocked on manifest/reservation semantics; T3 on rerun/receiver identity; T4 on correction-parent semantics. Receipt revision guards remain same-effect/same-attempt only. Matrix 1394 words. No policy/status changed; no contract/register/spec/code/tests/IDs/PR changes. Tests/CI/device/host NOT RUN.

## Completed — Unit 35: owner response packet T2/T3/T4/T6 evidence audit

Updated only Section C's source-verifiable facts in `ISSUE1_INTEROPERABILITY_OWNER_RESPONSE_PACKET_20261204.md`. Named the lower-level new-attempt authorization test and distinguished it from coordinator initial reserve/replay/repair coverage; clarified same-attempt transport retry is not explicit rerun coverage; named the existing EffectId duplicate/conflict tests and direct receipt-store digest/legacy tests; named same-effect/same-attempt receipt predecessor/fork tests and explicitly excluded cross-attempt correction parentage. Preserved all A/B/C choices, grouped decisions, owner prompts, authorization limits and D-INT-01..05 OPEN / T2/T3/T4/T6 BLOCKED. Packet 1,466 words. No contract/register/spec/source/test/ID/PR changes. Tests/CI/device/host NOT RUN. Commit: `d5cac6381077c6f84065a8a6cf9414c720478a30`.

## Completed — Unit 36: owner decision-prompt and grouped-dependency audit

Compared all five packet prompts and grouped clarifications against `ISSUE1_INTEROPERABILITY_CONTRACT_DECISION_REGISTER_20261204.md`, `ISSUE1_TASK_ATTEMPT_RECEIPT_INTEROPERABILITY_CONTRACT_20261204.md` and `ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md`. Each prompt covers its decision fields, authority/prerequisite sub-questions and T-case dependencies. Found one material grouped-wording defect: abbreviated `D-01..05` references were noncanonical, and “a new attempt does not automatically become current unless selected” could exclude D-INT-03 option A (current on reservation commit). Corrected the group IDs and made attempt identity/authority (D-INT-02) explicitly separate from currentness timing (D-INT-03). D-INT-01..05 remain OPEN; T1–T9 gates unchanged. Packet 1,482 words. No owner choice inferred; no contract/register/spec/source/test/ID/PR edits. Tests/CI/device/host NOT RUN. Packet commit: `4c26c0707e50ae2353b11ff4a4763e3784fe2d7b`.

## Completed — Unit 37: decision/evidence matrix dependency audit

Cross-checked all five decision rows, T1–T9 gates, duplicate-test guards, grouped prerequisites and host-only proof boundary against the decision register, contract, deterministic test specification and corrected owner packet. Corrected a dependency ambiguity under D-INT-03: T4 correction lineage and T6 receipt binding depend on D-INT-02 (T6 also on T2); they do not require D-INT-03 currentness. D-INT-03 gates T5 and cross-attempt T9 only. Preserved same-attempt stale-fence independence, T8 read-only baseline versus blocked golden assertions, and T9 existing integrity coverage versus blocked provenance extension. Matrix 1,429 words. D-INT-01..05 OPEN; T1–T7 blocked as specified; T8 baseline-only activity separate; T9 integrity coverage preserved/provenance BLOCKED. No contract/register/spec/code/test/ID/PR changes or execution. Tests/CI/device/host NOT RUN. Matrix commit: `14cc8b1b667d527fba02289998fc311785a0aeee`.

## Completed — Unit 38: INDEX inventory and metadata audit

Audited all 124 Markdown path references in `AI_COLLAB/INDEX.md` against the active branch's complete recursive Git tree (345 blobs); all resolve, with no missing entries. Confirmed the Units 32–37 coordinator, conformance inventory, owner packet and decision/evidence matrix documents exist. Updated the matrix description to reflect Unit 37's D-INT-02 lineage versus D-INT-03 currentness distinction and the owner packet description to reflect Unit 36's canonical prompt grouping. No source documents, contracts, register, spec, code, tests, canonical IDs or decisions changed. Found legacy abbreviated D-01..D-05 references in the matrix's grouped prerequisites/closing summary despite canonical D-INT-01..05 row labels; queued a narrowly scoped consistency cleanup for Unit 39. Issue #1 remains OPEN; seven acceptance criteria unchecked; zero comments. Tests/CI/device/host NOT RUN.

## Completed — Unit 39: canonical decision-label consistency cleanup

Inspected every abbreviated D-01..D-05 occurrence in the decision/evidence matrix and confirmed each maps to the matching D-INT row. Normalized all seven occurrences, including dependency prose and the closing disposition, to D-INT-01..05; no dependency, semantics, status, owner choice or policy changed. Matrix remains 1,429 words. D-INT-01..05 remain OPEN; T1–T7 blocked as recorded, T8 baseline/golden boundary unchanged, T9 integrity/provenance boundary unchanged. Issue #1 OPEN; seven criteria unchecked; zero comments. Tests/CI/device/host NOT RUN. Matrix commit: `17e54af19c25728626be445deecd0a8064701968`.

## Completed — Unit 40: D-INT cross-artifact dependency reconciliation

Compared five decision scopes, prerequisites, status vocabulary and T1–T9 dependencies across the register, conceptual contract, test spec, owner packet and Unit 39 matrix. Found a register-only sequencing defect: its D-INT-02 chain incorrectly placed T5 and T6 after T3/T4, while T5 is gated by D-INT-03 currentness and T6 by D-INT-01/02 plus T2 reservation. T4/T6 lineage and D-INT-05 provenance scope also needed precision; T8 read-only baseline needed separation from owner-approved golden assertions. Corrected only register descriptions. No owner choice, status, test gate, contract semantics, canonical ID or implementation changed. Register 1,442 words. Tests/CI/device/host NOT RUN. Commit: `6a4a7b931bae0227bbe679c68235b339aecb089d`.

## Next unit — Unit 41

Audit the conformance gap test inventory's T1–T9 status and existing-versus-missing coverage against the reconciled decision register and evidence matrix. Focus on T5/T6 dependency boundaries and T8 baseline-versus-golden distinction. Update only demonstrable traceability/status wording; preserve test findings, owner gates and canonical IDs. No code/test execution or PR changes.

## Completed — Unit 41: T1–T9 conformance inventory status and coverage audit

Reconciled the inventory against the D-INT register, deterministic test specification and decision/evidence matrix. Added an explicit T1–T9 disposition table and corrected dependency boundaries: T5 is D-INT-03; T6 is D-INT-01/02 plus T2 reservation; T4/T6 are not D-INT-03 currentness dependants. Separated T8's independent read-only format-1 baseline (not captured) from owner-gated golden acceptance. T9 existing integrity coverage remains intact; cross-attempt currentness and provenance extensions retain D-INT-03 and D-INT-05 gates respectively. Existing tests/findings and owner choices preserved. Inventory 1,438 words; no test/code execution. NOT RUN.

Inventory commit: `54b226e32b1f250e39e21ee94d433f1609a494e9`; INDEX commit: `618346d9479d5ca51273267a2894697950736559`.

## Next unit — Unit 42

Audit the owner response packet's T1–T9 dependency/status wording against the updated inventory, decision register, deterministic test spec and evidence matrix. Preserve all D-INT-01..05 choices, grouped prompts, authorization limits and canonical IDs. Correct only demonstrable traceability wording; no owner choice inference, code/test execution or PR changes.
