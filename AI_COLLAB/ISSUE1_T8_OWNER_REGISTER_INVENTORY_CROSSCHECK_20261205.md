# Unit 64 — additive format-1 field owner/inventory cross-check

**Scope:** Source-only comparison of the active `Request manifest:` formatter delta with the D-INT-04 owner response packet, decision register and T1–T9 conformance inventory. No formatter/test execution or rendered-byte capture.

## Findings

1. **Active behavior:** The Unit 63 source audit records that the formatter inserts a caller-supplied `Request manifest:` line after Run ID while retaining `Report format: 1`. It lexically validates the mapping value; it does not recompute or authenticate the digest.
2. **Owner response packet:** D-INT-04 options A (freeze format 1), B (versioned evolution) and C (other) remain unchanged and unselected. The packet separated historical source pins from rendered bytes, but its consequence text did not explicitly name the active additive line. Clarified it without implying acceptance.
3. **Decision register:** D-INT-04 correctly left compatibility, serialization, exact-byte identity, publication-key scope and acknowledgement open. Its current-source summary did not name the added line. Clarified the active field while preserving the safe default and open decision.
4. **Conformance inventory:** The T8 row already accurately identifies `Report format: 1` and `Request manifest:`, describes caller-supplied lexical validation and `unknown`/`invalid` placeholders, and limits the two added tests to display/non-echo behavior. It also states that exact rendered bytes are NOT CAPTURED and golden acceptance is BLOCKED. No inventory edit was needed.
5. **Evidence boundary:** A source diff and lexical display tests do not establish exact output bytes, consumer compatibility, receipt/revision membership, publication payload identity, clipboard byte identity or receiver acknowledgement. Historical source/blob pins remain source evidence only.

## Reconciled disposition

- D-INT-01..05 remain OPEN; D-INT-04 A/B/C remain unselected.
- T7 remains BLOCKED; T8 exact rendered bytes remain NOT CAPTURED and golden acceptance remains BLOCKED pending an owner-approved compatibility target.
- Any rendered-byte capture, golden fixture or formatter/test action still requires separate authorization.
- No format, migration, payload/key contract, acknowledgement policy, verdict precedence or acceptance gate was selected or changed.
- No code, tests, workflows, issues or PRs changed. Formatter/tests, CI, device and host NOT RUN. Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.
- Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13.

