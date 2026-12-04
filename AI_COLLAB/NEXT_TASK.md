# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed — Issue #1 interoperability conformance gap/test inventory

Created/indexed `AI_COLLAB/ISSUE1_INTEROPERABILITY_CONFORMANCE_GAP_TEST_INVENTORY_20261204.md` (1,126 words; source commit `6395eb0e29ec7bcd4cc50ec40da7a6000458c067`; index commit `17b4064744b41fe0d5b14de19ce2be7bc3342a71`). Inspected active-branch manifest, dispatch reconciliation, execution projection, fake coordinator, receipt/artifact/release and report helpers plus their tests. Maps exact existing assertions against each contract invariant, missing deterministic model tests, and adapter/host-only proof. Principal cross-layer gaps: manifest→attempt→receipt binding; correction lineage; A/B reverse-order current-view isolation; receipt→exact report-byte publication identity; format-1 golden compatibility. Existing receipt revision and artifact/release model coverage is materially stronger but remains in-memory/caller-input model evidence. No code/tests changed; no test/CI/device execution. NOT RUN.

## Next unit

Unit 19: prepare a source-only deterministic interoperability test specification from Unit 18's gaps. For each proposed test, define preconditions, operations/interleaving, expected invariant, source seam and compatibility guard; order prerequisite contract decisions before test cases. Explicitly separate testable model behavior from adapter/host acceptance. No implementation, test edits/execution, schema freeze, report-v2 migration, provider/runtime/storage/transport/host selection or live proof. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. Issue #1 remains OPEN.
