# START HERE (AI chats): PocketCode
Updated 2026-12-06; through Unit 85; next 86.

## Rules
0. Refresh queue; stale blockers are not evidence.
1. GitHub only; no coding workspace/handoff or other-chat messages.
2. One unit per continue; max 6 commits/25 calls.
3. No preliminary checkpoint; finish with DONE, SHAs, next step.
4. CI claims need run IDs; label VERIFIED/INFERRED/UNKNOWN/NOT RUN.
5. Ignore empty sources/ and .codex/.chatgpt-projects; retry once, then Contents API; verify branch.
6. No locks/threading; leave PR #2/#3/#4 untouched; files under 1,500 words; no secrets.
7. Finish first unfinished unit.

## APPROVED QUEUE (first unfinished unit; then first BACKLOG item).
1. [DONE] Grant-model tests: envelope identity, transition replay/order and outbox idempotence, event preservation and unknown-identity rejection. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head run 47030621343 (#82) verified SHA 018be711580cbdaafd7d340a8b020fa86288014e, Python 3.12.16, 284/284 tests; both jobs passed and mirror skipped. Later docs-only commits are not covered.

## BACKLOG (the project continues here when the list above is all DONE)

1–72. [DONE] Historical research and evidence: backend/runtime comparisons, error fixtures, host/security and $0 gates, manifest/receipt/report provenance, D-INT-01..05 decisions/contracts/tests, T1–T9, T7 publication and T8 golden-byte audits. No runtime/provider/host choice inferred. Detailed records remain in NEXT_TASK.md, INDEX.md and indexed issue-1 documents.

73. [DONE] Planned intake; no runtime/host choice.
74. [DONE] Verified files/workflows; no Actions/deployment.
75. [DONE] Owner-approved intake: editable draft, file metadata, disabled Run, sample handoff; no execution.
76. [DONE] Intake fixes; static checks NOT RUN.
77. [DONE] Atomic selection/rejection, repeats, clear, inclusive limits; NOT RUN.
78. [DONE] Accessibility/layout/quiet typing; four tests.
79. [DONE] Checker fixture/bounds/accessibility/network guards; eight tests, NOT RUN.

80. [DONE] Selection/copy edge cases and fallback; NOT RUN.
81. [DONE] Single-channel status feedback; seven tests (44), NOT RUN.
82. [DONE] Editor/picker labels/help/focus; seven tests (51), NOT RUN.
83. [DONE] Starter/file boundaries and generic handoff clarified; five tests (56), NOT RUN.
84. [DONE] Session lifecycle and selection transitions audited; five regressions (61 total), NOT RUN.
85. [DONE] Audited status, focus indicators and narrow-screen wrapping; six regressions (67 total), NOT RUN; commits 1bd1870/a22ab03.
86. [NEXT] Audit remaining task-intake semantics and copy clarity; source-only, no browser/device/CI.
