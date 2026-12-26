# START HERE (AI chats): PocketCode
Updated 2026-12-26; T1–T9 complete; U244–U505 G2 audits complete, with gaps U490–U495, U497, U499, U500, U502, and U504, plus earlier gaps. Next: continue sequential G2 boundary audits.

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

Owner selections: D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B. T1–T9 are complete. U496 `getCurrentPosition`, U498 `sendBeacon`, U501 `crypto.subtle`, U503 `showModal`, and U505 `window.origin` are source-pinned audits. U497, U499, U500, U502, and U504 were not issued because share, bluetooth, usb, locks, and caches files already exist. Do not create another designMode, Notification, or requestIdleCallback file. `indexedDB`, `localStorage`, and `sessionStorage` are already forbidden. No checker/test/preview/SECURITY edits. Tests/CI NOT RUN. Issue #1 remains OPEN. Next already absent: `watchPosition`, `crypto.getRandomValues`, `navigator.serial`, `navigator.hid`, `document.activeElement`, `checkVisibility`. Re-scan before writing. Do not implement M-proposals without approval. Stay on this PocketCode branch.

## APPROVED QUEUE
1. [DONE] Grant-model tests. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head run 47030621343 (#82) verified SHA 018be711580cbdaafd7d340a8b020fa86288014e.

## BACKLOG
G2 units through U505 are source-pinned audits, with the gaps named above. See INDEX.md, CHECKPOINT.md, and HANDOFF-NEXT-AI.md.
