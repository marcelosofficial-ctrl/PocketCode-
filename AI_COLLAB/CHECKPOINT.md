DONE: Completed Unit 19 — Issue #1 deterministic interoperability test specification.

Created `AI_COLLAB/ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md` (1,087 words; source commit `38d5740288fd4d9667c285694e1c940910467e68`) and indexed it (INDEX commit `a2d776b58aa44f2a5d7c82d69b187474786c94aa`).

The design-only specification orders nine future deterministic model-test cases:
1. Manifest canonicalization golden vectors and schema-version separation.
2. Attempt reservation bound to exact manifest/effect.
3. Transport redelivery reuses attempt; explicit user rerun gets a new attempt.
4. Correction lineage creates a new attempt while preserving prior evidence.
5. Reverse completion cannot displace the current attempt projection.
6. Receipt rejects missing/mismatched reserved manifest.
7. Publication binds exact report bytes, digest/length, receipt revision and key.
8. Format-1 golden bytes and verdict-precedence compatibility.
9. Artifact/attempt/receipt association negative matrix.

It first identifies five prerequisite decisions and marks dependent tests blocked until settled. It distinguishes pure model assertions from provider/host/durable-storage/containment/clipboard/recipient proof. Existing artifact tests are already strong; future work should extend only confirmed gaps.

Status: design only; NOT IMPLEMENTED / NOT RUN. No code/tests edited or executed, no CI/device action, schema freeze, report migration, architecture selection, spend or canonical acceptance changes. Issue #1 remains OPEN; C0 BLOCKED / INCOMPLETE. Preserve Pyodios artifact/no-rerun, PR #2/#3/#4 and all LOOP/CASE/D/OD identifiers.

Next: Unit 20 — concise owner-decision register and dependency map for manifest canonicalization, attempt/correction authority, current projection, report payload/key semantics and artifact provenance. Record exact decisions, dependent tests, compatibility risks and safe BLOCKED defaults. Do not make owner decisions.
