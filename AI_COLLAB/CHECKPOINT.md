DONE: Unit 69 — compared the complete historical and active T8 formatter/test sources; classified the exact source delta.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Starting HEAD: d6266adcc09344ef349dd94b6af10d6ff89dd67d
Content commit: 5ba740019733bfda272720125c2e0b80b677a504
Final checkpoint: committed with this continuity update.

Verified source pins:
- Historical formatter 2459137b6f8d4b6bfadd6218e5a9bd92e75b0817; tests 85109f056009d65a274e9306deb39b68e1fefbd2 at 1b0e8fa422a290a62989d60bfeb610ec8a788d4b.
- Active formatter a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205; tests 94769a987c4981e20f423b400e01b3eeae8dde78.
- Formatter diff: only manifest regex/lookup/classification and an always-emitted Request manifest line were added. All historical formatter lines remain unchanged.
- Test diff: two methods added; historical 12 remain unchanged (active count 14).
- New audit: ISSUE1_T8_HISTORICAL_ACTIVE_FORMATTER_FULL_DIFF_AUDIT_20261205.md. INDEX/NEXT_TASK updated.

No output rendering, golden capture, code/test edits or execution. Exact T8 bytes NOT CAPTURED; golden acceptance BLOCKED. D-INT-04 A/B/C unselected; T7 BLOCKED. Issue #1 OPEN; C0 BLOCKED / INCOMPLETE. CI/device/host NOT RUN; PR #2/#3/#4 untouched.

Next: Unit 70 — reconcile active T8 report-shape delta with owner-facing compatibility wording; do not imply approval from the format-1 label.
