# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed — Issue #1 provider-neutral task/attempt/receipt interoperability contract

Added/indexed `AI_COLLAB/ISSUE1_TASK_ATTEMPT_RECEIPT_INTEROPERABILITY_CONTRACT_20261204.md` (1,467 words; source commit `b9eb2773e1d737b02071921b7ef11ac5f7b982fd`). Consolidates identity, semantic manifest, dispatch reservation, observation authority/order, projection, immutable receipt revisions, artifact lifecycle, publication, retries, correction lineage and recovery. Maps current model fields and LOOP/CASE obligations. It explicitly records that the current request manifest is partial, receipts only optionally bind its digest, and publication lacks explicit PublicationAttemptId and exact report-byte binding. This is conceptual only: NOT IMPLEMENTED / NOT RUN. No schema freeze, migration, architecture selection, source/test changes or CI.

## Next unit

Prepare a source-only interoperability conformance gap/test inventory. Map each contract invariant to existing source symbols and tests; separate deterministic model tests that are absent from host/adapter acceptance that pure tests cannot prove. Cover manifest canonicalization/versioning, retry versus new attempt, correction lineage, manifest-to-attempt/receipt binding, reverse-order result isolation, receipt revisions, exact report-payload publication identity, artifact/release binding and format-1 compatibility. Preserve all canonical IDs and current behavior. No code/tests changed, report-v2 migration, provider/runtime/storage/transport/host selection or live proof. Issue #1 remains OPEN.
