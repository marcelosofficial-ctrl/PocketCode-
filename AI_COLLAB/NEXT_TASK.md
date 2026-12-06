# NEXT TASK — PocketCode

Updated 2026-12-05. Active branch: pocketcode-ai-workflow-director-research-2026-10-28. Fetch live HEAD before work.

## Completed — Unit 53: receipt-to-report manifest propagation trace

At audited HEAD 7a2724a72066cb80eccf829c1923becde9266bca, pinned request_manifest.py, result_receipts.py, fake_coordinator.py, report_contract.py and focused tests. build_request_manifest computes/exposes a digest; create_receipt can optionally bind it into the receipt fingerprint; the only non-test caller, FakeCoordinator.create_result_receipt, does not accept or forward it. format_report accepts a mapping, not a receipt; report tests pass hand-built mappings. These capabilities are disconnected. Exact report bytes, publication payload identity and receiver acknowledgement remain unestablished. Added/indexed ISSUE1_DINT04_RECEIPT_REPORT_COMPOSITION_AUDIT_20261205.md. No code/test changes or execution.

## Completed — Unit 54: publication call-site and acknowledgement audit

At HEAD 3080265ef034d93d6b9e52dc9a293d5dbc92fb09, inspected all 21 scripts Python files. Only production occurrence is ResultReceiptStore.publish_report; callers are direct store tests and one fake-coordinator integration test. It records receipt ID/destination/outcome/time/key, but no report bytes, format, payload digest/length, receipt revision or receiver acknowledgement. Formatter remains a separate mapping→string seam; no caller publishes its output. Attempt idempotency exists; payload identity and recipient acknowledgement do not. T7 remains BLOCKED; exact format-1 bytes/golden remain NOT CAPTURED. Audit indexed. NOT RUN.

## Completed — Unit 55: D-INT-04 publication evidence reconciliation

Reconciled Unit 54 against the owner response packet, decision/evidence matrix and T1–T9 inventory. All now distinguish receipt+destination+key attempt replay (outcome/time fingerprint) from exact payload identity and recipient acknowledgement. Added the sole production API signature and coordinator integration test: it records caller-supplied clipboard failure/replay/success but never renders/passes report bytes. Reconciliation commit: 83c2d1ec32fdd93079d3a37698a932e9ecbecd1a. T7 remains BLOCKED; T8 exact bytes/golden remain NOT CAPTURED and golden acceptance remains owner-gated. No policy, code, test or gate changes; NOT RUN.

## Completed — Unit 56: D-INT-04 contract/register cross-check

Cross-checked contract and decision register against owner packet, matrix, T1–T9 inventory, T8 baseline and Units 53/54 source audits. Current publication behavior and all owner gates align. Clarified two proposal phrases in the contract: exact-byte identity remains owner-undecided; acknowledgement evidence semantics apply only if acknowledgement is in scope. No format, key scope, acknowledgement policy or gate selected. Audit: ISSUE1_DINT04_CONTRACT_DECISION_REGISTER_CROSSCHECK_20261205.md. T7 BLOCKED; T8 exact bytes NOT CAPTURED/golden BLOCKED; D-INT-04 OPEN. NOT RUN.

## Completed — Units 57–64: T8 baseline and owner-decision reconciliation

Revalidated historical formatter/test/spec pins at `1b0e8fa`, distinguished that source snapshot from active-branch drift, and reconciled T8 wording across baseline, spec, inventory, matrix, contract, owner packet and decision register. The active formatter adds caller-supplied `Request manifest:` while retaining the format-1 label; compatibility remains unresolved. Exact rendered bytes are NOT CAPTURED; golden acceptance remains owner-gated. D-INT-04 choices and T7/T8 gates unchanged. Source-only; NOT RUN. Individual audit notes and pins are indexed.

## Completed — Unit 65: active report-manifest digest edge-case audit

At HEAD 75cd8c87efcf67d1a0864ae6c53c7ebf20601ee0, inspected formatter blob a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205 and report-test blob 94769a987c4981e20f423b400e01b3eeae8dde78. The lowercase 64-hex valid value, absent key and one malformed source-like string are tested. Explicit None, empty string, uppercase hex, wrong lengths, non-hex characters, whitespace/newline and non-string values are not separately tested. Updated the T8 active crosswalk to state tested and untested classes. Audit: ISSUE1_T8_DIGEST_VALIDATION_EDGE_CASE_AUDIT_20261205.md. Lexical validation is not digest provenance; exact format-1 bytes remain NOT CAPTURED and golden acceptance remains owner-gated. No tests executed; NOT RUN.

## Completed — Unit 66: digest-validation coverage reconciliation

Compared the Unit 65 formatter/test audit with the conformance inventory and D-INT-04 matrix row. Both now distinguish actual assertions from source-derived behavior: tests cover one valid lowercase 64-hex value, a missing key returning `unknown`, and one malformed string returning `invalid` without echo. Explicit `None`, empty string, uppercase, wrong length, non-hex, whitespace/newline and non-string classes are not separately asserted. No parameterized coverage or test execution is claimed. Exact T8 bytes remain NOT CAPTURED; golden acceptance remains owner-gated. D-INT-04 A/B/C, T7 and T8 gates unchanged; NOT RUN.

## Completed — Unit 67: owner packet/register digest coverage

Aligned D-INT-04 owner packet/register with the formatter audit and Unit 66 inventory/matrix. Tests cover one valid lowercase 64-hex digest, missing-key `unknown`, and one malformed-string `invalid`/non-echo. `None`, empty, uppercase, wrong length, non-hex, whitespace/newline and non-string classes lack separate assertions. Lexical validation is not provenance. No execution, byte capture or compatibility decision.

D-INT-04 A/B/C remain unselected; T7 BLOCKED; T8 bytes NOT CAPTURED and golden acceptance BLOCKED pending owner target. NOT RUN.

## Completed — Unit 68: T8 digest claim evidence separation

Audited active formatter `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`, report tests `94769a987c4981e20f423b400e01b3eeae8dde78` and deterministic T8 spec `ee26222a42e6e9177f927bd56365397a85b03099` at HEAD `bc71eb43ccd6311c4a78753d01584ef917ec8ddf`. Tests assert one valid lowercase 64-hex value, missing-key `unknown`, and one malformed-string `invalid`/non-echo case. Source additionally maps explicit None/empty string to `unknown`, and other ordinary invalid values to `invalid`; those branches lack separate assertions. The formatter validates lexical shape only, does not compute or provenance-bind the digest, and emits an additive line under `Report format: 1`. No test asserts complete rendered bytes; the T8 golden fixture/approved target remain absent. Added/indexed `ISSUE1_T8_DIGEST_CLAIM_EVIDENCE_AUDIT_20261205.md` and clarified the T8 crosswalk. No source/test edits or execution; NOT RUN.

D-INT-04 A/B/C remain unselected; T7 BLOCKED; exact T8 bytes NOT CAPTURED and golden acceptance BLOCKED pending owner-approved target. Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.

## Next unit — Unit 69

Compare remaining active format-1 formatter behavior with the historical pinned source; classify source-level deltas without rendering or capturing bytes.


## Completed — Unit 69: full historical/active format-1 formatter source comparison

Compared the complete historical formatter/test blobs at commit `1b0e8fa422a290a62989d60bfeb610ec8a788d4b` with the active branch blobs at starting HEAD `d6266adcc09344ef349dd94b6af10d6ff89dd67d`. Historical pins: formatter `2459137b6f8d4b6bfadd6218e5a9bd92e75b0817`, tests `85109f056009d65a274e9306deb39b68e1fefbd2`. Active pins: formatter `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`, tests `94769a987c4981e20f423b400e01b3eeae8dde78`.

A full line-level comparison found only additions in the formatter: `re` import, lowercase 64-hex regex, caller-mapping digest classification and the `Request manifest:` output line. No historical formatter lines were removed or modified; verdict classification, status normalization, simulated handling, escaping, bounds, truncation, sections and LF joining are unchanged. The new line is emitted for every report, with `unknown` when no digest is supplied, and is inserted between Run ID and Verdict while the label remains `Report format: 1`.

The test diff adds exactly two methods (historical 12; active 14); all 12 historical methods are unchanged. The additions assert one valid digest/non-echo case and one missing-key plus malformed-string case. No test asserts the complete output or compatibility with a consumer. This is a source-level structural delta, not a rendered-byte capture, golden fixture or compatibility verdict. Audit: `ISSUE1_T8_HISTORICAL_ACTIVE_FORMATTER_FULL_DIFF_AUDIT_20261205.md`. No code/test edits or execution; NOT RUN.

D-INT-04 A/B/C remain unselected; T7 BLOCKED; exact T8 bytes NOT CAPTURED and golden acceptance BLOCKED pending owner-approved target. Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.

## Completed — Unit 70: owner-facing T8 compatibility wording reconciliation

Cross-checked the active always-emitted `Request manifest:` line against the owner packet, decision register, contract, conformance inventory, decision/evidence matrix and deterministic T8 spec. Those owner-facing materials already identified the additive line and left compatibility unapproved; the conceptual contract's closing “No ... report format 1 changes” could obscure the implementation-level delta. Clarified that no owner-approved format-1 contract change is made here while the active formatter source does add the line under the existing label. Audit: `ISSUE1_T8_OWNER_COMPATIBILITY_RECONCILIATION_20261205.md`. D-INT-04 A/B/C remain unselected; T7 BLOCKED; exact bytes NOT CAPTURED and golden acceptance BLOCKED. No code/tests or execution; NOT RUN.

## Completed — Unit 71: T8 golden-acceptance wording cross-check

Compared the deterministic T8 acceptance row with historical source pins, active formatter/test blobs and Unit 70 owner-compatibility reconciliation. “Exact legacy bytes/marker stable” could be read as an immediately assertable expectation, although historical pins are source-only, active format 1 adds an always-emitted `Request manifest:` line, and no complete output bytes or owner-selected target exist. Reworded the row: historical bytes are a candidate baseline; byte equality is not asserted until the owner selects the compatibility target. Precedence, escaping and bounds remain preservation concerns, not byte-compatibility proof. Audit: `ISSUE1_T8_GOLDEN_ACCEPTANCE_WORDING_AUDIT_20261205.md`. No source/test changes or execution; NOT RUN. D-INT-04 A/B/C unchanged; T7 BLOCKED; bytes NOT CAPTURED; golden BLOCKED.

## Next unit — Unit 72

Cross-check T8 acceptance dependencies against the owner packet and decision register; determine whether baseline selection, format-version policy and authorization to capture golden bytes are requested as separate owner decisions. Do not infer answers or capture bytes.


## Completed — Unit 72: separate T8 owner-decision gates

Cross-checked owner packet, register, contract and deterministic T8 spec. D-INT-04 bundled compatibility target and version policy; separate capture permission was prose only, not a reply field. Updated packet/register/spec to ask independently for (4A) exact baseline/output target, (4B) format-version policy and (4C) bounded capture authorization/refusal/deferment. Added/indexed `ISSUE1_T8_OWNER_DECISION_SEPARATION_AUDIT_20261205.md`. No choices inferred; no bytes captured; no code/tests changed or run. T7 BLOCKED; T8 bytes NOT CAPTURED/golden BLOCKED; Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.

## Next unit — Unit 73

Prepare an implementation-ready, no-spend MVP slice from the first-run workflow and Issue #1 criteria. Identify the smallest user-visible vertical slice, dependencies, evidence boundaries and owner approvals. Prefer implementation planning over general research. No runtime/provider/host/storage/transport selection, spend or product code/test edits without explicit authorization.
