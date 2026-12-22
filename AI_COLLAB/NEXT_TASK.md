# NEXT TASK — PocketCode

Updated 2026-12-21 after T3 model-only derivation. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. GitHub is the source of truth; refresh live HEAD before each continuation.

## Current priority — T6 model-only derivation

T1 report: `AI_COLLAB/CHATGPT_ISSUE1_T1_MODEL_ONLY_DERIVATION_20261213.md`.
T2 report: `AI_COLLAB/CHATGPT_ISSUE1_T2_MODEL_ONLY_DERIVATION_20261214.md`; blob `409a78ae6b816d1f4b77347a4184ae5720580e29`; checkpoint commit `70479d6b7535d2795f59f325f8a549ce6b337c96`.

T2 is complete at the abstract model level. D-INT-02A requires stable command/effect identities across an explicitly authorized rerun, a fresh coordinator-allocated attempt, typed authorization scoped to the exact command/effect and new attempt, and no new attempt for transport redelivery. Duplicate authorization replay, mismatch/missing authorization, prior-attempt attribution and coherent allocation are fail-closed/model invariants. Exact identifier grammar, authorization schema, single-use/idempotency representation, atomicity/storage/concurrency/recovery and wire bytes remain unspecified. No production coordinator is claimed.

Owner selections: D-INT-01 B (execution-context manifest with canonical bytes; any UNAVAILABLE field blocks dispatch); D-INT-02 A (authorized rerun creates a new attempt under same command/effect with typed authorization and coordinator-allocated identities; redelivery is not rerun); D-INT-03 A (newest authorized attempt is current; failures do not restore older attempts; unknown ordering is UNKNOWN); D-INT-04 4A A (historical format 1 baseline), 4B B (format 2 for incompatible changes), 4C DEFER (acknowledgement out of scope); D-INT-05 B (coordinator-measured, not authenticated; producer UNKNOWN; read-back and quarantine required).

Owner authorized model-only derivation for T1–T7 and the T9 extension, one unit per pass. This is not authorization to edit or execute tests. T8 is not authorized. No production implementation, migration, source/test edits, CI, deployment, provider workload, host work or spend. $0 only.

## Durable gates

- Issue #1 OPEN; seven acceptance criteria unchecked.
- WP-09 BLOCKED. D-INT selections do not prove host/provider/runtime acceptance.
- Preserve historical Pyodios artifact; never rerun.
- PR #2/#3/#4 untouched.
- Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13.
- Keep VERIFIED / INFERRED / UNKNOWN / NOT RUN distinctions. CI claims require run IDs.
- Maximum 6 commits / 25 GitHub calls per continuation; one unit per continuation; files under 1,500 words; no secrets.

## Completed context and queue separation

U243 Web MIDI API audit is complete (report commit `683d1ba5a2077f1f7175f1b72857cf0b1fbcd34e`). U244 remains paused backlog, not completed or discarded; it does not displace the owner-authorized T1–T7/T9 sequence.

**Completed:** T3 model-only derivation, report `AI_COLLAB/CHATGPT_ISSUE1_T3_MODEL_ONLY_DERIVATION_20261221.md`. It distinguishes transport redelivery/same-attempt reconciliation from explicitly authorized rerun/new-attempt allocation; changed-semantic-request classification remains bounded by unresolved D-INT-01B canonical manifest rules. Tests/CI NOT RUN; source/tests unchanged.

**Completed:** T4 model-only derivation, report `AI_COLLAB/CHATGPT_ISSUE1_T4_MODEL_ONLY_DERIVATION_20261221.md`. It separates correction-parent attempt lineage from same-attempt receipt predecessor lineage; A's evidence/artifacts remain A-bound and B requires its own evidence. Concrete correction-parent schema and typed authorization remain unresolved. Tests/CI NOT RUN; source/tests unchanged.

**Completed:** T5 model-only derivation, report `AI_COLLAB/CHATGPT_ISSUE1_T5_MODEL_ONLY_DERIVATION_20261221.md`. D-INT-03A is derived as a current-attempt selector over trusted authorized-attempt order, separate from per-attempt verdict/receipt/artifact projection. Newest authorized B remains current when A completes late; B failure or INCOMPLETE never restores A; unknown ordering remains UNKNOWN. Existing helper is per-attempt only and active outbox pointer is not durable selector proof. Tests/CI NOT RUN; source/tests unchanged.\n\n**Next:** T6 model-only derivation. Do not start T7 in the same continuation.
