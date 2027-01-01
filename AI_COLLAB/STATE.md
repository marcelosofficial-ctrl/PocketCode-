# STATE: PocketCode

Updated: 2027-01-01 after U1036–U1041. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U1036 Notification `b4bdac2f9d3982300539afd79d8effc34021402f`; U1037 PushManager `e7dafc10a2e8a66bbc5d166553507ffffd63cae0`; U1038 SyncManager `77eb92efaf5da695e3912ff2004be9d9f476ea88`; U1039 caches.open `004c5d3afbf753a73662ef923e602f197657121d`; U1040 clients.matchAll `b7f1a6654ae77d9507514fb04e38a66dd02bb24d`; U1041 FetchEvent `fe5124df264cc1b9794f5465f17c175e15898b39`. Prior batches through U1035 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1036-01 through M1041-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
