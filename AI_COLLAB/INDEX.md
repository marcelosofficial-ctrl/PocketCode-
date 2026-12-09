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

Issue #1 interoperability and T8 research (Units 26–71): user-demand plan, task/attempt/receipt contract, T1–T9 conformance inventory/specification, owner decision register/response packet, DINT01–05 provenance and publication audits, T8 format-1 compatibility/digest evidence and cross-document reviews. These are desk audits; unresolved D-INT choices remain owner-gated, and T8 rendered bytes are NOT CAPTURED (S).

CHATGPT_G2_M135_MATRIX_EXACT_CASE_REVIEW_20261207.md (M135 matrix); Units 137–152 cover verdict/report scalars and journal, coordinator, receipt, dispatch and outbox guards; Units 153–155 malformed projections/rebuild; U156 snapshot identity; U157 publication key; U158 journal-drift replay; U159 manifest public view; U160 seed-head identity.

G2 audit records: CHATGPT_G2_REPORT_PROJECTION_MALFORMED_JSON_SHAPE_AUDIT_20261207.md; CHATGPT_G2_VERDICT_PROJECTION_MALFORMED_JSON_SHAPE_AUDIT_20261207.md; CHATGPT_G2_REBUILD_EFFECT_MALFORMED_PAYLOAD_AUDIT_20261207.md; CHATGPT_G2_JOURNAL_RECEIPT_SNAPSHOT_IDENTITY_AUDIT_20261207.md; CHATGPT_G2_PUBLICATION_IDEMPOTENCY_KEY_AUDIT_20261207.md; CHATGPT_G2_RECEIPT_REPLAY_JOURNAL_DRIFT_AUDIT_20261207.md; CHATGPT_G2_REQUEST_MANIFEST_PUBLIC_VIEW_AUDIT_20261207.md; CHATGPT_G2_RELEASE_GRANT_SEED_HEAD_IDENTITY_ORDER_AUDIT_20261207.md.

Units 161–176 audits: CHATGPT_G2_FAKE_OUTBOX_CONSUME_IDENTITY_GUARD_AUDIT_20261208.md; CHATGPT_G2_RELEASE_ARTIFACT_OPERATION_ALLOWLIST_AUDIT_20261208.md; CHATGPT_G2_REQUEST_MANIFEST_BYTEARRAY_SNAPSHOT_AUDIT_20261208.md; CHATGPT_G2_REPORT_CHECK_LIST_BOUNDARY_AUDIT_20261208.md; CHATGPT_G2_RELEASE_GRANT_PUBLIC_VIEW_SNAPSHOT_AUDIT_20261208.md; CHATGPT_G2_EVENT_JOURNAL_PUBLIC_COLLECTION_SNAPSHOT_AUDIT_20261208.md; CHATGPT_G2_FAKE_OUTBOX_PUBLIC_COLLECTION_SNAPSHOT_AUDIT_20261208.md; CHATGPT_G2_ADVANCE_RECEIPT_HEAD_VALIDATION_AUDIT_20261208.md; CHATGPT_G2_FAKE_OUTBOX_ACKNOWLEDGEMENT_LEASE_TIME_AUDIT_20261208.md; CHATGPT_G2_COMPLETE_RELEASE_TRANSFER_DIGEST_GUARD_AUDIT_20261208.md; CHATGPT_G2_STAGE_ARTIFACT_REPORTED_DIGEST_GUARD_AUDIT_20261208.md; CHATGPT_G2_RELEASE_GRANT_RECORD_PROGRESS_LEASE_TOKEN_AUDIT_20261208.md; CHATGPT_G2_MARK_OUTBOX_DELIVERED_IDENTITY_GUARD_AUDIT_20261208.md; CHATGPT_G2_SAMPLE_HANDOFF_CHECKER_INDIRECT_MUTATION_AUDIT_20261208.md; CHATGPT_G2_DISPATCH_AUTHORITY_EXACT_BOOLEAN_AUDIT_20261208.md. M161–M175 are owner-gated proposals only; no source/test edits or runs. G2 remains unauthorized.

CHATGPT_G2_MOBILE_PREVIEW_COOKIE_PERSISTENCE_GUARD_AUDIT_20261208.md — Unit 176: cookie-write persistence gap in mobile preview static checker; M176-01 owner-gated, no edits/runs.

CHATGPT_G2_MOBILE_PREVIEW_CACHE_OPFS_PERSISTENCE_GUARD_AUDIT_20261208.md — Unit 177: CacheStorage/OPFS persistence APIs are outside the mobile preview checker guard; M177-01 owner-gated, no edits/runs.


`CHATGPT_G2_MOBILE_PREVIEW_WINDOW_NAME_PERSISTENCE_GUARD_AUDIT_20261208.md` — Unit 178: same-context `window.name` reload-persistence checker gap; M178-01 owner-gated, no edits/runs.


`CHATGPT_G2_EVENT_JOURNAL_ADVANCE_FENCE_IDENTITY_AUDIT_20261208.md` — Unit 179: direct `advance_fence` identity-guard and rejection-atomicity coverage gap; M179-01 owner-gated, no edits/runs.

CHATGPT_G2_MOBILE_PREVIEW_HISTORY_STATE_PERSISTENCE_GUARD_AUDIT_20261208.md — Unit 180: History API session-history state persistence is outside the mobile-preview inline-script guard; M180-01 owner-gated, no edits/runs.


CHATGPT_G2_EXECUTION_PROJECTION_SIGNAL_NUMBER_GUARD_AUDIT_20261208.md — Unit 181: direct `signal_terminated` malformed-signal and exit-code exclusion test gap; M181-01 owner-gated, no edits/runs.


CHATGPT_G2_EXECUTION_PROJECTION_EXIT_PROVENANCE_TEXT_GUARD_AUDIT_20261208.md — Unit 182: missing malformed ExitObservation.producer/.kind text-guard regressions; M182-01 owner-gated, no edits/runs.


CHATGPT_G2_REPORT_DURATION_FINITE_VALUE_POLICY_AUDIT_20261208.md — Unit 183: duration_seconds accepts positive infinity while NaN/negative infinity fall back to unknown; M183-01 records the unresolved finite-domain/invalid-value owner decision. No edits/runs.


CHATGPT_G2_REPORT_NOTES_TRUNCATION_VISIBILITY_AUDIT_20261208.md — Unit 184: report formatter silently omits notes after the first 20; no notes truncation indicator or focused test. M184-01 proposes explicit omission disclosure and boundary tests, owner-gated; no edits/runs.


CHATGPT_G2_PUBLICATION_DESTINATION_TIMESTAMP_GUARD_AUDIT_20261208.md — Unit 185: publish_report() destination and observed_at_ms guard coverage gaps; M185-01 proposes malformed destination, negative/noninteger time and zero-boundary tests, owner-gated; no edits/runs.

`CHATGPT_G2_COORDINATOR_LIVE_OBSERVATION_LEASE_GUARD_AUDIT_20261208.md` — Unit 186: shared coordinator observation-lease guard; malformed fence/time, missing-attempt, pre-dispatch and no-mutation test gaps; M186-01 owner-gated, no edits/runs.

`CHATGPT_G2_FAKE_OUTBOX_MARK_TERMINAL_TRANSITION_COVERAGE_AUDIT_20261209.md` — Unit 187: mark_terminal() accepted-state matrix and rejected-state/no-mutation test gap; M187-01 owner-gated, no edits/runs.
