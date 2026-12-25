# Issue #1 — T6 model-only derivation: reserved-manifest binding into receipts

Date: 2026-12-24  
Status: COMPLETE at abstract/model level only  
Authority: Owner-authorized T1–T7/T9 model-only derivation track; T6 only. No source/test edits; tests and CI NOT RUN.

## 1. Scope and evidence boundary

Starting checkpoint: live active-branch HEAD `9230ee714fb25a18ade67bfad8ac1696a5c28e90`. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

The governing row is T6, `test_receipt_rejects_missing_or_mismatched_reserved_manifest`, in `AI_COLLAB/ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md`. It requires: Reserve A/M1; create receipt with M1, M2, missing and malformed digest; replay with altered manifest. Required binding equals reservation; mismatch/missing rejects; exact replay idempotent; changed manifest cannot be introduced as A's new receipt revision.

This is a model derivation only, not a schema freeze, implementation authorization, or test execution. Exact D-INT-01B canonical manifest bytes remain unresolved; do not invent field lists or golden vectors. Preserve existing optional-digest compatibility until an explicit owner decision tightens it; no silent change to legacy omission behavior.

Reviewed source/test pins (blob SHAs at HEAD):

| File | Blob SHA |
|---|---|
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |
| `scripts/test_request_manifest_receipt.py` | (from crosswalk) |
| `scripts/request_manifest.py` | `d4894137...` (prefix) |
| `scripts/fake_outbox.py` | `bc31c2c241ce898374cbb145963e9fd12150c194` |
| `scripts/fake_coordinator.py` | `6d1b82b911a46963d571f1b78d5e64eaa816df72` |

## 2. Existing model behavior and exact boundary

**Receipt creation.** `ResultReceiptStore.create_receipt` accepts an optional `request_manifest_sha256`. If supplied, it must be a lowercase 64-hex SHA-256; it is included in the canonical fingerprint and stored on the immutable `ResultReceipt`. Omission leaves the field `None` and produces a compatible receipt shape (verified by `test_omitted_digest_keeps_the_old_receipt_shape`). A malformed digest raises `ReceiptConflict`. Changed digest produces a different receipt fingerprint. Exact replay of an identical revision key returns the prior receipt (idempotent). A different fingerprint under the same revision key conflicts.

**No reservation binding.** The method does not consult any outbox, coordinator, or reserved request. There is no check that the supplied digest (or its absence) matches a previously reserved manifest for that effect/attempt. `create_result_receipt` (if present in coordinator) does not forward or enforce a reserved digest.

**Outbox reservation.** `FakeOutboxStore.reserve` stores `request_fingerprint` and `request_bytes` for the attempt. It rejects a second reservation of the same attempt with different bytes/fingerprint. It does not store or validate a typed `RequestManifest` or its `manifest_sha256`. The fingerprint is opaque. New attempts require prior terminal state and `new_attempt_authorized=True`.

**Manifest builder.** `build_request_manifest` produces a digest over source length/SHA-256 and input manifest. Source bytes are not retained. Public view exposes digests and lengths only. No schema/version, runtime, entrypoint, policy, or reservation identity is present (T1 gaps remain).

**Existing tests.** `test_request_manifest_receipt.py` covers optional binding, changed-source difference, and malformed rejection. It does not compose with reservation or require the digest to match a reserved value. Coordinator and outbox tests use opaque fingerprints, not typed manifests.

Existing same-attempt receipt revision rules (predecessor must be latest same-effect/attempt, no fork) are preserved and relevant: a changed manifest cannot become a new revision under the same attempt without conflicting the fingerprint or violating revision rules.

## 3. T6 abstract assertions

| ID | Assertion | Disposition |
|---|---|---|
| T6-A | When attempt A has a reserved manifest M1 (or its digest), a receipt for A must bind exactly that reserved digest; any other digest is a mismatch. | DERIVABLE; concrete reserved-manifest record format UNKNOWN |
| T6-B | Missing required reserved-manifest binding rejects; do not silently omit or default. | DERIVABLE (after T2 reservation exists) |
| T6-C | Malformed digest rejects under existing validation. | VERIFIED in current model |
| T6-D | Exact replay of a receipt that binds the reserved M1 is idempotent and returns the original receipt. | DERIVABLE / existing revision fingerprint rule |
| T6-E | A changed manifest (M2) cannot be introduced as a new receipt revision for the same attempt A; it either conflicts the revision key or fails the reserved-binding check. | DERIVABLE |
| T6-F | Receipt for a different attempt B may bind B's reserved manifest; A's reserved M1 must not authorize B's receipt. | DERIVABLE |
| T6-G | Legacy receipts that omit the digest remain valid and unchanged until an explicit compatibility decision; do not tighten omission silently. | PRESERVE |
| T6-H | The reserved binding is independent of receipt revision number; each version for A must still match the attempt's reserved manifest. | DERIVABLE |
| T6-I | Unknown or absent reservation for the attempt leaves the binding check UNKNOWN / fail-closed; do not invent a default manifest. | DERIVABLE |
| T6-J | Provider references or opaque request_fingerprint remain correlation-only; they do not substitute for the typed reserved-manifest digest. | DERIVABLE / prior units |

## 4. Minimal abstract scenario matrix

1. **Matching reserved:** Reserve A with M1 digest. Create receipt for A supplying M1. Succeeds; receipt stores the digest; fingerprint includes it.
2. **Mismatched digest:** Same reservation, create receipt supplying M2. Rejects (mismatch).
3. **Missing digest:** Reserved M1 exists, create receipt with omission. Rejects (required binding missing) once the model requires it; current code allows omission.
4. **Malformed:** Any case with non-SHA-256 string. Rejects.
5. **Exact replay:** Create the matching receipt, then replay identical arguments. Returns the same receipt object; no second version.
6. **Changed as revision:** Attempt to create a second revision for A with M2. Conflicts on revision key or fails binding; A evidence remains M1-bound.
7. **Cross-attempt:** Reserve A/M1 and B/M2. Receipt for B with M1 rejects; with M2 succeeds.
8. **No reservation:** Attempt to create receipt without a prior reserve for that attempt. Fail-closed / UNKNOWN; do not accept an arbitrary digest as authorized.
9. **Idempotent reservation + receipt:** Reserve exact same A/M1 twice (idempotent). Receipt creation still binds the one reserved value.

These are model expectations, not executable tests or verified production behavior.

## 5. Required abstract reserved-binding model

The model needs:

- A durable (or in-memory for the fake) record of the exact reserved manifest digest for each (effect, attempt), established at reservation time under T2 rules.
- At receipt creation, a check that the supplied `request_manifest_sha256` (when the attempt has a reservation) equals the reserved value. Missing or mismatched rejects.
- Preservation of the existing optional path for receipts that predate the requirement, or an explicit migration/compatibility flag; do not change the current omission tests without owner decision.
- The check is independent of event arrival, completion, or receipt version; it is part of the attempt identity.

Concrete storage of the reserved digest, atomicity with reservation, recovery after crash, and composition with typed D-INT-02 authorization remain open (inherited from T2). Do not invent them.

## 6. Gaps and unresolved dependencies

- No composition between outbox reservation and receipt creation currently exists. The outbox stores opaque bytes/fingerprint, not a RequestManifest digest.
- `create_receipt` treats the digest as optional caller-supplied data, not a required binding to a prior reservation.
- Exact D-INT-01B manifest canonicalization, version, and golden vectors remain UNKNOWN (T1).
- Typed authorization, atomic reservation, and durable recovery remain unresolved (T2).
- Compatibility policy for historical receipts that omit the digest is not decided; current tests explicitly preserve omission.
- No durable store; in-memory models do not prove crash recovery or multi-process consistency.

## 7. Evidence and disposition

**VERIFIED:** Optional digest is validated and included in fingerprint when present; omission produces stable compatible receipts; malformed rejects; revision key is idempotent for identical fingerprint and conflicts for different. Outbox rejects conflicting reservation for the same attempt. Source/test pins reviewed at HEAD.  
**DERIVABLE:** T6-A..T6-J at abstract model level under the requirement that a reserved manifest binding must be enforced once T2 reservation exists.  
**UNKNOWN / BLOCKED:** Concrete reserved-manifest record, atomicity with reservation, recovery, and explicit compatibility decision for omission.  
**NOT RUN:** Tests, CI, provider calls, workloads, host operations. No source or test files were edited.

T6 is complete as a model-only derivation, not implementation proof or Issue #1 acceptance. **Next authorized unit: T7 model-only derivation** (publication binds exact report payload and receipt revision). Do not start T7 in this continuation. T8 remains unauthorized; D-INT-04 4C remains deferred; U244 remains paused.
