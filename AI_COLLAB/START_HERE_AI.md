# START HERE (AI chats): PocketCode
Updated 2026-12-25; T1–T9 complete; U244–U372 G2 audits complete (scheduler.postTask already U270; WebAuthn U227; PaymentRequest U217; Battery U241; Vibration U219; Gamepad U220; visibilityState U320; pushState U294; userAgentData U289; designMode U279). Next: continue sequential G2 boundary audits.

## Rules
0. Refresh queue; stale blockers are not evidence.
1. GitHub connector only; no coding workspace/handoff or other-chat messages.
2. One unit per continue unless the owner has explicitly authorized a multi-unit pass.
3. Finish with DONE, SHAs and next step.
4. CI claims need run IDs; label VERIFIED/INFERRED/UNKNOWN/NOT RUN.
5. Ignore empty sources/ and .codex/.chatgpt-projects; retry once, then Contents API; verify branch.
6. No locks/threading; leave PR #2/#3/#4 untouched; files under 1,500 words; no secrets.
7. Finish first unfinished unit; owner-open decisions remain gates, not permission to guess.
8. Owner pre-authorizes relevant public web searches; do not ask again. Research permission does not authorize spend, account creation, provider workloads, external submissions or sharing private data.

## CURRENT PRIORITY

Owner selections: D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B. T1–T9 model-only derivations are complete. U370 `document.documentElement` through U372 `navigator.plugins` are source-pinned audits. scheduler.postTask was already covered as U270. WebAuthn was U227; PaymentRequest was U217; Battery was U241; Vibration was U219; Gamepad was U220; visibilityState was U320; pushState was U294; userAgentData was U289; designMode was U279. No checker/test/preview/SECURITY edits. Tests/CI NOT RUN. Issue #1 remains OPEN. M370-01 through M372-01 remain owner-gated. Next: continue sequential boundary scan for remaining web APIs not yet covered. Do not implement M-proposals without approval. Stay on this PocketCode branch.

## APPROVED QUEUE
1. [DONE] Grant-model tests. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head run 47030621343 (#82) verified SHA 018be711580cbdaafd7d340a8b020fa86288014e.

## BACKLOG
G2 units through U372 are source-pinned audits. M-proposals remain owner-gated. See INDEX.md and CHECKPOINT.md.
