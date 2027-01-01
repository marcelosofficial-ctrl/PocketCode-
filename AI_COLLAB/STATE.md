# STATE: PocketCode

Updated: 2027-01-01 after U1089–U1094. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U1089 xr `f056720278b999c6ab2e00877f37edac795551ea`; U1090 immersive-ar `cd8ae144a030dd9e7ce7b1433fc38a231c991092`; U1091 immersive-vr `a04e241aab4da968c4c12fca90cb4063c09e62ff`; U1092 XRSession `e33a0eafa30d8fcd3409557f4457c566f6742721`; U1093 XRFrame `6a1e7f7c62f39177be2abd1965a05c90e75951d4`; U1094 XRInputSource `95d356bddae78c4406fc917b60b1014ff080e431`. Prior batches through U1088 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1089-01 through M1094-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
