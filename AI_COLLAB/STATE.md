# STATE: PocketCode

Updated: 2026-12-24 after T9 model-only derivation. Current facts; see INDEX.md for detailed evidence.

## Current authoritative interoperability queue (2026-12-24)

T1 through T7 and T9 model-only derivations are complete. The authorized model-only track is finished. T9 report: `AI_COLLAB/CHATGPT_ISSUE1_T9_MODEL_ONLY_DERIVATION_20261224.md`, commit `c45287f375cfa36b2095ca9b63693c90562975d8`. T9 derives that artifacts are bound to their effect and attempt; same logical name cannot make A’s bytes appear as B’s; digest/length/version/quarantine/membership/latest-receipt mismatches reject; exact identical staging is idempotent. The model associates caller-supplied bytes with an attempt; it does not prove real process provenance. Tests/CI NOT RUN; source/tests unchanged. Prior T1–T7 reports exist. Owner authorized T1–T7 and T9 extension model-only, one unit per pass; no test edits or execution. T8 unauthorized; D-INT-04 4C deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. U244 paused backlog, not completed/discarded. Next step requires an owner decision.

## Current gates
- Issue #1 remains OPEN with seven unchecked acceptance criteria.
- WP-08/WP-09 remain BLOCKED. No host/runtime selected.
- G2 units are source-pinned audits; M-proposals owner-gated. Current tests NOT RUN.
- D-01..D-04 remain owner decisions. D-INT selections recorded.

## Product and hard constraints
- Phone-first, provider-neutral, $0 only. GitHub Pages is preview only.
- Explicit paste/import only. Untrusted code needs external constraint.
- Preserve distinct IDs. Unknown evidence never becomes PASS/FAIL by inference.
- PocketCode and RevDev remain separate. No secrets.

## Repository and CI
- Active branch `pocketcode-ai-workflow-director-research-2026-10-28`. Always fetch live HEAD.
- Latest known green static run: 51700581396 on 9230ee7 (549 tests OK). Does not execute user code. No current-tree execution evidence claimed.

## Owner research authorization
Public web research pre-authorized when useful. Does not authorize spend or private data disclosure.

## Owner-selected D-INT decisions
D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B.
T1–T7 and T9 complete. T8 unauthorized. Authorized model-only track finished.
