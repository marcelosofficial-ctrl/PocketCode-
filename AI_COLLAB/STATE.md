# STATE: PocketCode

Updated: 2027-01-01 after U1000–U1005. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U1000 navigator.bluetooth `3c877e2d0371bae8ad1fc4c4d4bb19a75225d4e6`; U1001 navigator.usb `2cafc1ad4419e1778c9d3d4a5c22c2fb101e6d1d`; U1002 navigator.serial `148a24aa2151b0fd1e3de37464b86027c5bd9888`; U1003 document.hasFocus `fd2fa70713fef47c3bef1a8a04830d6b6bf1048b`; U1004 speechSynthesis `bc71c5ce3e2e8b9cf5674646c99e07591442546f`; U1005 clipboard.read `c00963df606ee861b0d92eb64c15225a8c9098f9`. Prior batches through U999 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1000-01 through M1005-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
