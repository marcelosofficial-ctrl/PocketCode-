DONE: Unit 67 — cross-checked digest-validation coverage wording in the D-INT-04 owner response packet and decision register.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Starting HEAD: 9645ab665b98141d6040eeb0692c6570992a506d
Unit 67 content commit: d8871717cfbee50171beda56396f64ac650030a1

Reconciliation:
- Owner response packet and decision register now describe the active caller-mapping `Request manifest:` line while preserving the unresolved format-1 compatibility question.
- Both documents distinguish actual assertions from untested input classes. Tests cover one valid lowercase 64-hex digest, missing key -> `unknown`, and one malformed string -> `invalid` without echo.
- Explicit `None`, empty string, uppercase, wrong length, non-hex, whitespace/newline and non-string classes have no separate assertions.
- Lexical validation is not digest computation, receipt binding, attempt provenance or proof that a supplied digest belongs to source bytes.
- INDEX, START_HERE and NEXT_TASK updated. Unit 68 queued: audit T8 digest claims and separate test coverage, source behavior and golden-byte evidence.

Gates unchanged:
- D-INT-04 A/B/C remain unselected; T7 BLOCKED.
- Exact T8 rendered bytes NOT CAPTURED; golden acceptance BLOCKED pending owner-approved compatibility target.
- Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.
- No format/migration/payload/key/acknowledgement/verdict/acceptance policy selected or changed.
- No code/tests/workflows/issues/PRs changed. Formatter/tests, CI, device and host NOT RUN.
- Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4.

Next: Unit 68 — source-only audit of digest-validation claims in the T8 deterministic specification and active formatter notes.