# STATE: PocketCode

Updated: 2026-12-26 after U694–U696, U698, U699, U702, and U703. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U694 layoutWorklet `78cd9fcb68e7c36300b4dc9464dd85600ae7c82a`; U695 ViewTimeline `ab88ed71dbf0cadc127ab9a565a715e91812e8ec`; U696 orientation.unlock `8b5e604ab2b8231a930bb3ea91a39ea673ceb08e`; U698 history.back `e601d662eb6b8d065530af4d9512c99d779b7d8e`; U699 IdentityCredential `7daec5d4fc6787bc7b9003c084895d6ce63e5d99`; U702 elementsFromPoint `bb3bff3db8ad4b18bceb5b7a842f865e5ddb5a0d`; U703 animationWorklet `d2d090ecb09e30243fd6dcfbe833bd2e48276ec6`. U697, U700, and U701 were not issued because getComputedStyle, setPointerCapture, and moveBefore files already exist. `Worker(` does not spell `layoutWorklet` or `animationWorklet`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M694-01 through M696-01, M698-01, M699-01, M702-01, and M703-01 remain owner-gated. Issue #1 OPEN. Next: history.forward, releasePointerCapture, elementFromPoint, location.reload, element.getHTML, or Sanitizer.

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
