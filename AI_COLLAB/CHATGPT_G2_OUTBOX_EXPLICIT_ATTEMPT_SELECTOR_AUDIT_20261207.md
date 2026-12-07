# G2 — FakeOutboxStore explicit attempt selector audit

**Unit:** 152  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `f28f3eba2710b8228189bb8f14b5d6afa06cd4de`  
**Disposition:** exact-head public-helper audit and owner-gated test proposal only. No source/test edits, tests, CI, runtime or device actions; no implementation authorization.

## Exact source and test pins

- `scripts/fake_outbox.py`: `bc31c2c241ce898374cbb145963e9fd12150c194`
- `scripts/test_fake_outbox.py`: `a99bf56978931af92f8823b6301cdd1ca195cf00`

## Current behavior

`FakeOutboxStore.get(effect_id, attempt_id=None)` selects the attempt using `selected = attempt_id or self._active_attempt[effect_id]`. An explicitly supplied empty string is therefore treated as if no attempt ID was supplied. With an active record, `get(effect_id, attempt_id="")` silently returns the active attempt. Whitespace-only text is truthy and instead proceeds as an explicit key, normally raising `KeyError`; non-string values can fail inconsistently depending on truthiness and hashability.

The distinction matters beyond reads. `mark_terminal(effect_id, attempt_id=None)` calls `get(effect_id, attempt_id)` and then mutates the selected record to `terminal`. If the active attempt is eligible, passing an empty string as the explicit attempt ID can close the active attempt rather than rejecting the malformed selector. This is a source-level call-chain finding; no runtime reproduction was performed.

## Existing coverage gap

Focused tests use `get(effect_id)` to inspect the active attempt. `test_effect_id_new_attempt_requires_terminal_and_explicit_authorization` calls `mark_terminal(effect_id)` with the default selector before creating the next attempt. No direct tests were identified for valid historical selection, omitted/None versus empty selector behavior, malformed explicit selectors, explicit `mark_terminal` selection, or no-mutation on rejected selectors.

This differs from Unit 151's release-grant ID validation: Unit 152 concerns optional attempt selection in the fake outbox and a downstream state-changing caller.

## Proposed delta M152-01 — selector contract and regression tests

Owner-gated proposal:

1. Preserve `None` as the sole signal to select the active attempt.
2. Decide how a supplied non-None selector is validated. Candidate: require a non-empty string before lookup; exact exception type/message remains a contract decision, not an inferred existing rule.
3. Preserve exact historical-attempt selection for valid explicit IDs, even when a newer attempt is active.
4. Add direct `get` tests for omitted/None, valid historical ID, empty string, whitespace-only string, integer, boolean and unhashable list/dict.
5. Add a `mark_terminal` regression with a valid active attempt and malformed explicit selector; assert rejection and an unchanged complete `records` snapshot. Include a valid explicit historical-selector control where lifecycle state permits.
6. Preserve default-selector terminalization and new-attempt authorization behavior.

Do not silently convert malformed explicit IDs to active-attempt selection. Do not change valid selector semantics, active-attempt choice, lifecycle eligibility, reservation sequencing, retry authorization, lease/fencing or reconciliation. Do not broaden the proposal to effect-ID validation or unrelated methods.

## Coverage classification

| Surface | Current exact-head behavior | Coverage disposition |
|---|---|---|
| `get(effect_id)` / `get(effect_id, None)` | Select active attempt | Used by tests; equivalence not directly asserted |
| `get(effect_id, valid_attempt_id)` | Select named attempt | No direct historical-selection test identified |
| `get(effect_id, "")` | Falls back to active attempt | No direct test; selector ambiguity |
| `mark_terminal(effect_id, "")` | May terminalize active attempt via fallback | No direct test; state-changing consequence |

The fake outbox remains an in-memory conformance model, not durable storage or a production security boundary. This finding establishes no concurrency, persistence, provider authority or real dispatch behavior.

## Status and next step

- Unit 152 complete as an audit deliverable.
- Source and tests unchanged; no test command, CI, browser, runtime, provider, host or device check was run.
- G2 remains design-only; implementation remains unauthorized.
- WP-09 remains blocked. Issue #1 remains OPEN with all seven acceptance criteria unchecked.
- Next: Unit 153, continue exact-head public-helper inventory without duplicating Units 135–152.
