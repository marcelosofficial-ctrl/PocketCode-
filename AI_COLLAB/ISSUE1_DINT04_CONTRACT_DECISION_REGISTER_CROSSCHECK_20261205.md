# Unit 56 — D-INT-04 contract and decision-register consistency audit

**Date:** 2026-12-05  
**Status:** Source-only cross-document audit; no owner decision, implementation, test or gate change.

## Scope and pins

Reviewed the active-branch contract (blob `0926400c`), decision register (`e7fea35d`), owner response packet (`d1796096`), decision/evidence matrix (`31a0b652`), T1–T9 inventory (`cc1535b1`), and T8 source baseline (`f95deaa4`). Rechecked the Unit 53/54 source-composition and publication audits. The T8 baseline itself pins formatter source commit `1b0e8fa422a290a62989d60bfeb610ec8a788d4b`, formatter blob `2459137b6f8d4b6bfadd6218e5a9bd92e75b0817`, test blob `85109f056009d65a274e9306deb39b68e1fefbd2`, and T8 specification blob `c7be681385f542255b292805f6d080170c784b7d`.

## Reconciliation

- **Current behavior:** `format_report` accepts a caller mapping and emits format 1. The sole production `publish_report` definition accepts receipt ID, destination, caller-supplied boolean outcome, timestamp and optional key. The key scope is (receipt, destination, key); the fingerprint is outcome/time. It receives no rendered bytes, format, byte length/digest, receipt revision or receiver evidence. No production render→publish composition is established.
- **Attempt idempotency is not payload identity:** same-key replay protects the existing publication-attempt fingerprint; it does not prove that identical report bytes were rendered or replayed.
- **Copy success is not acknowledgement:** the integration test records caller-supplied clipboard failure/replay/success without rendering or passing report bytes. No recipient evidence is represented.
- **T7/T8 boundary:** T7 remains BLOCKED on owner-defined receipt projection, serialization, bounds and key scope. T8's read-only source baseline is independent of those decisions; exact rendered bytes remain NOT CAPTURED and normative golden acceptance remains BLOCKED pending an owner-approved compatibility target.
- **No gate drift:** the register, packet, matrix and inventory consistently leave format compatibility, exact-byte digest/length, publication-key scope, outcome semantics and acknowledgement scope/evidence to the owner. D-INT-04 remains OPEN.

## Contract clarification

The conceptual contract used two phrases that could be read as settled policy: exact-byte identity in the proposed publish step, and an unconditional statement defining recipient acknowledgement. The contract now labels exact-byte identity as owner-undecided and makes the acknowledgement evidence condition explicitly conditional on acknowledgement being in scope. The copy-retry description remains a proposal; exact payload and key-replay rules remain undecided. These are wording clarifications only, not choices or authorization.

## Disposition

D-INT-01..05 remain OPEN; T7 BLOCKED; T8 exact bytes NOT CAPTURED and golden acceptance BLOCKED; Issue #1 OPEN; C0 BLOCKED / INCOMPLETE. No report format, key scope, acknowledgement policy, verdict precedence, compatibility target or acceptance gate was selected or changed. No code, tests, workflows, issues or PRs changed. Tests/CI/device/host NOT RUN. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, Pyodios no-rerun and owner-controlled PR #2/#3/#4.
