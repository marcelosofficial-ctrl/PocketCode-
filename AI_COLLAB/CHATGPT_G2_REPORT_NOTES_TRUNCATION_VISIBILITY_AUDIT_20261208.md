# Unit 184 — report notes truncation visibility audit

Date: 2026-12-08  
Branch: pocketcode-ai-workflow-director-research-2026-10-28  
Audited source HEAD: 15a2e6110ccf88fc22ade866cf82864d1485c7ed

## Scope and acceptance

Continue the G2 report-helper inventory with one distinct bounded rendering path: `format_report()`'s uncertainty/notes collection. Avoid repeating Units 138 (output-file count), 164 (check-list count), and 183 (duration policy). Pin active source, tests and proposed contract; establish the exact omission behavior; separate settled source facts from any owner-approved presentation change.

## Exact pins

- `scripts/report_contract.py`: `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`
- `scripts/test_report_contract.py`: `94769a987c4981e20f423b400e01b3eeae8dde78`
- `PRODUCT/EXECUTION_CONTRACT.md`: `128a00a9b2a335514814cab76fb5781fe8f9f858`

## Verified current behavior

The formatter reads `notes = result.get("notes", [])`. When notes is a non-empty list, it renders only `notes[:20]`, applying `_safe_text(note, 500)` to each rendered note. For missing, non-list or empty notes it emits the generic line `No additional notes supplied.`

For a non-empty list with more than 20 entries:
- only the first 20 entries are rendered, in input order;
- later entries are silently omitted;
- no note-count omission marker is emitted;
- the `Truncation:` section reports stdout, stderr and check-list flags only; there is no notes row.

The final `MAX_REPORT_CHARS` cap may independently truncate the complete report and append its global marker, but it does not disclose a notes-only omission when the assembled report remains below that character cap. Per-note `_safe_text` truncation can also occur independently and uses its own field marker.

## Existing test coverage

The focused `test_report_contract.py` suite has no reference to `notes` and no test for zero, one, 20 or 21 notes, per-note truncation, or note omission visibility. Existing tests for check-list and total-report bounds do not cover this distinct notes slice. The prior G2 report audits cover output-file count, check-list count and duration, not notes rendering.

## Finding and contract relationship

**VERIFIED source behavior:** a fixed 20-note prefix is rendered with no indication that further notes were omitted.

**VERIFIED proposal text:** the proposed execution contract says the report should preserve exact uncertainty/missing-field information and that every truncation is explicit. The contract is explicitly proposed, not an approved/frozen report schema. Therefore this is a source-to-proposal alignment gap and an owner-gated presentation decision, not authority to change format 1 unilaterally.

## M184-01 — owner-gated proposal

Decide whether notes beyond the existing 20-entry bound must be disclosed as omitted. Recommended narrow behavior, if approved:
1. Preserve the current first-20 ordering and 500-character per-note bound.
2. When the original list has more than 20 entries, append an explicit count of additional notes omitted.
3. Add a `notes` entry to the truncation summary (or an equivalent explicit marker) so omission is machine-/human-visible.
4. Add boundary tests for 20 versus 21 entries, asserting all first 20 remain visible and the 21st is omitted with an exact one-item marker; include a shorter-list control.
5. Keep the overall report-character cap test separate so it cannot mask the note-count behavior.

Do not silently increase the note count, remove its bound, reorder notes, change per-note length, infer notes as trusted evidence, or bump report format without a separate decision. No source/test edits are authorized by this audit.

## Evidence and limits

- **VERIFIED:** exact active-branch source/test/contract blobs and the 20-entry slice, per-note safe-text bound, truncation summary keys and final report cap.
- **VERIFIED:** no notes-specific test in the focused formatter suite.
- **INFERRED:** a 21st note can disappear without a notes-specific disclosure when the complete report remains under 12,000 characters.
- **NOT RUN:** Python tests, CI, browser, runtime, provider, host, integration or device checks.
- **NOT CHANGED:** no source/test/contract files; G2 implementation remains unauthorized. M184-01 is a proposal only.
- Issue #1 remains OPEN with seven unchecked acceptance criteria and zero comments. WP-09 remains BLOCKED.

## Completion

Unit 184 is complete as a source-grounded report-helper audit. Next: Unit 185, refresh the live queue and continue the non-duplicative G2 public-helper/checker inventory. Do not implement M184-01 without separate owner authorization.
