# Issue #1 — T4 model-only derivation: correction lineage and evidence preservation

Date: 2026-12-21  
Status: COMPLETE at abstract/model level only  
Authority: Owner-authorized T1–T7/T9 model-only derivation track; T4 only. No source/test edits; tests and CI NOT RUN.

## 1. Scope and evidence boundary

Live branch was refreshed at HEAD `63e31a9c2a087417a0c841063faa75a4d45ba6ff`. The governing design row is T4, `test_correction_links_new_attempt_and_preserves_prior_evidence`, in `AI_COLLAB/ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md`. It proposes: observe attempt A/M1; authorize correction; create B/M2 linked to A; add B evidence/receipt; query both; also cover an identical-byte rerun. Required outcomes are distinct correction lineage, immutable A receipts/artifacts, no cross-attempt receipt predecessor, and no inheritance of A verdict/artifacts by B without B evidence.

Reviewed current-branch source/test pins:

| File | Blob SHA |
|---|---|
| `scripts/fake_outbox.py` | `bc31c2c241ce898374cbb145963e9fd12150c194` |
| `scripts/test_fake_outbox.py` | `a99bf56978931af92f8823b6301cdd1ca195cf00` |
| `scripts/fake_coordinator.py` | `6d1b82b911a46963d571f1b78d5e64eaa816df72` |
| `scripts/test_fake_coordinator.py` | `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271` |
| `scripts/event_journal.py` | `e64d18be2821a595fa417c1d61a15e6d7674cb8b` |
| `scripts/test_event_journal.py` | `d30d95e2b9ea0e994f286903777f9bde17d07300` |
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |

The interoperability contract explicitly places correction lineage at command/effect/attempt level and warns not to overload `ResultReceipt.predecessor_receipt_id`: receipt revisions are same-effect/same-attempt relationships, whereas corrected attempts are a different relationship. The contract remains conceptual, not a frozen schema or production design.

## 2. Existing model behavior

**Outbox / attempt reservation.** `FakeOutboxStore.reserve` stores records by (effect, attempt), keeps an active-attempt pointer, returns an exact same-attempt reservation idempotently, and rejects changed request bytes/fingerprint under an existing attempt ID. A later attempt for the same effect requires the prior attempt to be terminal and `new_attempt_authorized is True`. The prior record remains in the record collection while the active pointer advances. Tests cover terminal-plus-authorization gating and changed-request rejection.

Important limit: this is a boolean authorization flag in a fake in-memory model. It is not the typed, exact-command/effect/new-attempt authorization contract selected under D-INT-02A. The reservation has no explicit correction-parent attempt field. Therefore current code does not prove authorized correction lineage.

**Journal / coordinator.** Journal events retain effect and attempt identity. Receipt snapshots are derived for a specified effect/attempt; coordinator receipt construction selects events for that exact pair and derives projection/evidence from those events. Existing tests show attempt-scoped receipt evidence and immutable snapshots, but do not compose two corrected attempts A and B into an explicit lineage.

**Receipts / artifacts.** Staged artifacts are immutable and bound to effect and attempt. Receipt construction rejects an artifact whose effect or attempt differs from the receipt. Receipt versions are grouped by the same effect and attempt; a predecessor must be the latest receipt for that pair and must itself belong to the same effect/attempt. Existing tests cover immutable receipt revisions, same-attempt predecessor chaining, cross-attempt predecessor rejection, cross-effect rejection, artifact-attempt mismatch and unchanged predecessor content.

This is exactly why an A→B correction link must not be represented as B's receipt predecessor. B's first receipt is a new attempt-scoped receipt; any correction-parent relation belongs in a separately specified attempt-lineage model.

## 3. T4 abstract assertions

| ID | Assertion | Disposition |
|---|---|---|
| T4-A | An authorized correction creates a distinct attempt B under the same logical command/effect as A, consistent with D-INT-02A. | DERIVABLE |
| T4-B | B carries an explicit, auditable correction-parent relationship to A; the link is not inferred from timestamps, list order, active pointer or receipt IDs. | DERIVABLE at model level; concrete representation unresolved |
| T4-C | A's prior attempt identity, accepted evidence, receipt history and artifact identities/bytes remain attributable to A and are not rewritten by B. | DERIVABLE |
| T4-D | B's verdict and receipt projection are derived from B-scoped accepted evidence, not copied from A. | DERIVABLE |
| T4-E | B's first receipt does not use A's receipt as `predecessor_receipt_id`; receipt predecessor chains remain within one effect/attempt. | DERIVABLE and required by existing receipt contract |
| T4-F | An artifact bound to A cannot be inserted into B's receipt manifest merely because the logical effect is shared. | VERIFIED current helper guard; preserve |
| T4-G | A late event/receipt/artifact for A remains attributable to A and cannot be relabelled as B evidence. | DERIVABLE; cross-attempt current projection is T5 |
| T4-H | B cannot inherit A's verdict, artifacts or evidence as if produced by B without independently accepted B-bound evidence. | DERIVABLE |
| T4-I | An authorized rerun may create B even when its request bytes are identical to A's; byte equality does not erase attempt/correction lineage. | DERIVABLE under D-INT-02A |
| T4-J | Missing, mismatched, stale or replayed correction authorization cannot create B or a correction-parent link. | DERIVABLE at fail-closed invariant level; exact replay mechanism unresolved |
| T4-K | A later receipt revision for B may link to B's preceding receipt, but not to A's receipt. | DERIVABLE / existing same-attempt rule |

For T4-A and T4-I, semantic request equality/change must still follow the eventual D-INT-01B canonical manifest contract. This report does not invent M1/M2 field semantics or golden bytes.

## 4. Minimal abstract scenario matrix

1. **Valid correction:** A is terminal and has evidence/receipt/artifact; valid typed authorization creates B with a distinct attempt ID and explicit parent A. Both histories remain queryable.
2. **Same-byte authorized rerun:** A and B request bytes are equal, but authorization explicitly creates B; B is not a redelivery of A.
3. **Changed-request correction:** where approved D-INT-01 rules classify M2 as semantically changed, B receives a new attempt and correction link; A's request identity is unchanged.
4. **No authorization / wrong scope / replay:** no B is allocated and no lineage edge is added. Exact duplicate-authorization behavior remains dependent on the concrete D-INT-02 contract.
5. **Evidence isolation:** B receipt contains only accepted B-scoped evidence and B-bound artifacts. Attempt A evidence remains under A.
6. **Cross-attempt receipt predecessor:** attempting to name A's receipt as B's receipt predecessor is rejected; B starts its own receipt chain.
7. **Cross-attempt artifact:** attaching A's artifact to B's receipt is rejected; B needs its own artifact identity and evidence.
8. **Same-attempt revision:** a later B receipt may extend the latest B receipt with a reason, while the earlier B receipt remains immutable.
9. **Late A observation:** a late A event remains bound to A; T5 separately determines cross-attempt current projection.

These are model expectations, not executable test cases or verified production behavior.

## 5. Gaps and unresolved dependencies

- No explicit correction-parent attempt relation is present in the reviewed outbox reservation model.
- Current outbox authorization is a boolean, not typed authorization bound to exact command/effect and newly allocated attempt; D-INT-02A's concrete schema, replay/consumption and atomic allocation remain unresolved.
- The fake outbox's active-attempt pointer is not a complete historical/current selector. T5 owns cross-attempt currentness.
- D-INT-01B exact canonical fields/bytes remain unrecovered; semantic M1/M2 classification and concrete manifest-bound correction tests remain BLOCKED.
- The receipt model has same-attempt predecessor lineage only. Do not relax this guard to represent corrections.
- In-memory journal/store behavior is not durable recovery, authenticated producer proof or real process provenance. T4 does not establish adapter/host acceptance.

## 6. Evidence and disposition

**VERIFIED:** Current source/test pins and helper/test behavior described above; design contract explicitly separates correction lineage from receipt revision lineage.  
**DERIVABLE:** T4-A..T4-E, T4-G..T4-K at abstract model level.  
**UNKNOWN / BLOCKED:** Concrete correction-parent schema, typed authorization/atomic allocation, D-INT-01 semantic manifest details and T5 current projection.  
**NOT RUN:** Tests, CI, provider calls, workloads, host operations and deployment. No source or test files were edited.

T4 is complete as a model-only derivation, not implementation proof or Issue #1 acceptance. **Next authorized unit: T5 model-only derivation** (cross-attempt current projection and reverse completion). T8 remains unauthorized; D-INT-04 4C remains deferred; U244 remains paused.
