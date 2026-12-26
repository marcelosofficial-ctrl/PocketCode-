# STATE: PocketCode

Updated: 2026-12-25 after U484–U489 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U489 are documentation-only G2 audits, except the named gaps. Latest: U484 queryCommandState `b84e75e750083d896ba7450fdef4024e3d88f955`; U485 scheduler.postTask `c562b6786a9a17c090f070cf74327ea61dd23f3f`; U486 navigator.userActivation `c0381ebdadb550c09b0a2d00fd8219996f8e2216`; U487 isSecureContext `a8d7fc74d85db490b656f92c6fdde562e260cd8f`; U488 hardwareConcurrency `947b77bddb7d67d3aeb5ab79a51896465a7830c0`; U489 queryCommandEnabled `86e786fbf7d911227b2e70fbe382451ed4848466`. U476 and U481 were not issued. A designMode file already exists. `indexedDB` and `localStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M484-01 through M489-01 remain owner-gated. Issue #1 OPEN. Next: queryCommandIndeterm, or other editing APIs.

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
T1–T9 complete. U244–U489 complete as audits except the named gaps. Next G2 boundary audit.
