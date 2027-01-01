# STATE: PocketCode

Updated: 2027-01-01 after U1006–U1011. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U1006 navigator.vibrate `2e60cb793f089df3165d67a29b3ea379b729a32d`; U1007 navigator.share `4cff761fef37ea4346b81fb35af19527dc5cea37`; U1008 fullscreenElement `dc5a512abe52fa2d415fe103ad250d32835ab79b`; U1009 matchMedia `bba7feee3c79799908169b75bf6c156688ef266a`; U1010 screen.orientation `5d98499854341bc1a0d4d92eefdfb2f5d14a4683`; U1011 document.visibilityState `81975abf4bf09ef3723646d6814605eba32af378`. Prior batches through U1005 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1006-01 through M1011-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
