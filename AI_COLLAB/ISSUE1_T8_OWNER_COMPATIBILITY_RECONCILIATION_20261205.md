# Unit 70 — owner-facing T8 compatibility wording reconciliation

**Scope:** Source-only review of the active format-1 report-shape delta against the D-INT-04 owner packet, decision register, conceptual contract, conformance inventory, decision/evidence matrix and deterministic T8 specification. No formatter execution, rendered-byte capture or owner decision.

## Verified implementation delta

The active formatter retains the literal `Report format: 1` label and inserts `Request manifest:` after Run ID and before Verdict on every call. When the caller mapping omits the digest, the line still appears with `unknown`. The full historical/active diff found no removal or modification of historical formatter lines; this additive line is nevertheless a report-shape change for every output. The two added tests do not assert complete output bytes or consumer acceptance.

## Owner-facing document cross-check

1. **Owner response packet:** D-INT-04 options A/B/C remain unselected. Its A option requires a named source revision and golden vectors; the consequences explicitly identify the active additive line and say neither source pins nor the change is compatibility approval. Its T8 gate distinguishes recorded source inventory from uncaptured bytes.
2. **Decision register:** D-INT-04 keeps compatibility policy, serialization, byte identity, key scope and acknowledgement with the owner. It identifies the active caller-mapping line under format 1 and retains a no-change safe default; no approval is implied.
3. **Conformance inventory and decision/evidence matrix:** both describe the active line, lexical-only caller-supplied digest, missing payload/consumer proof, NOT CAPTURED bytes and blocked golden acceptance. The matrix separately says format compatibility remains an owner decision.
4. **Deterministic T8 specification:** historical pins are source references, not output fixtures; rendered bytes and golden assertions remain owner-gated. No execution or fixture creation is authorized.
5. **Conceptual contract:** its T8 disposition correctly records the source inventory and missing rendered bytes, but the closing phrase “No ... report format 1 changes” could be read as denying the already-verified implementation-level report-shape delta. This was the one owner-facing ambiguity corrected.

## Correction and disposition

The contract now says that no **owner-approved contract change** to format 1 is made by this proposal, while explicitly acknowledging that the active formatter source adds the `Request manifest:` line under the existing label. This distinguishes implementation state from accepted compatibility policy. The owner packet, register, inventory, matrix and deterministic spec were left unchanged because their current wording already makes that distinction accurately.

- D-INT-04 A/B/C remain unselected; T7 remains BLOCKED.
- Exact T8 rendered bytes remain NOT CAPTURED; golden acceptance remains BLOCKED pending an owner-approved compatibility target and separate authorization for capture/fixtures.
- Retaining the format-1 label does not establish byte compatibility, consumer acceptance, migration approval or owner approval.
- No format, schema, payload/key, acknowledgement, verdict or acceptance policy was selected. No code/tests/workflows/issues/PRs changed; formatter/tests, CI, device and host NOT RUN.
- Issue #1 OPEN; C0 BLOCKED / INCOMPLETE. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13 and PR #2/#3/#4.
