DONE: Unit 21 — Issue #1 interoperability decision-to-evidence traceability matrix.

Created `AI_COLLAB/ISSUE1_INTEROPERABILITY_DECISION_EVIDENCE_TRACEABILITY_20261204.md` (1,455 words; source commit `b9cc38e9b5bad4a2e4dd0f7bd0b2b613d9ab46da`) and indexed it (INDEX commit `9564ab02331db2d4baeba7bf4044b5023b557d55`).

The matrix maps each OPEN D-INT-01..05 decision to Unit 17 contract sections, current source fields/functions, named existing tests, blocked Unit 19 T-cases, canonical LOOP/CASE/OD obligations, minimum owner answer/evidence and dependency order. It identifies overlapping coverage and avoids duplicating existing dispatch, receipt-revision, report-verdict and artifact-integrity tests. It distinguishes the read-only format-1 baseline (safe to capture without migration) from T7 payload/key semantics (blocked).

Source reviewed: request_manifest.py, dispatch_reconciliation.py, report_contract.py, Issue #1 canonical acceptance and OD-01..13 register; prior source-pinned receipt/test inventory used for receipt seams and named tests.

No owner decisions inferred/made. No code/tests/workflows/acceptance IDs/PRs/report format changed. No tests/CI/device actions, installation, account, workload, deployment or spend. Status NOT IMPLEMENTED / NOT RUN. Issue #1 OPEN; seven acceptance criteria unchecked; C0 BLOCKED / INCOMPLETE. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4.

Next: Unit 22 — prepare an answer-ready D-INT-01..05 owner decision packet. Show irreducible alternatives/consequences, group related choices, map answers to authorized downstream changes/tests, and separate owner choices from source-verifiable facts. No default selection or implementation.
