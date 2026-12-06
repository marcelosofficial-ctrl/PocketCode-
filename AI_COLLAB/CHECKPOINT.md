DONE: Unit 68 — audited T8 digest claims and separated test assertions, formatter-source behavior and golden-byte evidence.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Starting HEAD: bc71eb43ccd6311c4a78753d01584ef917ec8ddf
Unit 68 content commit: 620389e1514b479e7a4ff5a8eded49e0237ce2cd
Checkpoint: this file is committed with the final Unit 68 continuity update.

Evidence:
- Active formatter blob a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205; active report tests blob 94769a987c4981e20f423b400e01b3eeae8dde78; T8 spec blob 59ebb9c10dd2305782722dd12e71fb84815d087e (updated crosswalk).
- Tests assert one valid lowercase 64-hex value, missing-key unknown, and one malformed-string invalid/non-echo case.
- Source additionally maps explicit None/empty to unknown and other ordinary invalid values to invalid; these are not separately asserted. Validation is lexical, not digest computation or provenance.
- No test asserts complete report bytes. Exact T8 rendered bytes NOT CAPTURED; golden acceptance BLOCKED pending owner-approved compatibility target.
- Added ISSUE1_T8_DIGEST_CLAIM_EVIDENCE_AUDIT_20261205.md and clarified the T8 deterministic-spec crosswalk.

Gates unchanged:
- D-INT-04 A/B/C remain unselected; T7 BLOCKED.
- Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.
- No format/migration/payload/key/acknowledgement/verdict/acceptance policy selected or changed.
- No code/tests/workflows/issues/PRs changed. Formatter/tests, CI, device and host NOT RUN.
- Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4.

Next: Unit 69 — compare remaining active format-1 formatter behavior with the historical pinned source; classify source-level deltas without rendering or capturing bytes.
