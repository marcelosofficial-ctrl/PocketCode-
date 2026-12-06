# Unit 63 — Active T8 formatter/test delta audit

**Scope:** Compare the active T8 formatter and tests with their exact historical pins and the deterministic T1–T9 specification. Source-only; no test or formatter execution.

## Source comparison

Historical source revision: commit `1b0e8fa422a290a62989d60bfeb610ec8a788d4b`.
- Historical `scripts/report_contract.py`: `2459137b6f8d4b6bfadd6218e5a9bd92e75b0817`.
- Historical `scripts/test_report_contract.py`: `85109f056009d65a274e9306deb39b68e1fefbd2`.

Active branch blobs at Unit 63 start HEAD `3a443ed071b3cd3bad67700eac473a0807691ead`:
- Formatter: `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`.
- Tests: `94769a987c4981e20f423b400e01b3eeae8dde78`.
The active prefixes match the deterministic specification's active crosswalk. Historical pins remain unchanged.

## Exact implementation delta

The formatter adds `re`, a lowercase 64-hex SHA-256 full-match pattern, and handling for caller-supplied `request_manifest_sha256`:
- absent, `None`, or empty string → `unknown`;
- lowercase 64-hex string → digest is rendered;
- other values, malformed strings and uppercase hex → `invalid` (source-level behavior; not separately tested for every category).

It inserts `Request manifest: ...` immediately after Run ID and before Verdict. The report still labels itself `Report format: 1`. The historical formatter had no manifest line. Review of the diff shows verdict classification, simulated handling, field escaping, output/check/file bounds, truncation and remaining report sections unchanged.

The active test file adds two methods:
1. valid digest is displayed while supplied `source` and `script` text is not echoed;
2. absent digest renders `unknown`, malformed source-like digest renders `invalid` and is not echoed.

The existing verdict, simulated, empty/unavailable output, multiline escaping and bounds tests are unchanged. Static method inventory is 14 methods in the active file versus 12 historically; this is not an execution result. The new tests do not individually exercise uppercase hex, empty-string, or non-string digest inputs.

## T8 compatibility interpretation

The additive manifest line changes the rendered bytes relative to the pinned historical formatter while retaining the format-1 label. This establishes a source-level byte-shape delta only. It does **not** establish whether the additive field is compatible, incompatible, or an authorized revision of format 1. That acceptance target remains an owner decision. The deterministic T8 row now states this explicitly instead of implying the historical byte shape and active source are identical.

The digest is read from an arbitrary caller mapping. These tests do not prove that it is bound to a receipt, a publication attempt, exact rendered bytes, a copied payload or recipient acknowledgement. No end-to-end report/receipt path is established by this delta.

## Disposition and gates

- Historical source pins: RECORDED and unchanged.
- Active formatter/test pins: separately recorded and verified.
- Exact rendered bytes / golden fixture: NOT CAPTURED / NOT CREATED.
- T8 golden compatibility acceptance: BLOCKED pending owner-approved compatibility target and representative inputs, plus separate authorization for capture/fixture/test action.
- D-INT-04 A/B/C remain unselected; T7 BLOCKED; T8 golden BLOCKED; Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.
- No verdict precedence, format, migration, payload/key contract, acknowledgement policy or acceptance gate selected or changed.
- No code, tests, workflows, issues or PRs changed. Formatter/tests, CI, device and host NOT RUN. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13.
