# STATE: PocketCode

Updated: 2026-12-24 after U249–U254 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U254 are documentation-only G2 audits. Latest new units: U249 Presentation `5209138aed269b94ae814daa26eadbecfa954d70`; U250 Badging `5d4f4b9ed875db84826845edc8b4a90455bff7b2`; U251 Shape Detection `900282a446d5fd922686e2b91a9555a6a971d4c9`; U252 Document PiP `4992bb614a9c216f9ed8056b2b3549b19afc116d`; U253 WebOTP `f16411f8faa70b696b8c5567125a1c3788a25369`; U254 Keyboard/Pointer Lock `0b923422e115ed39c83d21ce9161560765eca987`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M249-01–M254-01 remain owner-gated. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: continue unreviewed G2 browser-capability audits listed in CHECKPOINT.md.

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
Public web research is pre-authorized when useful. It does not authorize spend or private-data disclosure. Owner authorized progression past the prior model-only stop and multi-unit documentation passes.

## Owner-selected D-INT decisions
D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B.
T1–T9 complete. U244–U254 complete as audits. Next G2 boundary audit.
