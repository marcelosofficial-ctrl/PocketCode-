# STATE: PocketCode

Updated: 2026-12-24 after T7 model-only derivation. Current facts; see INDEX.md for detailed evidence.

## Current authoritative interoperability queue (2026-12-24)

T1 through T7 model-only derivations are complete; **T9 extension is next**. T7 report: `AI_COLLAB/CHATGPT_ISSUE1_T7_MODEL_ONLY_DERIVATION_20261224.md`, commit `461904771503a645046c1ff7f268a188a955a18c`. T7 derives that publication must bind the exact rendered payload (bytes or digest+length) from an immutable receipt projection and format; same key + identical payload replays the attempt; changed payload/receipt revision/format conflicts according to decided key scope; a new key may perform a copy without re-execution; source text must not leak. Concrete key-scope decision and golden-byte fixtures remain UNKNOWN. Tests/CI NOT RUN; source/tests unchanged. T6 report: `AI_COLLAB/CHATGPT_ISSUE1_T6_MODEL_ONLY_DERIVATION_20261224.md`. Prior T1–T5 reports exist. Owner authorized T1–T7 and T9 extension model-only, one unit per pass; no test edits or execution. T8 unauthorized; D-INT-04 4C deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. U244 paused backlog, not completed/discarded.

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
T1–T7 complete; T9 next. T8 unauthorized.
