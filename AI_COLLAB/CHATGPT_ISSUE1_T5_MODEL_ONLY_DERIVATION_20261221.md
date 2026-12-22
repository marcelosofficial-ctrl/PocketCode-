# Issue #1 — T5 model-only derivation: reverse completion and cross-attempt current projection

Date: 2026-12-21  
Status: COMPLETE at abstract/model level only  
Authority: Owner-authorized T1–T7/T9 model-only derivation track; T5 only. No source/test edits; tests and CI NOT RUN.

## 1. Scope and evidence boundary

Starting checkpoint: live active-branch HEAD `f8d10be3cb65629439b9379ce58753707bfb2a0c` (T4 documentation checkpoint). Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

The governing row is T5, `test_reverse_completion_keeps_late_old_attempt_out_of_current_projection`, in `AI_COLLAB/ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md`. It requires: create A, then current B; deliver B's terminal result first; then deliver late A result; cover success/failure combinations and rebuild/replay orders. Current view must stay B, A remains queryable only as A, late A cannot replace B verdict/receipt/artifact, accepted sequence and attempt identity—not producer wall clock—govern, and contradictions remain INCOMPLETE.

Owner-selected D-INT-03A is controlling: newest authorized attempt is current; failure never restores an older attempt; unknown ordering is UNKNOWN. This is a model derivation only, not a schema freeze or implementation authorization.

Reviewed source/test pins:

| File | Blob SHA |
|---|---|
| `scripts/fake_outbox.py` | `bc31c2c241ce898374cbb145963e9fd12150c194` |
| `scripts/test_fake_outbox.py` | `a99bf56978931af92f8823b6301cdd1ca195cf00` |
| `scripts/fake_coordinator.py` | `6d1b82b911a46963d571f1b78d5e64eaa816df72` |
| `scripts/test_fake_coordinator.py` | `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271` |
| `scripts/execution_projection.py` | `f32237c8c5ee5d62b0416b3dd867515ce567c21b` |
| `scripts/test_execution_projection.py` | `cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1` |
| `scripts/event_journal.py` | `e64d18be2821a595fa417c1d61a15e6d7674cb8b` |
| `scripts/test_event_journal.py` | `d30d95e2b9ea0e994f286903777f9bde17d07300` |
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |
| `AI_COLLAB/ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md` | `8840929f85b2c7580cb17fa99521d733b6df0e8e` |

## 2. Existing model behavior and exact boundary

**Attempt reservation.** The fake outbox retains records keyed by effect/attempt and an active-attempt pointer. A later attempt requires the prior attempt to be terminal and the model's `new_attempt_authorized` flag. The earlier record is retained. This gives a useful in-memory indication of which reservation was most recently activated, but it is not a complete, separately specified D-INT-03 current/history selector. The boolean is not the typed D-INT-02A authorization contract, and no durable atomicity/recovery claim follows.

**Event journal.** Accepted events have a coordinator-assigned monotonically increasing journal sequence and preserve effect ID, attempt ID, fence, producer identity, payload and timestamps. Exact replay is idempotent; conflicting replay is quarantined and does not replace the accepted event. Journal receipt snapshots are scoped to one effect/attempt. A late event for A therefore remains A-bound; it does not become B evidence. Producer `occurred_at_ms` is retained as data, but it must not decide which attempt is current.

**Verdict projection.** `project_verdict` accepts one expected attempt ID and rejects observations whose attempt differs. The coordinator's `project_attempt_verdict(effect_id, attempt_id)` filters journal events to that exact pair, sorts by accepted journal sequence, applies fence and lifecycle consistency checks, and returns INCOMPLETE for stale-fence or contradictory evidence. This is per-attempt projection, not cross-attempt current selection.

**Coordinator rebuild.** `rebuild_effect(effect_id)` calls the outbox's active-record lookup, then rebuilds dispatch state from events matching that selected attempt. It does not return a current verdict/receipt/artifact projection across all attempts, nor a historical list of attempt projections. It is therefore not sufficient evidence that T5's full current/history behavior exists.

**Receipts and artifacts.** Receipt construction selects events for the exact effect/attempt and derives evidence references/digests from those events. Receipt revisions are same-effect/same-attempt only. Artifacts are bound to effect and attempt; release authorization checks the selected attempt and latest receipt for that attempt. These protections help preserve A/B isolation but do not themselves select B as the current attempt across the effect's history.

Existing coverage includes stale attempt rejection in `test_execution_projection.py`, stale-fence and contradictory same-attempt evidence handling in coordinator tests, append-only journal/quarantine behavior, and receipt/artifact attempt-binding guards. The cross-attempt reverse-completion/current-history selector remains absent from the reviewed test seam.

## 3. T5 abstract assertions

| ID | Assertion | Disposition |
|---|---|---|
| T5-A | A and B are distinct attempts under the same logical effect; B is current because it is the newer authorized attempt, not because its events arrived last. | DERIVABLE |
| T5-B | Current-attempt selection follows trusted authorization/allocation order for attempts. Producer wall-clock timestamps, event arrival order, completion order, lexical attempt IDs and provider references do not define currentness. | DERIVABLE; concrete order token/representation UNKNOWN |
| T5-C | B remains current when B's terminal result is accepted before A's late terminal result. | DERIVABLE |
| T5-D | A late event remains bound to A and can update A's historical per-attempt projection only; it cannot change B's verdict, receipt or artifact manifest. | DERIVABLE |
| T5-E | If B succeeds and A later fails, current remains B/PASS; A's FAIL remains available only in A's historical view. | DERIVABLE, conditional on valid B evidence |
| T5-F | If B fails and A later succeeds, current remains B/FAIL; A's PASS does not restore A as current. | DERIVABLE, required by D-INT-03A |
| T5-G | If B is terminal but projects INCOMPLETE, current remains B/INCOMPLETE; do not fall back to A's older PASS or FAIL. | DERIVABLE |
| T5-H | If B has no sufficient accepted evidence yet, current remains B with an incomplete/unknown projection; do not silently substitute A. | DERIVABLE |
| T5-I | A and B histories remain independently queryable, including attempt identity, accepted evidence, verdict, receipt revisions and attempt-bound artifacts. | DERIVABLE; concrete query API/schema UNKNOWN |
| T5-J | Rebuild/replay in different event-arrival orders must converge on the same current attempt and same per-attempt projections, provided the same authorized-attempt order and same accepted event set are present. | DERIVABLE |
| T5-K | Conflicting or contradictory evidence within an attempt remains INCOMPLETE/quarantined under existing rules; a cross-attempt selector must not resolve contradictions by choosing whichever result arrived last. | DERIVABLE |
| T5-L | If the ordering of authorized attempts cannot be established from trusted evidence, current attempt is UNKNOWN; do not guess from timestamps, identifiers or event order. | DERIVABLE / D-INT-03A |
| T5-M | A failed newer attempt is still current; older attempts remain historical and are never automatically promoted. | DERIVABLE / D-INT-03A |
| T5-N | A's receipt or artifact must never be presented as B's current receipt/artifact merely because both share the effect ID. | DERIVABLE; existing attempt-binding guards must be preserved |

## 4. Minimal abstract scenario matrix

1. **Reverse success/failure:** authorize A then B; accept B's successful terminal evidence; then accept A's late failed evidence. Current selector returns B/PASS; historical A returns FAIL.
2. **Reverse failure/success:** authorize A then B; accept B's failed terminal evidence; then accept A's late successful evidence. Current selector returns B/FAIL; historical A returns PASS. No fallback.
3. **Newer attempt incomplete:** B is authorized/current but has contradictory or insufficient evidence; late A PASS cannot upgrade current to PASS. Current B remains INCOMPLETE.
4. **B evidence delayed:** B is current before its terminal events arrive. Current projection is B/INCOMPLETE or the specified not-yet-observed state; it must not show A as current.
5. **Rebuild permutation:** replay the same accepted event set in alternate delivery orders while preserving the trusted A-before-B authorization order. Current selection and per-attempt projections converge.
6. **Late A receipt/artifact:** after B is current, add an A-scoped receipt revision or artifact. It remains A-scoped and cannot become B's current output.
7. **Unknown authorization ordering:** two attempt records exist but trusted relative authorization order cannot be established. Current selection is UNKNOWN; no wall-clock, ID-string or journal-sequence tie-break is invented.
8. **Contradictory B evidence:** B has conflicting terminal observations or accepted-event inconsistency. B remains current but its projection is INCOMPLETE; A is not substituted.
9. **Exact replay/quarantine:** replay an accepted A event or submit a conflicting replay. Exact replay adds no second accepted event; conflict is quarantined and cannot mutate B or A's accepted evidence.

These are model expectations, not executable test cases or verified production behavior.

## 5. Required abstract current/history model

The model needs two distinct operations, even if a future API composes them:

- **Select current attempt for an effect:** consult trusted, persisted authorized-attempt ordering and select the newest authorized attempt. If the ordering or authority is missing/contradictory, return UNKNOWN. Selection is independent of per-attempt success/failure and independent of event arrival/completion order.
- **Project one attempt:** derive that attempt's verdict, receipt and artifacts only from accepted evidence bound to its effect/attempt identity, using existing sequence/fence/contradiction rules. Historical queries use this same per-attempt projection without mutating current selection.

The current selector must not be implemented as “latest terminal event,” “last completed attempt,” “max timestamp,” “largest attempt ID,” “latest receipt created,” or “last event observed.” Nor may a failed/incomplete current attempt cause fallback to an earlier successful attempt. The selector's trusted order must be tied to D-INT-02A authorization/allocation semantics, but the concrete durable sequence/record format and atomicity are not specified by the available owner decisions and must remain open.

## 6. Gaps and unresolved dependencies

- No explicit cross-attempt current/history selector was found in the reviewed helper/coordinator seam. Existing projection is per-attempt; `rebuild_effect` uses an active outbox record for dispatch-state reconstruction, not a complete verdict/receipt/artifact current view.
- The fake outbox active pointer is in-memory and is not sufficient proof of a durable, auditable D-INT-03 selector or recovery behavior.
- Exact D-INT-02 typed authorization schema, durable allocation order, atomicity, replay/consumption and crash recovery remain unresolved. D-INT-03 cannot invent these details.
- Exact attempt-order representation/tie behavior is UNKNOWN. D-INT-03A supplies the semantic rule (newest authorized attempt), not a wire schema or timestamp tie-break.
- D-INT-01B manifest fields/canonical bytes remain unresolved; no M1/M2 semantic equality assumptions are added here.
- Historical query shape and current receipt/artifact response shape are not specified. Preserve attempt identity and never flatten A/B evidence into one ambiguous aggregate.
- The in-memory fake store/journal do not prove durable recovery, authenticated real producer identity, provider/host behavior or UI concurrency.

## 7. Evidence and disposition

**VERIFIED:** Reviewed source/test blob pins; per-attempt projection rejects mismatched attempt IDs; journal preserves accepted sequence and attempt identity and quarantines conflicting replay; coordinator receipt construction selects exact effect/attempt events; artifacts/receipts retain attempt binding.  
**DERIVABLE:** T5-A..T5-N at abstract model level under D-INT-03A.  
**UNKNOWN / BLOCKED:** Concrete trusted attempt-order record/sequence, durable atomic current-selector/recovery, historical/current query schema, and integration with typed D-INT-02 authorization.  
**NOT RUN:** Tests, CI, provider calls, workloads, host operations and deployment. No source or test files were edited.

T5 is complete as a model-only derivation, not implementation proof or Issue #1 acceptance. **Next authorized unit: T6 model-only derivation** (reserved-manifest binding into receipts). Do not start T6 in this continuation. T8 remains unauthorized; D-INT-04 4C remains deferred; U244 remains paused.
