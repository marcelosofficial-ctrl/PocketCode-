# Issue #1 — interoperability owner packet audit and contract delta plan

**Date:** 2026-12-04  
**Status:** Unit 23 source-only audit; owner answers not present in the current ChatGPT inbox. No decision inferred.  
**Scope:** Cross-check the owner response packet against the contract, decision register, T1–T9 specification, decision/evidence matrix and current source seams. No implementation, test edit/execution, schema freeze, migration or architecture selection.

## 1. Audit result

The owner packet covers all five D-INT decisions and correctly separates policy choices from current-source facts. Its original wording nevertheless risked implying that selecting a high-level option alone unblocked some tests. The dependency documents require additional sub-decisions. The packet has been tightened in commit `14438a32c1cf1a47d3aeb7ad6754c657fae7f7aa` (1,452 words): choices now explicitly remain insufficient until their associated field-level rules are answered.

### Source checks

- `request_manifest.py` hashes source length/digest and ordered input records. Input records are JSON serialized with compact separators and ASCII escaping; aggregate body uses sorted JSON keys. There is no explicit schema/canonicalization version, entrypoint, runtime or policy revision. Names reject empty/path-separated/trim-mismatched values, but case and duplicate-name policy are not normalized or explicitly resolved. This confirms D-01 needs more than A/B scope.
- `dispatch_reconciliation.py` accepts an existing EffectId, attempt ID and fingerprint; the helper returns decisions that reuse those values. It does not allocate identities or record user authorization. This confirms D-02 cannot be answered by lineage choice alone.
- `report_contract.py` emits format 1 from arbitrary caller mappings, with character-based field/report limits and escaped control characters. It does not bind exact UTF-8 bytes, byte length or digest. Thus “freeze current format-1 bytes” needs named input vectors and an exact source baseline, not merely a version label.
- `result_receipts.py` binds optional manifest digest into receipt fingerprint only when supplied; predecessor receipts are constrained to same effect/attempt; publication identity currently records receipt/destination/key and caller-supplied success/time, not rendered bytes; artifact staging computes digest/length and stores an in-memory version, but supplied process identity is not authenticated. This supports the packet's D-01/02/04/05 boundaries.

The current implementation descriptions in the packet are consistent with the reviewed source and Unit 21 matrix. No source defect was established and no canonical acceptance ID needs alteration.

## 2. Exact T-case disposition while owner answers are absent

| Case | Current disposition | Complete prerequisite before future test design can become normative |
|---|---|---|
| T1 manifest vectors | BLOCKED | D-01 field scope **and** serialization/encoding/version, ordering, name/case/duplicate, empty-input and legacy-version rules. |
| T2 reservation binding | BLOCKED | T1 manifest identity plus D-02 command/effect cardinality, allocator/authorization authority, reservation point and exact immutable request. |
| T3 redelivery vs rerun | BLOCKED | D-01 semantic-change rule plus D-02 redelivery identity, explicit rerun authority and identity allocation. Existing same-attempt retry tests remain valid. |
| T4 correction lineage | BLOCKED | D-01 changed-request identity plus D-02 command/effect/attempt cardinality, correction parent and same-byte rerun rules. Preserve same-attempt receipt predecessor constraint. |
| T5 current projection | BLOCKED | D-03 currentness transition, pending/failure/cancel/concurrency behavior, history query and missing/contradictory-order behavior. |
| T6 receipt-manifest binding | BLOCKED | D-01 version/legacy compatibility and D-02 reservation source-of-truth; explicitly decide when digest is required. Preserve optional legacy behavior until authorized change. |
| T7 report payload identity | BLOCKED | D-04 immutable receipt projection, exact serialization, byte bounds, digest/length coverage, publication-key scope and copy/ack outcome vocabulary. |
| T8 format-1 baseline | Source-only capture may be documented; normative golden assertions BLOCKED | Owner-approved compatibility target, pinned formatter source revision, representative input mappings and exact expected bytes. Capturing bytes is not authorization to edit/run tests or change format. |
| T9 artifact matrix | Existing integrity/release coverage should be preserved; no new test currently justified | D-03 before cross-attempt/currentness assertions; D-05 before provenance-specific assertions. First identify a concrete missing assertion; do not duplicate existing digest, object-version, receipt membership, quarantine or release tests. |

Adapter/host proof remains separate for all cases. No model test proves authenticated producer identity, durable atomicity, real process origin, external containment, object-store durability or recipient acknowledgement.

## 3. Contract/register delta plan after owner response

Do not revise the contract as if an unanswered field had a default. When answers arrive:

1. **Normalize each response:** record exact owner wording, selected alternative, clarifications, unresolved sub-fields and any explicit separate authorization. Mark each field ACCEPTED / PARTIAL / UNKNOWN; silence is UNKNOWN.
2. **Create a decision ledger delta:** preserve D-INT-01..05 IDs and history. Record decision date/source, scope, rationale, compatibility impact, superseded wording and dependencies. Do not rewrite prior proposals as if they had always been decided.
3. **Update contract by versioned proposal:** add a clearly labeled owner-decided revision section or a new versioned contract document; retain the prior conceptual proposal. No runtime/schema implementation follows automatically.
4. **Recompute test gates individually:** T1–T9 each list only the satisfied prerequisites. A partially answered D-INT item does not unblock the dependent test. Keep T8 baseline distinct from format assertions and T9 integrity coverage distinct from provenance.
5. **Produce a minimal test delta plan:** name only new assertions not already covered; explicitly preserve existing tests and compatibility guards. Ask for separate authorization before code/test edits or execution.
6. **Maintain proof boundaries:** list model-only outcomes separately from adapter/host evidence, target/build, trust boundary and live acceptance. Keep Issue #1 OPEN until its actual acceptance evidence exists.

## 4. Current disposition and resume point

No owner response was present in `INBOX_chatgpt.md`; D-INT-01..05 remain OPEN. T1–T7 remain BLOCKED as above; T8 may be documented as a read-only source baseline only, not accepted as a normative golden test; T9 has no justified new assertion yet. Issue #1 remains OPEN with seven unchecked acceptance criteria; C0 remains BLOCKED / INCOMPLETE.

No code, tests, workflows, canonical IDs, PRs or report format changed. No tests/CI/device actions, installation, account, workload, deployment or spend occurred. Pyodios artifact remains preserved/no rerun; PRs #2/#3/#4 remain owner-controlled and untouched. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13.

**Next:** Unit 24 — if owner responses arrive, reconcile them against the field-level gates above; otherwise continue the approved source-only queue/backlog work without inventing decisions. The next unit must start from live HEAD and the startup set.
