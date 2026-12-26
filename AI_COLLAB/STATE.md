# STATE: PocketCode

Updated: 2026-12-26 after U676, U677, U684, and U686–U693. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U676 PublicKeyCredential `15c0e5ff5a95593673c5702af047f190a1588a79`; U677 PaymentResponse `dc2a6c657aabd46e3b582867bee54fe6f870a6bd`; U684 FaceDetector `87127506dcc0136dc142af0765fb6a8a698491c1`; U686 OTPCredential `ed2b49c992efe68b3566a6fad9abb591e99c057f`; U687 orientation.lock `957c601ba6d78470b30bc5edb03719b7b6c82cfe`; U688 paintWorklet `c62aa2949f1d51eaf533e4efaa8e6ee370c87c94`; U689 ImageCapture `86cdac3999f8dabacd78073c53996b81190e19f4`; U690 FileSystemObserver `b89623c4ee1f4aa844b543639e10c87c51e1b59d`; U691 ScrollTimeline `1042972ef8baa3cab026c216781511a1eb588994`; U692 computedStyleMap `2cf7664c5ada648fb51ea2f9d3f566c27754d18c`; U693 traverseTo `d0eff28d66398f7b3c4d936dbbeca6890ea5839a`. U678–U683 and U685 were not issued because those files already exist. `Worker(` does not spell `paintWorklet`. `innerHTML` does not spell `parseHTMLUnsafe`, and that file already exists. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M676-01, M677-01, M684-01, and M686-01 through M693-01 remain owner-gated. Issue #1 OPEN. Next: layoutWorklet, ViewTimeline, orientation.unlock, getComputedStyle, history.back, or IdentityCredential.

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
