# INDEX

| Path | Purpose / status |
|---|---|
| BOOT.md, STATE.md, NEXT_TASK.md, CHECKPOINT.md | Startup/state/task/checkpoint |
| MAILBOX.md, INBOX_<name>.md, MOVES.tsv | AI coordination and move log (live) |
| kit/docs/WORK_PROTOCOL.md | Work rules (live) |
| kit/docs/PLUGIN_LESSONS.md, REUSE_BACKLOG.md | Plugin/reuse notes |
| kit/docs/AI_LANES_AND_DISPATCH.md | Task packets/AI routing (proposed) |

## Product
| Path | Purpose / status |
|---|---|
| STRATEGY_PROGRAM_20261108.md | Strategy tracker (live) |
| APPLE_DESIGN_ENGINEERING_SPEC_20261108.md | PoCo web proposal; corrected 2026-11-10; unimplemented |
| APPLE_HIG_ADDENDUM_20261123.md | HIG review and spec-token contrast; proposed addendum (S) |
| PHONE_ONLY_CI_VISIBILITY_20261124.md | CI visibility without Actions access; evidence-branch proposal (S) |
| PROVIDER_CACHING_AND_CONTEXT_ENGINEERING_20261110.md; CLAUDE_PROVIDER_AND_LANES_INDEPENDENT_AUDIT_20261111.md | Provider cache/context proposal/audit; none selected |
| RED_TEAM_CORRECTIONS_CLAUDE_20261110.md | Corrections to earlier Claude documents |
| NAME_COLLISION_RESEARCH_20261111.md | PocketCode/PoCo naming collisions; no rename; clearance pending |
| IPHONE_ONLY_APP_STORE_ROADMAP_20261108.md | Phone-only build/signing/submission; paid steps deferred by D-006 |
| WEBSITE_AUDIT_AND_POCO_PAGE_PLAN_20261108.md | Portfolio audit/page plan; proposed |
| GOVERNANCE_AUDIT_20261108.md | Governance review; proposed |
| COMPETITOR_FLOW_HAPPY_20261122.md; COMPETITOR_FLOW_VIBE_KANBAN_20261123.md; COMPETITOR_FLOW_CLOUDCLI_20261123.md; COMPETITOR_FLOW_CLINE_AIDER_20261123.md | Five-tool comparison (S) |

../AGENTS.md decision rights; ../ARCHITECTURE.md architecture; ../DECISIONS.md D-IDs; ../ROADMAP.md; ../PRODUCT_SPEC.md; ../SECURITY.md; ../PROJECT_STATUS.md (XL history); ../CLAUDE.md; ../GEMINI.md.

## Contracts
| Path | Purpose / status |
|---|---|
| GITHUB_SURGICAL_PATCH_WORKFLOW.md | Safe exact-anchor in-memory patches using Git blobs/trees/commits with expected-head lease; procedure (S) |
| CHATGPT_G2_CURRENT_HEAD_PURE_HELPER_READINESS_AUDIT_20261207.md | Unit 134 G2 source/test traceability; implementation unauthorized, tests NOT RUN (S) |
| CHATGPT_G2_PURE_HELPER_TEST_DELTA_MATRIX_20261207.md | Unit 135 bounded pure-helper test design; no edits/runs, owner decisions remain OPEN (S) |
| EXECUTION_EVIDENCE_AND_RECOVERY_CONTRACT_20261106.md | Lifecycle/recovery/evidence (L) |
| EVENT_JOURNAL_MODEL_20261106.md; FAKE_OUTBOX_MODEL_20261106.md | In-memory journal and effect-dispatch models |
| DURABLE_ADAPTER_CONTRACT_20261106.md; CHATGPT_WP04_DURABLE_RESERVATION_RECOVERY_AUDIT_20261207.md; CHATGPT_WP05_TRUSTED_EVIDENCE_REPORT_HISTORY_AUDIT_20261207.md; CHATGPT_WP06_ARTIFACT_PUBLICATION_RELEASE_AUDIT_20261207.md; CHATGPT_WP08_RESOURCE_CONTAINMENT_TEARDOWN_AUDIT_20261207.md | Adapter contract; Units 125–127 audits |
| RELEASE_GRANT_ADAPTER_RESEARCH_AND_REDTAM_20261107.md; RELEASE_GRANT_CONCURRENCY_AND_CRASH_CONTRACT_20261107.md | Grant adapter/concurrency research |
| P39_OWNER_DELEGATED_DECISIONS_20261111.md | OD-01..OD-13 adopted; implementation gate remains closed |
| P39_OD02_OD08_MODEL_COVERAGE_CROSSWALK_20261112.md | Static source/test coverage mapping for OD-02..OD-08; model-only, implementation gate closed |
| P39_SUPPLEMENTAL_MODEL_CANONICAL_TRACEABILITY_20261112.md | Maps local grant/report model cases to canonical LOOP/CASE obligations; support only, no closure |
| P39_OD09_OD13_MODEL_COVERAGE_CROSSWALK_20261112.md | Static source/test coverage mapping for OD-09..OD-13; lifecycle, policy barrier and receipt gaps |
| P39_EXIT_OWNER_DECISION_REGISTER_20261108.md; EXIT_PROVENANCE_RESOLUTION_20261108.md; EXIT_PROVENANCE_STATIC_CONSISTENCY_AUDIT_20261108.md | Exit provenance and historical decision register |
| EXECUTION_BOUNDARY_DURABILITY_AND_EVIDENCE_RESEARCH_20261109.md; PWA_LOCAL_STORAGE_AND_RECOVERY_CONTRACT_20261109.md | Mobile/WASM, storage and recovery |
| GITHUB_PAGES_ORIGIN_ISOLATION_AND_LOCAL_DATA_SECURITY_20261109.md; PHONE_FIRST_EXECUTION_AND_RECOVERY_REDTEAM_20261109.md | Origin and phone-first security |
| PYODIDE_WORKER_CONTROL_CHANNEL_REDTEAM_20261110.md | Worker-channel threats; actual topology UNKNOWN |
| FULL_POWER_GAP_RESEARCH_20261112.md | Ranked execution, grant, storage and evidence research |
| RESEARCH_DELTA_AND_RED_TEAM_20261113.md | Five ranked gaps, primary-source delta, reuse/licence boundaries and red-team corrections |
| FULL_POWER_GAP_RESEARCH_20261114.md | Current-branch journal watermark/conflict attribution, signed-byte verification, relay fencing, lifecycle, browser recovery and report-v2 research delta |
| PAGES_READ_ONLY_SOURCE_AUDIT_20261112.md | Exact Pages source/deploy artifact comparison; live response remains unknown |
| ZERO_BUDGET_ORIGIN_OPTIONS_20261112.md | Supplemental $0 hosting-origin comparison; Cloudflare/Netlify research only, no provider selected |
| OPAQUE_ORIGIN_EXECUTION_PROTOCOL_20261112.md | Opaque-origin frame, MessageChannel, CSP, bounded I/O and teardown contract |
| BROWSER_ARTIFACT_STORAGE_RECOVERY_CONTRACT_20261112.md | Origin trust, staged artifact durability signals, eviction recovery and export contract |
| LIFECYCLE_TERMINATION_RECEIPT_ACCEPTANCE_20261112.md | Typed lifecycle, child/wrapper distinction, same-attempt termination and receipt acceptance contract |
| REPORT_PROJECTION_V2_MIGRATION_AND_ACCEPTANCE_20261112.md | Pinned report formatter defect, typed projection boundary and versioned migration/regression packet |
| GRANT_EVENT_ENVELOPE_AND_RELAY_CONTRACT_20261112.md | Versioned event envelope, atomic parity, relay fence and inbox acceptance contract |
| GRANT_EVENT_MODEL_ACCEPTANCE_PLAN_20261112.md | 33 deterministic model scenarios for parity, integrity, relay fencing and inbox/restore |
| P40 source/run set: P40_MODEL_ONLY_EXECUTION_PROTOCOL_20261110.md; P40_BOUNDED_MODEL_RUN_AUTHORIZATION_20261111.md; P40_EXECUTION_ATTEMPT_20261111.md; P40_SOURCE_PINNED_COVERAGE_AND_PAGES_ORIGIN_AUDIT_20261111.md | Exact-SHA model-only plan, approval, run record and coverage/origin audit |
| PR4_CONTINUITY_REFINEMENT_RECONCILIATION_20261109.md | PR #4 seven-file review; no owner action |
| VERDICT_EVIDENCE_EXIT_PROVENANCE_MATRIX_20261105.md; PROVIDER_NEUTRAL_RECIPE_AND_DURABLE_TASK_MANIFEST_PROPOSAL_20261105.md | Exit matrix and manifest proposal |
| CANONICAL_ACCEPTANCE_TRACEABILITY_20261029.md; OWNER_DECISION_REGISTER_20261029.md | LOOP/CASE traceability and earlier owner decisions |

## Issue #1 acceptance
ISSUE1_ACCEPTANCE_GAP_AND_EVIDENCE_CROSSWALK_20261204.md — Issue #1 acceptance, Pyodios/native comparator and actual-host gaps (S).
ISSUE1_T8_OWNER_DECISION_SEPARATION_AUDIT_20261205.md — separates baseline, version policy and golden-capture permission; no choices made (S).
ISSUE1_EXECUTABLE_HOST_SOURCE_AUDIT_20261204.md — audited tree has simulation/models, no executable host/API/adapter (S).
ISSUE1_HOST_NEUTRAL_VERTICAL_SLICE_GATE_MAP_20261204.md — host-neutral gate and staged acceptance; no stack selected (S).
ISSUE1_OWNER_DECISION_PACKET_20261204.md — candidate classes, proof boundaries and separate owner gates; no selection/authorization (S).
ISSUE1_SECURITY_EVIDENCE_AND_CLAIM_BOUNDARY_20261204.md — security controls, proof and claim boundaries; live NOT RUN/UNKNOWN (S).
ISSUE1_CANDIDATE_NEUTRAL_ZERO_BUDGET_ELIGIBILITY_GATE_20261204.md — conjunctive $0/capability gate; no candidate eligible (S).
ISSUE1_C0_OWNER_INPUT_AND_EVIDENCE_INTAKE_20261204.md — C0 target/cost/claim intake; unknown stays BLOCKED (S).
ISSUE1_SEMANTIC_REQUEST_ATTEMPT_PROVENANCE_TRACE_20261204.md — source-to-attempt/receipt/report lineage gaps; proposal, NOT RUN (S).
ISSUE1_REPORT_COPY_TRUTHFULNESS_REVIEW_20261204.md — report-byte binding and copy/ack truthfulness gaps; NOT RUN (S).
ISSUE1_RETENTION_LATENCY_FAILURE_PROVIDER_LIMITS_REVIEW_20261204.md — retention, measured latency and provider limits; criterion NOT SATISFIED (S).
ISSUE1_PRICING_ASSUMPTIONS_AND_RUN_COST_LEDGER_20261204.md — $0 assumptions and per-run/monthly cost ledger; NOT MEASURED (S).
ISSUE1_MOBILE_UI_PROCEED_NO_PROCEED_SYNTHESIS_20261204.md — defer broad UI; prioritize interoperability; demand UNKNOWN (S).

## First-run backend comparison
ISSUE1_OWNER_RUN_COMPARISON_PACKET_20261204.md — $0 finite Pyodide/WASM vs native CPython run packet; prepared, not authorization/evidence (S).
ISSUE1_FINITE_ERROR_FIXTURE_EXTENSION_20261204.md — separate deterministic finite syntax-error and runtime-exception fixture definitions; desk spec only, NOT RUN and not authorization (S).
ISSUE1_INTEGRATED_FINITE_SUITE_MATRIX_20261204.md — finite four-case suite, separate workspaces and evidence ledger; desk-only, NOT RUN (S).
FIRST_RUN_BACKEND_COMPARISON_20261203.md — desk comparison of Pyodide/WASM and native CPython; not hands-on (S).

CHATGPT_WP09_FIRST_EXECUTABLE_PROFILE_OWNER_DECISION_PACKET_20261207.md — A/B/D packet; C future capability.

## Device evidence
Device: PYODIOS_DEVICE_BASELINE_AND_HANDS_ON_PROTOCOL_20261106.md; PHONE_DEVICE_VALIDATION_RUNBOOK_20261112.md; Unit 128 audit. WP-09 Units 130–133 CHATGPT_WP09_BROWSER_EXECUTION_BOUNDARY_READINESS_AUDIT_20261207.md; CHATGPT_WP09_PRIVATE_MESSAGEPORT_PROTOCOL_CONSISTENCY_AUDIT_20261207.md; CHATGPT_WP09_EXECUTION_TRUST_MODEL_SCOPE_AUDIT_20261207.md.

## Research and review
COMPETITOR_FEATURE_AND_OPEN_SOURCE_REUSE_DEEP_DIVE_20261105.md; OPEN_SOURCE_REUSE_AUDIT_20261029.md; OPEN_SOURCE_CANDIDATE_DEEP_DIVE_20261101.md; GEMINI_OPEN_SOURCE_RESEARCH_REVIEW_20261101.md; REVDEV_POCKETCODE_CROSSWALK_INDEPENDENT_REVIEW_20261101.md (XL); POCKETCODE_TASK_EVIDENCE_RECOVERY_RESEARCH_20261106.md; PRODUCT_PATH_COMPARISON_DESK_REVIEW_20261101.md (XL); RESOURCE_CONTAINMENT_AND_TEARDOWN_EVIDENCE_REVIEW_20261101.md (XL); PYODIDE/MOBILE audits.

## History
RECONCILIATION_2026-11-07.md; CHATGPT_IOS_CONVERSATION_DETAIL_ERROR_RUNBOOK_20261106.md; CHAT_CONTINUITY_AND_MULTI_CHAT_OPERATING_PROTOCOL_20261106.md (superseded start-up); kit/ (templates/work kit). History files (large; read selectively).

ISSUE1_USER_DEMAND_VALIDATION_PLAN_20261204.md — exploratory behavioral validation protocol; NOT AUTHORIZED / NOT RUN (S).
ISSUE1_TASK_ATTEMPT_RECEIPT_INTEROPERABILITY_CONTRACT_20261204.md — conceptual identity/evidence model with reconciled T1–T9 gates; unresolved D-INT choices explicitly remain owner-gated, NOT IMPLEMENTED / NOT RUN (S).
ISSUE1_INTEROPERABILITY_CONFORMANCE_GAP_TEST_INVENTORY_20261204.md — source-pinned T1–T9 coverage/dependencies; Units 50/55 preserve T9 and clarify T7 payload/ack gaps; host proof separate (S).

ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md — T1–T9 proposed model-test plan plus active-branch exact test crosswalk; gaps in manifest/reservation, correction/currentness, report-byte binding and host proof; NOT RUN (S).

ISSUE1_INTEROPERABILITY_CONTRACT_DECISION_REGISTER_20261204.md — five OPEN owner decisions, risks/safe defaults and reconciled T5/T6/T8 prerequisite boundaries (S).

ISSUE1_INTEROPERABILITY_DECISION_EVIDENCE_TRACEABILITY_20261204.md — D-INT/T1–T9 matrix; Units 46/51/52/55 reconcile publication caller, idempotency, payload and acknowledgement gates (S).

ISSUE1_INTEROPERABILITY_OWNER_RESPONSE_PACKET_20261204.md — D-INT choices/source facts; Units 47/52/55/59/60 reconcile provenance, historical-source versus rendered-byte wording and publication/acknowledgement seams; choices unchanged (S).
ISSUE1_INTEROPERABILITY_OWNER_PACKET_AUDIT_20261204.md — owner-packet source audit; T1–T9 gates and delta procedure (S).
ISSUE1_DINT05_EVENT_TO_ARTIFACT_PROVENANCE_AUDIT_20261205.md; ISSUE1_DINT05_CROSS_DOCUMENT_CONSISTENCY_AUDIT_20261205.md; ISSUE1_DINT05_T9_SOURCE_TEST_OVERLAP_AUDIT_20261205.md; ISSUE1_DINT05_T9_EVIDENCE_TRACEABILITY_AUDIT_20261205.md — Units 48–51 provenance, parity and T9 method crosswalk; NOT RUN (S).

ISSUE1_T8_FORMAT1_SOURCE_BASELINE_20261204.md; ISSUE1_T8_HISTORICAL_CURRENT_COMPATIBILITY_WORDING_AUDIT_20261205.md; ISSUE1_T8_OWNER_PACKET_REGISTER_WORDING_AUDIT_20261205.md; ISSUE1_T8_CONFORMANCE_MATRIX_WORDING_AUDIT_20261205.md; ISSUE1_T8_BASELINE_SPEC_CROSSCHECK_20261205.md; ISSUE1_T8_ACTIVE_FORMATTER_TEST_DELTA_AUDIT_20261205.md; ISSUE1_T8_HISTORICAL_ACTIVE_FORMATTER_FULL_DIFF_AUDIT_20261205.md; ISSUE1_T8_OWNER_REGISTER_INVENTORY_CROSSCHECK_20261205.md; ISSUE1_T8_DIGEST_VALIDATION_EDGE_CASE_AUDIT_20261205.md; ISSUE1_T8_DIGEST_CLAIM_EVIDENCE_AUDIT_20261205.md; ISSUE1_T8_OWNER_COMPATIBILITY_RECONCILIATION_20261205.md; ISSUE1_T8_GOLDEN_ACCEPTANCE_WORDING_AUDIT_20261205.md; ISSUE1_DINT04_PUBLICATION_RECEIPT_SOURCE_AUDIT_20261204.md; AI_COLLAB/ISSUE1_DINT04_REPORT_MANIFEST_LINE_AUDIT_20261205.md — Units 58–71 T8 source/test/owner wording audits; bytes NOT CAPTURED (S).
ISSUE1_DINT05_ARTIFACT_PROVENANCE_RELEASE_AUDIT_20261204.md — artifact integrity/release model and host-proof gaps (S).
ISSUE1_DINT03_CURRENT_ATTEMPT_PROJECTION_HISTORY_AUDIT_20261204.md — source-pinned audit of the internal active-attempt selector, per-attempt stale-ID/fence rejection, sequence-ordered projection and unresolved cross-attempt current/history policy; T5 BLOCKED (S).
ISSUE1_DINT01_MANIFEST_CANONICALIZATION_VERSIONING_AUDIT_20261204.md — pinned audit of source/input digest serialization, ordering/name edge cases, optional receipt digest and missing reservation lineage; T1/T2/T6 BLOCKED (S).
ISSUE1_DINT02_ATTEMPT_REDELIVERY_CORRECTION_AUTHORITY_AUDIT_20261204.md — pinned audit of supplied IDs, outbox/coordinator new-attempt seam, same-attempt transport retry, receiver idempotency and missing correction/manifest lineage; T2/T3/T4/T6 BLOCKED (S).
ISSUE1_UNITS26_29_OWNER_DECISION_DELTA_AUDIT_20261204.md — Units 26–29 D-INT/T1–T9 dependency cross-audit; coordinator/manifest gaps and T9 duplicate guards (S).
ISSUE1_COORDINATOR_RECEIVER_COMPOSITION_TEST_COVERAGE_AUDIT_20261204.md — coordinator/store authorization, EffectId receiver and receipt-digest test map; T2/T3/T4/T6 composition gaps (S).

ISSUE1_DINT04_RECEIPT_REPORT_COMPOSITION_AUDIT_20261205.md — Unit 53 manifest→receipt→report trace; no end-to-end path (S).
ISSUE1_DINT04_REPORT_PUBLICATION_ACK_AUDIT_20261205.md — Unit 54 call-site trace; idempotency exists, payload identity/receiver acknowledgement absent (S).
ISSUE1_DINT04_CONTRACT_DECISION_REGISTER_CROSSCHECK_20261205.md — Unit 56 source-only cross-document audit; contract wording clarified, owner decisions and T7/T8 gates unchanged (S).

CHATGPT_G2_M135_MATRIX_EXACT_CASE_REVIEW_20261207.md — M135 matrix; U137–143 (S).
CHATGPT_G2_VERDICT_PROJECTION_SEQUENCE_AUDIT_20261207.md (U144); CHATGPT_G2_EVENT_JOURNAL_REQUIRE_FENCE_TYPE_AUDIT_20261207.md (U145); CHATGPT_G2_COORDINATOR_REPORT_OBSERVATION_STATE_AUDIT_20261207.md (U146); CHATGPT_G2_RELEASE_TRANSFER_PROGRESS_SCALAR_AUDIT_20261207.md (U147); CHATGPT_G2_ARTIFACT_WRITE_COMPLETE_BOOLEAN_AUDIT_20261207.md (U148); CHATGPT_G2_DISPATCH_CONTEXT_IDEMPOTENCY_TOKEN_AUDIT_20261207.md (U149); CHATGPT_G2_RELEASE_CANCELLATION_REASON_GUARD_AUDIT_20261207.md (U150); CHATGPT_G2_RELEASE_TRANSFER_GRANT_ID_GUARD_INVENTORY_AUDIT_20261207.md (U151); CHATGPT_G2_OUTBOX_EXPLICIT_ATTEMPT_SELECTOR_AUDIT_20261207.md (U152).

CHATGPT_G2_REPORT_PROJECTION_MALFORMED_JSON_SHAPE_AUDIT_20261207.md (U153); CHATGPT_G2_VERDICT_PROJECTION_MALFORMED_JSON_SHAPE_AUDIT_20261207.md (U154); CHATGPT_G2_REBUILD_EFFECT_MALFORMED_PAYLOAD_AUDIT_20261207.md (U155); CHATGPT_G2_JOURNAL_RECEIPT_SNAPSHOT_IDENTITY_AUDIT_20261207.md (U156); CHATGPT_G2_PUBLICATION_IDEMPOTENCY_KEY_AUDIT_20261207.md (U157); CHATGPT_G2_RECEIPT_REPLAY_JOURNAL_DRIFT_AUDIT_20261207.md (U158); CHATGPT_G2_REQUEST_MANIFEST_PUBLIC_VIEW_AUDIT_20261207.md (U159).
