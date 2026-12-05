DONE: Unit 52 — D-INT-04 report manifest-line and format-1 source-delta reconciliation.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`
Unit start HEAD: `b8198e370e1ce0bd55e27e3b0ff7bea17cbcde1f`
Unit 52 documentation commit: `4b81b61261d6d8ebf4e9047dded38692e2bf2ea4`
Checkpoint follow-up commit: `6e29d701728da2c86a85d353d7b9e9fb46f0fa70` (this file only)
Live branch HEAD after checkpoint follow-up: verify on next resume.

Reconciled active formatter/test/publication source pins and the 06497fc patch with the D-INT-04 matrix, owner packet, T7/T8 inventory and historical format-1 baseline. Added/indexed `AI_COLLAB/ISSUE1_DINT04_REPORT_MANIFEST_LINE_AUDIT_20261205.md`. The report adds `Request manifest:` under the unchanged format-1 marker. Lowercase 64-hex validation is lexical only; absent/empty values become unknown and malformed values invalid. The formatter does not recompute or authenticate the digest. The two new tests assert display/placeholders and source-text non-echo, not exact bytes, receipt binding or consumer compatibility.

Publication remains receipt/destination/key plus caller-supplied outcome/time; no rendered report bytes, format, length/digest or receiver acknowledgement enter the publication method. Historical T8 source/blob pins remain intact. Exact rendered output bytes NOT CAPTURED; T7 BLOCKED; T8 golden acceptance BLOCKED pending owner compatibility target; D-INT-04 OPEN. No format freeze/evolution/migration or owner choice inferred.

No tests/CI/device/host run; no code/test/workflow/issue/PR edits. Issue #1 OPEN; seven criteria unchecked; zero comments. D-INT-01..05 OPEN; C0 BLOCKED / INCOMPLETE. PRs #2/#3/#4 untouched.

Next: Unit 53 — trace active `format_report` call sites and `request_manifest_sha256` propagation from receipt to formatter; distinguish helper-only display from composed caller behavior.
