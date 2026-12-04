DONE: Completed provider-neutral task/attempt/receipt interoperability contract.

Created and indexed `AI_COLLAB/ISSUE1_TASK_ATTEMPT_RECEIPT_INTEROPERABILITY_CONTRACT_20261204.md` (1,467 words; source commit `b9eb2773e1d737b02071921b7ef11ac5f7b982fd`).

The proposal:
- Preserves distinct CommandId, EffectId, RequestManifest, DispatchAttemptId, ExecutionId, ObservationSequence, ResultReceiptId/revision, ArtifactId/object version and PublicationAttemptId identities.
- Defines manifest contents, lifecycle bindings, transport retry vs new execution, semantic correction, ambiguous acknowledgement reconciliation and reverse-order completion isolation.
- Separates execution verdict, overall job/evidence disposition, artifact disposition and report publication.
- Requires immutable receipt revisions, exact artifact identity, future exact report-byte-to-receipt binding and recipient acknowledgement only when observed.
- Maps LOOP-01/07/08/09/11, CASE-12/13/16, CASE-04 and OD-09..13 without changing canonical meaning.

Current gaps are explicit: request_manifest.py does not yet bind schema/entrypoint/runtime/policy or command/effect/attempt; receipt manifest digest is optional; PublicationAttempt lacks explicit PublicationAttemptId and report payload digest/length; publish_report accepts caller-supplied success. These are documented model gaps, not production-host defects.

Status: NOT IMPLEMENTED / NOT RUN. No source/test/workflow/canonical acceptance/PR changes, tests/CI, device actions, installations, accounts, workloads, deployments, spend or architecture selections. Issue #1 remains OPEN; C0 BLOCKED / INCOMPLETE. Preserve Pyodios artifact/no-rerun, PR #2/#3/#4 and all LOOP/CASE/D/OD identifiers.

Next: source-only interoperability conformance gap/test inventory mapping contract invariants to existing source/tests, and separating missing deterministic model tests from adapter/host proof. Cover manifest, attempt/retry/correction, reverse-order completion, receipt revision, exact report bytes, artifact/release and format-1 compatibility. No implementation, tests, migration or live proof.
