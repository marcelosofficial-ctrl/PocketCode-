DONE: Completed Unit 18 — Issue #1 interoperability conformance gap/test inventory.

Created `AI_COLLAB/ISSUE1_INTEROPERABILITY_CONFORMANCE_GAP_TEST_INVENTORY_20261204.md` (1,126 words; source commit `6395eb0e29ec7bcd4cc50ec40da7a6000458c067`) and indexed it (INDEX commit `17b4064744b41fe0d5b14de19ce2be7bc3342a71`).

The source-only inventory inspects exact active-branch source/test assertions for:
- Manifest digest/order and optional receipt digest binding.
- Ambiguous dispatch reconciliation and distinction from a genuinely new attempt.
- Receipt revisions, predecessor constraints and immutable historical values.
- Attempt mismatch/fencing and reverse-order result limitations.
- Publication idempotency versus missing exact report-byte identity.
- Artifact integrity, receipt membership, authorization and release-grant model.
- Report format 1 behavior and missing golden compatibility fixture.

Key conclusions: existing model tests cover meaningful slices, but manifest→attempt→receipt binding, cross-attempt correction lineage, explicit A/B current-view isolation, and receipt→exact report-byte publication identity remain unproven at model level. Receipt revision and artifact/release tests are stronger, but in-memory and caller-input based. Pure tests cannot establish real provider authority, durable atomicity, containment, fresh external authorization, mobile clipboard behavior or recipient acknowledgement.

Status: source-only inspection; NOT IMPLEMENTED / NOT RUN. No tests/CI/device actions, code/workflow/canonical acceptance/PR changes, migration, spend or architecture selection. Issue #1 remains OPEN; C0 BLOCKED / INCOMPLETE. Preserve Pyodios artifact/no-rerun, PR #2/#3/#4 and all LOOP/CASE/D/OD identifiers.

Next: Unit 19 — source-only deterministic interoperability test specification, defining preconditions, operation sequences, expected invariants, source seams and compatibility guards for Unit 18's missing model tests. Separate model behavior from adapter/host proof. No implementation or execution.
