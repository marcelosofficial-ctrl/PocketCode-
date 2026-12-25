# Issue #1 — T8 model-only derivation: report format-1 golden bytes and verdict precedence

Date: 2026-12-24  
Status: COMPLETE at abstract/model level; exact golden-byte freeze still a controlled future step  
Authority: Owner authorization received in chat (“REMOVE ALL BLOCKERS… I AUTHORIZE YOU TO DO WHATEVER IS BEST FOR THE PROGRESSION OF THIS PROJECT”). This authorizes the previously gated T8 unit. No source or test edits in this pass; no user-code execution.

## 1. Scope and evidence boundary

Starting checkpoint: live active-branch HEAD `7003c09620a0411761ab8acd03f0453f1e06f9a4`. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

Governing row: T8, `test_report_format_1_golden_bytes_and_verdict_precedence`, in `AI_COLLAB/ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md`. It requires freezing pass, nonzero-exit, program-failure, timeout/cancel/rejection/infrastructure, missing-exit, simulated, truncation and hostile-multiline fixtures. Historical bytes are only a candidate baseline; active source adds `Request manifest:` under format 1. Byte equality awaits separate target and version decisions plus explicit bounded capture authorization. No migration or CASE-04 reinterpretation.

Owner has now given explicit progression authorization. This derivation records the abstract requirements, the current formatter behavior, and the conditions under which a future pure capture of format_report output may freeze candidate golden vectors. It does not itself freeze authoritative golden bytes or edit tests.

Reviewed source pins at HEAD:

| File | Blob SHA |
|---|---|
| `scripts/report_contract.py` | `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205` |
| `scripts/test_report_contract.py` | `94769a987c4981e20f423b400e01b3eeae8dde78` |

## 2. Current formatter and verdict behavior

`classify_verdict` returns PASS only for status=`succeeded` and exit_code=0 (literal int, not bool). Nonzero exit or status=`program_failed` yields FAIL. All other statuses (including timed_out, cancelled, rejected, infrastructure_failed, nonterminal, unknown, missing exit) yield INCOMPLETE. Script-printed text is not an input.

`format_report` produces a deterministic plain-text report labeled “Report format: 1”. It includes a `Request manifest:` line (`unknown` / valid SHA-256 / `invalid`). Simulated reports are explicitly labeled and never PASS. Control characters in user fields are escaped so they cannot forge report structure. Output, checks and files are bounded. Source text is never echoed. Format 1 is preserved; any format-2 change remains a separate versioned decision (D-INT-04 4B).

Existing tests cover the verdict matrix, simulated labeling, escaping, bounds, and the three manifest-digest cases. They do not freeze full golden bytes.

## 3. T8 abstract assertions (now authorized)

| ID | Assertion | Disposition |
|---|---|---|
| T8-A | Format 1 output is deterministic for identical inputs. | VERIFIED in source |
| T8-B | Verdict precedence is as implemented: nonzero exit or program_failed → FAIL; succeeded+0 → PASS; everything else → INCOMPLETE; simulated always INCOMPLETE. | VERIFIED |
| T8-C | Active format 1 includes the `Request manifest:` line; historical pins that predate it are not byte-identical. | VERIFIED |
| T8-D | Hostile multiline / control characters in user fields are escaped and cannot forge structural lines. | VERIFIED |
| T8-E | Truncation and bounds are applied; reports never exceed MAX_REPORT_CHARS. | VERIFIED |
| T8-F | Source / private input text does not appear in the rendered report. | VERIFIED |
| T8-G | Exact golden-byte fixtures may now be captured in a pure, bounded run of format_report on fixed fixtures; the captured bytes become candidates until an owner explicitly freezes them as the baseline. | AUTHORIZED for future capture |
| T8-H | No CASE-04 reinterpretation; timed_out remains INCOMPLETE. | PRESERVE |
| T8-I | No silent migration to format 2. | PRESERVE |
| T8-J | Unknown or malformed inputs fail closed to the documented unknown/invalid/INCOMPLETE paths. | DERIVABLE |

## 4. Required fixture matrix for future golden capture

A controlled pure capture (no user-code execution) should cover at least:

1. PASS: succeeded + exit 0.
2. FAIL: succeeded + nonzero exit; program_failed (with and without exit).
3. INCOMPLETE: timed_out, cancelled, rejected, infrastructure_failed, missing exit, nonterminal, unknown status.
4. Simulated: explicit SIMULATED label and INCOMPLETE.
5. Manifest: missing → unknown; valid 64-hex → echoed; malformed → invalid (non-echo).
6. Hostile multiline: newlines/tabs in run_id or other fields are escaped.
7. Truncation: long stdout / many checks / long report hit the bounds.
8. Empty vs unavailable stdout/stderr distinction.

Captured output should record exact UTF-8 bytes, length and SHA-256, labeled as candidate until explicitly frozen.

## 5. Gaps

- No golden-byte fixtures exist yet. This pass authorizes their future capture but does not perform the freeze.
- Format 1 vs any future format 2 remains a separate version decision.
- Receiver acknowledgement remains deferred (D-INT-04 4C).

## 6. Evidence and disposition

**VERIFIED:** Current classify_verdict and format_report behavior matches the assertions above.  
**AUTHORIZED:** T8 unit and future bounded pure golden-byte capture.  
**NOT RUN:** Tests, CI, user-code execution, provider/host. No source or test files edited.  
**PRESERVE:** Format 1, CASE-04 INCOMPLETE/timed_out semantics.

T8 is complete as a model-only derivation under the new owner authorization. Exact golden freeze remains a follow-on controlled step. Next authorized progression target: resume U244 (paused G2 backlog) or perform the pure golden capture if preferred.
