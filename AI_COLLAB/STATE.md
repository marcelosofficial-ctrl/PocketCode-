# STATE: PocketCode

Updated: 2026-12-27 after U992–U999. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U992 prepend `1f80029b55b34bf858a7fffd895808b23274e589`; U993 replaceChildren `d56cac4cda3e445e3fd42baadd0da5652144dd02`; U994 replaceWith `c0f0a062f7f8a63f89d9b78df5b5b0ca6a4055e3`; U995 getBoundingClientRect `0f5462124372bd9e45a1a9be372533ffddb40e1d`; U996 scrollIntoView `cf4dbf89bdc4ddbb6f279cb3ce0520797443877d`; U997 id `10b00f63873d696e6edb356b30da9146e33e6807`; U998 select `55df5e6c7cdc295d4837605e4e2fe9e8c1f557f5`; U999 setSelectionRange `a50e4007e000998ca642a1e91bc4ee730a0674db`. Prior batches U694–U991 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M992-01 through M999-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

## Current gates
- Issue #1 remains OPEN with seven unchecked acceptance criteria.
- WP-08/WP-09 remain BLOCKED. No host/runtime selected.
- G2 units are source-pinned audits; M-proposals owner-gated. Current tests NOT RUN.
- D-01..D-04 remain owner decisions. D-INT selections recorded.

## Product and hard constraints
- Phone-first, provider-neutral, $0 only. GitHub Pages is preview only.
- Explicit paste/import only. Untrusted code needs external constraint.
- Preserve distinct IDs. Unknown evidence never becomes PASS/FAIL by inference.
- PocketCode and RevDev remain separate. No secrets. Stay on this branch.

## Repository and CI
- Active branch `pocketcode-ai-workflow-director-research-2026-10-28`. Always fetch live HEAD.
- Latest known green static run: 51700581396 on 9230ee7 (549 tests OK). Does not execute user code. No current-tree execution evidence claimed.

## Owner research authorization
Public web research is pre-authorized when useful. It does not authorize spend or private-data disclosure. Owner authorized progression past the prior model-only stop and multi-unit documentation passes.

## Owner-selected D-INT decisions
D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B.
T1–T9 complete. Next G2 boundary audit.

## 2026-12-28 v1 web app
Built in `docs/` (D-V1 in DECISIONS.md). Desktop Chromium only; phones NOT RUN; not published. Handoff: `docs/HANDOFF.md`.
