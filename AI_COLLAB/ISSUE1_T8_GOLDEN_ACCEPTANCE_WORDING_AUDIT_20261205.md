# Unit 71 — T8 golden-acceptance wording audit

**Scope:** Source-only cross-check of the deterministic T8 acceptance row against historical format-1 source inventory, active formatter/tests and Unit 70 owner-compatibility reconciliation. No formatter execution, output capture, golden fixture, test edit or owner decision.

## Evidence refreshed

- Historical baseline commit: `1b0e8fa422a290a62989d60bfeb610ec8a788d4b`; formatter `2459137b6f8d4b6bfadd6218e5a9bd92e75b0817`; tests `85109f056009d65a274e9306deb39b68e1fefbd2`.
- Active formatter blob remains `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`; tests remain `94769a987c4981e20f423b400e01b3eeae8dde78`.
- Active formatter emits `Request manifest:` on every report under unchanged `Report format: 1`; it appears between Run ID and Verdict, and absent digest renders `unknown`.
- Active tests check representative fields, including presence of a valid manifest digest and source non-disclosure. They do not assert the complete historical or active byte sequence.
- Historical pins identify source, not executed output. No captured byte fixture or owner-approved compatibility target exists.

## Finding

The T8 phrase “Exact legacy bytes/marker stable” is not currently an executable acceptance oracle. Active output has a known structural addition relative to the historical formatter, while the owner has not selected whether the additive field is accepted within format 1, requires a new format identifier, or should be handled another way. Source pins cannot resolve that policy, and substring tests do not establish byte equality.

Reworded the T8 row: historical bytes are a candidate baseline only; byte equality must not be asserted until the owner selects the compatibility target. Verdict precedence, escaping and bounds remain preservation properties, not proof of byte-for-byte compatibility.

## Disposition

- Specification-clarity correction only; no format decision or migration.
- D-INT-04 A/B/C remain unselected; T7 remains BLOCKED.
- Exact T8 bytes NOT CAPTURED; golden acceptance BLOCKED pending owner target and separate authorization.
- No source, test, workflow, issue or PR changed; formatter/tests/CI/device/host NOT RUN.
- Issue #1 OPEN; C0 BLOCKED / INCOMPLETE. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13 and PR #2/#3/#4.
