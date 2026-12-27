# STATE: PocketCode

Updated: 2026-12-27 after U856–U863. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U856 XMLSerializer `e6d67be0e9c4ec16cea483581d112e9b9ac3a09f`; U857 getSelection `c95fba74bd0ac532e1a1c35a396df96053c7b533`; U858 window.name `80feee25e37b308d4eca44d2b38754a3bd02bd4a`; U859 history.length `136d9afe59b4b19795527c996ee4c4dd24c45075`; U860 document.implementation `a104b18c0b7bd4579fc2bc06b1980a1c91989809`; U861 getBoundingClientRect `e89fce324d5e74c2dadd7c5da2aca7a46cd011ed`; U862 cloneNode `8bbb314d951bc3dd789a9ee90fd7ba7dfc526229`; U863 document.createAttribute `f2e676844bb08774deb70832d4813a0966bf7d82`. Prior batches U694–U855 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M856-01 through M863-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
