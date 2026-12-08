# Unit 182 — execution-projection exit provenance text-guard audit

Date: 2026-12-08  
Branch: pocketcode-ai-workflow-director-research-2026-10-28  
Audited source HEAD: 3cf8c7969ee9796ad71d02e3bc2b0a88a70c4265

## Scope and exact pins

A distinct follow-up to Unit 181, limited to the ExitObservation.producer and .kind text-validation boundary in project_verdict(). This does not revisit signal-number validation, lifecycle validation, coordinator policy, or runtime evidence.

- scripts/execution_projection.py: f32237c8c5ee5d62b0416b3dd867515ce567c21b
- scripts/test_execution_projection.py: cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1

## Verified source behavior

After confirming the observation is an ExitObservation, the helper checks that its attempt ID is nonblank and matches the expected attempt. It then applies _valid_text() to both producer and kind; that predicate accepts only strings with non-whitespace content. If either field fails, projection returns INCOMPLETE, reason exit_provenance_fields_invalid, preserving the current lifecycle status and leaving child_exit_code=None.

These text-shape checks precede sequence and kind-specific authority checks. Consequently:
- malformed/blank producer or kind is classified as exit_provenance_fields_invalid;
- a well-formed but unauthorized producer is handled by the later kind-specific branch (for example, natural_exit_source_not_child_wait);
- a well-formed unknown kind reaches exit_observation_kind_unknown.

This audit does not propose changing those distinctions or accepting additional types.

## Existing test coverage

The suite covers valid natural-child, wrapper, embedded-interpreter and signal observations; stale attempt IDs; a wrapper claiming child provenance; embedded source restrictions; and valid-but-unknown lifecycle status. These exercise several semantic provenance branches.

No focused test directly supplies blank, whitespace-only, non-string or otherwise malformed ExitObservation.producer and ExitObservation.kind values. In particular, existing wrong-producer tests use well-formed strings and therefore do not exercise the shared text-shape guard. This is a test-coverage gap; no source defect is established.

## Proposed regression delta — M182-01 (owner-gated)

If separately authorized, add a table-driven test for each of producer and kind using representative malformed values: None, empty string, whitespace-only string, integer, and list. Construct otherwise valid, attempt-matched ExitObservation records and assert for every case:

1. verdict is INCOMPLETE;
2. reason is exactly exit_provenance_fields_invalid;
3. child_exit_code is None.

Retain valid-text controls to show the later semantic branches remain distinct: an unknown but nonblank kind reaches exit_observation_kind_unknown, and a nonblank unauthorized producer for natural_exit reaches natural_exit_source_not_child_wait. These controls must not be conflated with malformed text.

No broader matrix for every observation field is proposed here. Do not alter dataclass types, accepted producer/kind vocabulary, reason strings, normalization, or verdict precedence.

## Authorization and verification boundary

- G2 source/test implementation remains unauthorized; M182-01 is a proposal only.
- No source, test, preview, runtime or configuration files were changed.
- No Python tests, static checker, CI, browser, provider, host, integration or device run was performed.
- Issue #1 remains OPEN with seven unchecked acceptance criteria and zero comments at this audit.
- WP-09 remains BLOCKED; no execution profile, host, runtime, storage, transport or provider decision is inferred.

## Completion

Unit 182 is a distinct exact-head coverage audit. Next: Unit 183, refresh the live queue and continue the non-duplicative G2 public-helper/checker inventory. Re-fetch branch and pins before any follow-on work.
