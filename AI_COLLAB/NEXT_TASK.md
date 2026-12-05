# NEXT TASK — PocketCode

Updated 2026-12-05. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Completed — Unit 52: D-INT-04 report/format-1 source delta

At baseline HEAD `b8198e370e1ce0bd55e27e3b0ff7bea17cbcde1f`, reconciled `06497fc` against the D-INT-04 matrix, owner packet, T7/T8 inventory and pinned format-1 source baseline. Added/indexed `AI_COLLAB/ISSUE1_DINT04_REPORT_MANIFEST_LINE_AUDIT_20261205.md`. Active formatter/test blobs: `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205` and `94769a987c4981e20f423b400e01b3eeae8dde78`; publication model: `fb35c47e5b423f2b56b6631095b24a595b0a8a18`.

The `Request manifest:` line remains under the format-1 marker. It displays a caller-supplied lowercase 64-hex string after lexical validation, or `unknown`/`invalid`; it does not recompute/authenticate the digest or bind it to a receipt. New tests cover display/placeholders and source-text non-echo, not exact bytes or compatibility. Publication remains outcome/time/key based and receives no rendered report bytes or digest. Historical T8 pins retained. Exact rendered bytes NOT CAPTURED; T7 BLOCKED; T8 golden acceptance BLOCKED; D-INT-04 OPEN. No owner policy inferred. Tests/CI/device/host NOT RUN.

## Next unit — Unit 53

Trace active call sites/data path for `format_report` and `request_manifest_sha256`. Determine whether a composition/caller passes the receipt's optional digest into the formatter or whether the line is helper-level capability only. Map exact call sites and source/test methods. Keep display, receipt binding, report-payload identity and host/receiver proof distinct. No code/tests or policy inference.

## Resume constraints

GitHub connector only on `pocketcode-ai-workflow-director-research-2026-10-28`. Read BOOT, START_HERE, STATE, NEXT_TASK, CHECKPOINT and INBOX fresh; verify live HEAD, latest commits, Issue #1 and comments. One unit per continue; maximum six commits and 25 GitHub calls. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. No PR #2/#3/#4 edits, stack selections, paid service, live execution or Pyodios rerun. Tests/CI/device/host NOT RUN unless separately authorized and actually performed.
