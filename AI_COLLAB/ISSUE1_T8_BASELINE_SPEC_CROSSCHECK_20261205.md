# Unit 62 — T8 historical baseline and deterministic test-spec cross-check

**Scope:** Source-only review of the historical format-1 source inventory and deterministic T1–T9 specification at branch HEAD `1f83c5bc580db9cc90e5c6d76c7e93375ded2d1f`. No formatter/test execution.

## Findings

1. **Historical inventory wording:** The baseline described the pinned formatter and test file as “current,” which could be mistaken for active-branch source. Clarified both as behavior/files at the pinned historical revision. No historical pin changed.
2. **Deterministic-spec active T8 pins:** The T8 active-source crosswalk incorrectly repeated the historical formatter/test blob prefixes (`2459137b` / `85109f05`) as active pins. Re-fetched both files at the audited branch HEAD: formatter `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`; tests `94769a987c4981e20f423b400e01b3eeae8dde78`. Corrected only the active crosswalk prefixes. This preserves the historical baseline pins and makes the two revision scopes explicit.
3. **T8 authorization boundary:** The deterministic specification already states that historical pins are recorded, rendered bytes remain NOT CAPTURED, golden assertions are owner-gated, and exact-byte fixtures require owner approval plus separate authorization. Its execution order preserves the historical pins and does not authorize capture, fixture creation, test edits or execution. No wording change was needed there.
4. **Fixture semantics:** Proposed T8 vectors and fixture dimensions are design inventory only, not normative expected outputs. The spec retains format 1, existing verdict precedence, and CASE-04 semantics; it does not promote helper tests into golden compatibility proof.

## Reconciled status

- Historical commit: `1b0e8fa422a290a62989d60bfeb610ec8a788d4b`.
- Historical formatter/test/spec blobs remain `2459137b6f8d4b6bfadd6218e5a9bd92e75b0817`, `85109f056009d65a274e9306deb39b68e1fefbd2`, and `c7be681385f542255b292805f6d080170c784b7d`.
- Active formatter/test blobs are separately identified in the deterministic spec; no historical pin was refreshed or replaced.
- Exact rendered format-1 bytes: NOT CAPTURED / NOT RUN.
- Golden compatibility acceptance: BLOCKED pending owner-approved compatibility target and representative inputs; any capture/fixture/test action also requires separate authorization.
- D-INT-04 A/B/C remain unselected; T7 BLOCKED; T8 golden BLOCKED; Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.

No owner decision, format, migration, payload/key contract, acknowledgement policy, verdict precedence or acceptance gate changed. No code, tests, workflows, issues or PRs changed. Formatter/tests, CI, device and host NOT RUN. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13.
