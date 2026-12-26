# STATE: PocketCode

Updated: 2026-12-25 after U454–U458, U460, and U465. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U465 are documentation-only G2 audits, except U459 and U461–U464, which were not issued. Latest: U454 storage.estimate `529d5b914bd1dcb34b58e9eec08a921a865644e9`; U455 storage.persist `f7f0199ca5cae410e187c638102fa1f6745b99f9`; U456 importNode `12d73835aa7423e9d78956afcc9254b3c494c809`; U457 moveBefore `055d3213bfb668d3cece4a38b5c0edff1d2fffbb`; U458 webkitdirectory `f81218655ae7de6ef018f57d70397ac0e2517c2f`; U460 postMessage `8540e459a4065c175e31e1ea1fe973d80e7db43a`; U465 contentWindow `1a9cb0ec7fe92d73efd2570ed5834174ae53b1bd`. MessageChannel remains U301. `indexedDB` and `localStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M454-01–M458-01, M460-01, and M465-01 remain owner-gated. Issue #1 OPEN. Next: startViewTransition, getCoalescedEvents, scrollIntoView, getBoundingClientRect, or document.cookie.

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
T1–T9 complete. U244–U465 complete as audits except the named gaps. Next G2 boundary audit.
