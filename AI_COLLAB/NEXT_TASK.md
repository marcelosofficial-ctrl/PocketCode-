# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed — Units 26–35: source, composition and owner-packet evidence audits

Audits covered D-INT provenance/currentness/manifest/attempt authority, T1–T9 duplication, owner-packet facts/prompts, coordinator/receiver composition and T2/T3/T4/T6 evidence. Confirmed coordinator reserve lacks new-attempt authorization; receiver lacks AttemptId; coordinator receipt cannot forward manifest digest; receipt predecessors remain same-effect/same-attempt. Lower-level coverage is not coordinator composition. Source pins indexed; no owner choice, code/test change or execution. D-INT-01..05 OPEN; tests/CI/device/host NOT RUN.

## Completed — Unit 36–41: decision-prompt and dependency reconciliation

Unit 36 corrected grouped prompt IDs and separated attempt authority from currentness. Unit 37 clarified D-INT-02 correction lineage versus D-INT-03 T5/cross-attempt T9 currentness. Unit 38 verified all 124 INDEX Markdown paths against a complete 345-blob tree. Unit 39 normalized seven abbreviated decision IDs. Unit 40 corrected register sequencing and T5/T6/T8/T9 boundaries. Unit 41 added explicit T1–T9 inventory dispositions and existing-versus-missing coverage. Detailed audit records and commit SHAs remain below.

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


## Completed — Unit 41: T1–T9 conformance inventory status and coverage audit

Reconciled the inventory against the D-INT register, deterministic test specification and decision/evidence matrix. Added an explicit T1–T9 disposition table and corrected dependency boundaries: T5 is D-INT-03; T6 is D-INT-01/02 plus T2 reservation; T4/T6 are not D-INT-03 currentness dependants. Separated T8's independent read-only format-1 baseline (not captured) from owner-gated golden acceptance. T9 existing integrity coverage remains intact; cross-attempt currentness and provenance extensions retain D-INT-03 and D-INT-05 gates respectively. Existing tests/findings and owner choices preserved. Inventory 1,438 words; no test/code execution. NOT RUN.

Inventory commit: `54b226e32b1f250e39e21ee94d433f1609a494e9`; INDEX commit: `618346d9479d5ca51273267a2894697950736559`.


## Completed — Unit 42: owner response packet T1–T9 dependency/status audit

Compared all five packet decision prompts, grouped clarifications and source-verifiable facts against the T1–T9 inventory, decision register, deterministic test specification and evidence matrix. No A/B/C option, owner prompt, source fact or authorization boundary required changing. Tightened the grouped dependency summary and D-INT-03/D-INT-05 unblock statements: T4/T6 are not D-INT-03 currentness dependants; T6 requires D-INT-01/02 plus T2; D-INT-03 gates T5 and cross-attempt T9 currentness; D-INT-05 gates only T9 producer-provenance extension. D-INT-04 gates T7 and T8 golden assertions, not read-only format-1 baseline capture. Packet is 1,477 words. No owner choice inferred; no implementation/test execution. NOT RUN.

Packet commit: `c8deae96e2e4611fab8587c281b6cf03ebbb2126`; INDEX commit: `00c404c4559d4776d0cdce3d4d1ccfc32127fd06`.


## Completed — Unit 43: conceptual interoperability contract T1–T9 dependency/status audit

Compared the 1,467-word conceptual contract with the D-INT register, owner packet, deterministic spec, evidence matrix and conformance inventory. Clarified that D-INT-02 attempt/correction authority remains owner-gated and distinct from D-INT-03 currentness; T4 lineage is D-INT-02; T5 is D-INT-03; T6 requires D-INT-01/02 plus T2, not D-INT-03; T8 read-only format-1 baseline is independent/not captured while golden acceptance is D-INT-04-gated; T9 existing integrity coverage is retained, with currentness D-INT-03 and provenance D-INT-05 separated. Marked proposed behavior and unresolved choices explicitly; no owner decision or authorization inferred. Contract 1,474 words. Tests/CI/device/host NOT RUN.

Contract commits: `cedc8b693e8ee4c8ff4f12ec364b30f8d09a5abe`, `83712ad5b5ca0626674407efa6f2fd3a45dd0c39`; INDEX `7539eb6add8a6984fc46078a6ddf173e58d64ee9`.

## Completed — Unit 44: contract current-mapping and source-pin audit

Checked each current-mapping claim against the live source and tests. Confirmed digest-only manifest fields; optional receipt manifest binding and unchanged legacy hash when omitted; in-memory artifact/receipt storage; caller-supplied publication outcome; mapping-based format-1 rendering; and pure projection versus unauthenticated host responsibilities. All 13 source/test/document paths and blob prefixes resolve against the live branch tree. Clarified that the eight-character references are Git blob-SHA prefixes, not commit IDs, and replaced three ambiguous document labels with exact paths. No code/test execution, owner choice, host claim or authorization changed. Contract 1,489 words; NOT RUN.

Contract commit: `54813501589cc7c253ff8b65a75a9773da62ebc0`.

## Completed — Unit 45: deterministic T1–T9 test-spec source audit

Cross-checked all nine proposed test cases against active-branch source and test methods. Added an exact-path/source-pin crosswalk while preserving proposed names as future identifiers. Confirmed model coverage for digest primitives, outbox reservation/retry, dispatch reconciliation, attempt-scoped projections, receipt revisions, artifact integrity, publication-result idempotency and report verdict/escaping/bounds. Explicitly recorded gaps: manifest schema/version and semantic reservation binding; correction parent across distinct attempts; cross-attempt current selector; coordinator forwarding of optional manifest digest; exact report-byte/format binding; format-1 golden bytes; and authenticated producer/host read-back/receiver proof. Corrected no implementation or decision. Spec 1,465 words; NOT RUN.

Spec commit: `7273c6a9efbfc7daa5f288fe62b046b9f3f8122d`.

## Next unit — Unit 46

Audit the D-INT decision/evidence traceability matrix against the source-pinned T1–T9 test crosswalk. Verify each decision row's actual source/test references, exact model-versus-coordinator/host coverage, status and prerequisite boundaries; correct only demonstrable mapping drift. Preserve D-INT-01..05, owner choices, LOOP/CASE/OD IDs and acceptance gates. No test execution or PR changes.


## Completed — Unit 46: D-INT decision/evidence matrix source and gate audit

Rechecked all five matrix rows against active source/test blobs and the Unit 45 T1–T9 crosswalk. Corrected source paths to exact `scripts/` paths and made test evidence more precise, including manifest/receipt compatibility, outbox/reconciliation, stale-attempt fencing, report/publication idempotency, journal identity and release-grant authorization. Confirmed T1–T7 remain decision-blocked; T8 read-only format-1 baseline is independent/not captured while golden assertions are D-INT-04-gated; T9 integrity coverage is retained, with currentness D-INT-03 and producer provenance D-INT-05 separate. No dependency/status drift requiring owner choice was found. Matrix 1,438 words. No tests executed; NOT RUN.

## Completed — Unit 47: owner response packet source/test and prompt audit

Verified all five A/B/C prompts, subquestions, grouped dependencies, authorization limits and T1–T9 gates against the register, contract, spec, matrix and Unit 45 crosswalk. Rechecked all ten source facts against live code/test signatures. Clarified that adapter-verified producer identity is modeled for journal events but is not linked to staged artifact bytes; an `AuthenticatedProducer` model input is not real host authentication. No options or gates changed. Packet 1,495 words; tests/CI/device/host NOT RUN.

## Next unit — Unit 48

Audit D-INT-05's authenticated event-producer versus artifact-byte provenance boundary across source, tests and indexed evidence. Verify exactly which identities are authenticated at the model boundary, whether any test binds them to staged bytes, and what remains host-only. Preserve D-INT-01..05 and T9 scope; no implementation or execution.
