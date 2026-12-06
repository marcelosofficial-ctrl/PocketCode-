# Unit 69 — full historical/active T8 formatter source diff

**Scope:** Compare the entire pinned historical formatter and test source with the active branch versions. Classify every source delta without executing the formatter/tests or capturing rendered output.

## Exact revisions

| Artifact | Historical pin | Active branch pin |
|---|---|---|
| Formatter | `2459137b6f8d4b6bfadd6218e5a9bd92e75b0817` | `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205` |
| Tests | `85109f056009d65a274e9306deb39b68e1fefbd2` | `94769a987c4981e20f423b400e01b3eeae8dde78` |

Historical source commit: `1b0e8fa422a290a62989d60bfeb610ec8a788d4b`. Active comparison branch: `pocketcode-ai-workflow-director-research-2026-10-28`, starting HEAD `d6266adcc09344ef349dd94b6af10d6ff89dd67d`.

## Formatter diff result

The complete line-level diff contains additions only; no historical formatter line is removed or modified:

1. Import `re`.
2. Define `_SHA256 = re.compile(r"^[0-9a-f]{64}$")`.
3. Read caller-supplied `request_manifest_sha256`.
4. Classify missing/None/empty as `unknown`; accepted lowercase 64-hex string as the supplied digest; other values as `invalid`.
5. Insert `Request manifest: {manifest}` immediately after Run ID and before Verdict.

The added report line is emitted on every call, including when the mapping has no digest (then it says `unknown`). Thus the source-defined report shape changes for all reports, not only reports carrying a digest. The header still says `Report format: 1`.

The rest of the formatter source is unchanged relative to the historical pin: verdict precedence and boolean-exit exclusion; status normalization; simulated-report handling; safe-text escaping and character bounds; metadata ordering other than the inserted line; checks, stdout/stderr, output-file sections; truncation flags; notes; LF joining; and total-report truncation. This is a source comparison, not proof that callers provide trustworthy metadata.

## Test diff result

The historical file has 12 test methods; the active file has 14. The full diff adds exactly two methods and removes/modifies none of the historical methods:

- `test_report_shows_manifest_digest_and_never_source_text`: representative valid lowercase digest is present; supplied source/script text is not echoed.
- `test_missing_manifest_is_unknown_and_bad_digest_is_not_echoed`: absent key is `unknown`; one malformed string is `invalid` and not echoed.

The two additions do not assert the full report, line order as a complete contract, exact Unicode/UTF-8 bytes, a golden digest, or consumer compatibility. No test was executed in this audit.

## Compatibility interpretation

**Established:** the active formatter source adds a report line while retaining the format-1 label; all other historical formatter logic is unchanged. The added line changes the textual output shape for every call, including missing-digest inputs.

**Not established:** whether this additive field is compatible, incompatible, or an authorized revision of format 1; whether any consumer accepts it; exact rendered bytes; a golden fixture; digest provenance or binding to receipt/publication bytes.

The historical formatter pin is a source reference, not an output fixture. The active source diff is not a rendered-byte capture. Retaining `Report format: 1` does not itself establish compatibility or owner approval.

## Disposition

- Exact T8 rendered bytes: NOT CAPTURED.
- Golden acceptance: BLOCKED pending owner-approved compatibility target and representative inputs.
- D-INT-04 A/B/C: unselected; T7 BLOCKED.
- Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.
- No format/migration/payload/key/acknowledgement/verdict/acceptance policy selected or changed.
- No code, tests, workflows, issues or PRs changed. Formatter/tests, CI, device and host NOT RUN.
- Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4.
