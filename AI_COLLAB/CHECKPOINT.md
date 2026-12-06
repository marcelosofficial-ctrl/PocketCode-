DONE: Unit 64 — additive format-1 field reconciled across owner response packet, decision register and conformance inventory.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Unit 64 starting HEAD: 887a05b38ef13ae3f5016eb3c75a5497c563dd9a

Cross-check:
- Owner response packet D-INT-04 now explicitly records that active format 1 adds a caller-mapping `Request manifest:` line while retaining the `Report format: 1` label.
- Decision register D-INT-04 and its existing-semantics summary now explicitly describe the additive field.
- Conformance inventory already accurately records the field, lexical validation, placeholders and limits of the two added tests; no edit was needed there.
- The field is caller-supplied mapping data, not proof of receipt, publication payload, copied-byte or receiver binding.
- Historical source pins are not active rendered bytes. Exact rendered bytes remain NOT CAPTURED; no golden fixture exists.

Status: D-INT-01..05 remain OPEN; D-INT-04 A/B/C unselected; T7 BLOCKED; T8 golden acceptance BLOCKED pending owner-approved compatibility target and separate authorization for capture/fixture/test action. Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.

No compatibility policy, format/migration, payload/key contract, acknowledgement policy, verdict precedence or acceptance gate changed. No code, tests, workflows, issues or PRs changed. Formatter/tests, CI, device and host NOT RUN. PR #2/#3/#4 untouched. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13.

Unit 64 audit/continuity commit: 0bdd7ca3646ab2f1ecd05508de1e231c2744090a.

Next: Unit 65 — audit active formatter digest-validation edge cases against report tests and deterministic T8 spec; source-only, no test execution.
