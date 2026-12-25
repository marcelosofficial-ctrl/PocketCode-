# Issue #1 — T9 model-only derivation: artifact execution-attempt and receipt binding matrix

Date: 2026-12-24  
Status: COMPLETE at abstract/model level only  
Authority: Owner-authorized T1–T7/T9 model-only derivation track; T9 extension only. No source/test edits; tests and CI NOT RUN.

## 1. Scope and evidence boundary

Starting checkpoint: live active-branch HEAD `8a4bf25b4cf80d2133e14ee0738105b8cb969e8c`. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

The governing row is T9, `test_artifact_execution_attempt_and_receipt_binding_matrix`, in `AI_COLLAB/ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md`. It requires: Two attempts/effects; stage bytes; try wrong effect/attempt/receipt/version/digest/length, quarantine and stale authorization. Existing object-version, digest/length, membership, quarantine, attempt and latest-receipt gates continue to reject mismatches; same filename cannot make A output appear as B; exact replay remains idempotent. Gap-focused extension of `stage_artifact`, `create_receipt`, `release_artifact` only where missing coverage is confirmed. Existing coverage is strong; avoid duplication. Does not prove real process provenance.

This is a model derivation only. It does not invent process provenance, authenticated producer evidence, or durable host read-back. Prerequisite decision 5 (artifact provenance boundary that binds output bytes to an execution rather than merely associating caller-supplied bytes with an attempt) remains open; dependent claims stay UNKNOWN.

Reviewed source pins at HEAD:

| File | Blob SHA |
|---|---|
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |
| `scripts/event_journal.py` | `e64d18be2821a595fa417c1d61a15e6d7674cb8b` |
| `scripts/test_event_journal.py` | `d30d95e2b9ea0e994f286903777f9bde17d07300` |
| `scripts/release_grant_conformance.py` | `8d41c2052570383eb9388a81fd8d16e38d43dc62` |
| `scripts/test_release_grant_conformance.py` | `3764e975b2bee7a0d16e777f9f7fdbf9106015da` |

## 2. Existing model behavior and exact boundary

**Staging.** `stage_artifact` accepts typed `ArtifactInput` (artifact_id, logical_name, media_type, effect_id, attempt_id, content bytes, write_complete, optional reported_sha256). It rejects unsafe names, non-bytes content, and incomplete writes. It computes SHA-256 and length, sets integrity/quarantine state on mismatch or incomplete write, and rejects overwrite of a different payload under the same artifact_id (exact same content is idempotent replay).

**Receipt.** `create_receipt` includes only artifacts that match the receipt’s effect_id and attempt_id. The artifact manifest on the receipt records object_version, logical_name, digest, length, integrity_state and quarantined flag. Receipt revisions are append-only for the same effect/attempt; predecessor cannot cross attempts.

**Release.** `release_artifact` authorizes only against the latest receipt for that effect/attempt. It rejects mismatched receipt, wrong attempt/effect, missing membership in the manifest, wrong object_version, digest/length mismatch against stored content, quarantined or non-verified integrity, stale/expired/revoked/mismatched authorization (authorization fields remain caller-supplied model inputs), and wrong scope. Returning “released” is the model linearization point for the byte copy; it is not a real process or host proof.

Existing tests (in the cited files) cover object-version, digest/length, membership, quarantine, attempt/effect binding, latest-receipt gating, grant replay and event integrity. Same logical_name under different effect/attempt IDs cannot alias because release and receipt membership are scoped to the attempt/effect. Exact identical staging is idempotent.

## 3. T9 abstract assertions

| ID | Assertion | Disposition |
|---|---|---|
| T9-A | An artifact staged for attempt A / effect E is bound to that attempt and effect; it cannot be released or appear in a receipt for a different attempt or effect. | VERIFIED in current model |
| T9-B | Same logical_name (filename) under different attempts/effects does not make A’s bytes appear as B’s; identity is by artifact_id + attempt/effect, not name. | VERIFIED in current model |
| T9-C | Wrong receipt, wrong object_version, mismatched digest or length, or quarantined state rejects release. | VERIFIED in current model |
| T9-D | Release is permitted only against the latest receipt revision for the attempt; superseded receipts cannot authorize a new release. | VERIFIED in current model |
| T9-E | Exact replay of identical staging (same artifact_id + same content) is idempotent and does not mint a second object. | VERIFIED in current model |
| T9-F | Stale, mismatched, expired, revoked or wrong-scope authorization rejects release. Authorization remains caller-supplied model input, not authenticated proof. | VERIFIED (model) / UNKNOWN (real auth) |
| T9-G | No unselected source or private input from another attempt leaks into the artifact bytes or manifest. | DERIVABLE from binding; not a process guarantee |
| T9-H | The model associates caller-supplied bytes with an attempt; it does not prove that those bytes were produced by a real execution process. | PRESERVE — UNKNOWN / out of scope |
| T9-I | Unknown or mismatched attempt/effect/receipt leaves the operation fail-closed / UNKNOWN; do not invent a default binding. | DERIVABLE |
| T9-J | Existing coverage is strong; any future gap-focused extension must avoid duplicating the already-tested gates. | PRESERVE |

## 4. Minimal abstract scenario matrix

1. **Cross-attempt isolation:** Stage bytes for A; attempt release or receipt membership under B → reject.
2. **Same name, different attempt:** Stage “out.txt” for A and for B with different content; A’s release returns only A’s bytes.
3. **Digest/length mismatch:** Tamper stored content or reported digest → quarantine or release rejection.
4. **Superseded receipt:** Create receipt R1 then R2 for same attempt; release against R1 → denied_superseded_receipt.
5. **Quarantine:** Incomplete write or reported-SHA mismatch → quarantined; release denied.
6. **Stale authorization:** Expired, revoked, wrong attempt, or wrong scope → denied.
7. **Idempotent staging:** Replay identical ArtifactInput → same manifest entry returned.
8. **No process proof:** The above hold in the in-memory model only; real producer-to-process provenance remains unproven.

These are model expectations, not executable tests and not host evidence.

## 5. Gaps and unresolved dependencies

- Artifact bytes remain caller-supplied; there is no authenticated producer, process exit binding, or durable host read-back that proves the bytes originated from the claimed execution.
- Authorization fields are model inputs, not cryptographic or external policy proof.
- In-memory store is not durable across crash/restart.
- Prerequisite decision 5 (true execution provenance boundary) remains open; dependent claims stay UNKNOWN.
- Existing test coverage already exercises the listed gates; no new gaps requiring immediate extension were identified in this model-only pass.

## 6. Evidence and disposition

**VERIFIED:** Current model rejects cross-attempt/effect mismatches, digest/length/version/membership/quarantine/latest-receipt failures, and treats identical staging as idempotent.  
**DERIVABLE:** T9-A..T9-J at abstract model level.  
**UNKNOWN / BLOCKED:** Real process provenance, authenticated producer, durable host read-back, and external authorization proof.  
**NOT RUN:** Tests, CI, provider calls, host operations. No source or test files edited.

T9 is complete as a model-only derivation, not implementation proof or Issue #1 acceptance. The authorized T1–T7 and T9 model-only track is finished. T8 remains unauthorized. D-INT-04 4C deferred. U244 remains paused backlog. Issue #1 remains OPEN. Next step is owner decision on remaining open gates (including T8 golden-byte authorization or U244 resumption); do not start unauthorized work.
