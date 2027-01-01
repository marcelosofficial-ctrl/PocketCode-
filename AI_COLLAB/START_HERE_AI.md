# START HERE (AI chats): PocketCode
Updated 2027-01-01; T1–T9 complete; U244–U1124 G2 audits complete. Next: continue sequential G2 boundary audits.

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

2026-12-28: the v1 web app is in `docs/`; read `docs/HANDOFF.md` first (D-V1). The G2 audit line below is unchanged.

Owner selections: D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B. T1–T9 are complete. U1119 `getCurrentPosition` through U1124 `MediaDevices.enumerateDevices` are source-pinned audits. No checker/test/preview/SECURITY edits. Tests/CI NOT RUN. Issue #1 remains OPEN. Next: re-scan for further absent APIs. Do not implement M-proposals without approval. Stay on this PocketCode branch.

## APPROVED QUEUE
1. [DONE] Grant-model tests. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head run 47030621343 (#82) verified SHA 018be711580cbdaafd7d340a8b020fa86288014e.

## BACKLOG
G2 units through U1124 are source-pinned audits. U1124 report: `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_ENUMERATE_DEVICES_AUDIT_20270101.md` (commit `46260d0812c22a8052d31cae280affaf6d347406`). M1124-01 remains owner-gated. See INDEX.md, CHECKPOINT.md, and HANDOFF-NEXT-AI.md.
