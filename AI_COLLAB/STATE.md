# STATE: PocketCode

Updated: 2026-12-24 after T8 model-only derivation under owner authorization. Current facts; see INDEX.md for detailed evidence.

## Current authoritative interoperability queue (2026-12-24)

T1 through T9 model-only derivations are complete. T8 report: `AI_COLLAB/CHATGPT_ISSUE1_T8_MODEL_ONLY_DERIVATION_20261224.md`, commit `d17fc110f25caae1db0c1e193c53677448b21850`. T8 documents format-1 verdict precedence (nonzero exit or program_failed → FAIL; succeeded+0 → PASS; else INCOMPLETE; simulated always INCOMPLETE), deterministic rendering, Request-manifest line, escaping and bounds. Owner authorization now covers future bounded pure golden-byte capture; exact freeze not yet performed. Tests/CI NOT RUN; source/tests unchanged. Prior T1–T7 and T9 reports exist. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: resume U244.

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
Public web research pre-authorized when useful. Does not authorize spend or private data disclosure. Owner has additionally authorized progression past prior model-only gates.

## Owner-selected D-INT decisions
D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B.
T1–T9 complete. Next: U244.
