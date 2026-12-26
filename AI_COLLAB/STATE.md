# STATE: PocketCode

Updated: 2026-12-25 after U472–U483, with U476 and U481 not issued. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U483 are documentation-only G2 audits, except the named gaps. Latest: U472 cookieStore `037918bd32242ce993363f462cc71227a05ad7c7`; U473 credentials.get `a4281bcde05c1cae26817a3e2ab57561f195390b`; U474 getUserMedia `bb75bb9e85fa21b4c76eecd43b9172b66d4bfafc`; U475 getDisplayMedia `6b4751b432c80221eb0f5c6563a76b75e69b1016`; U477 showPopover `c17741abdda5f4b993f43c56f039554f57ed3d81`; U478 elementFromPoint `7c43e3d1f543112a54ba32fc97df1c22c9f65ec0`; U479 insertBefore `42c7ed410138bee424aba5ade990c00d57581b58`; U480 adoptNode `b062652c1e99b7f090e7c2b4cb91acdd78d839f1`; U482 structuredClone `e5f2444bde21156b097ce890fb874b8838db1a85`; U483 navigator.webdriver `a78c6db3d4995a90f57b2154c0f787be99ba5ef5`. U476 and U481 were not issued. A designMode file already exists. `indexedDB` and `localStorage` remain forbidden. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M472-01 through M475-01, M477-01 through M480-01, M482-01, and M483-01 remain owner-gated. Issue #1 OPEN. Next: queryCommandState, scheduler.postTask, navigator.userActivation, isSecureContext, or hardwareConcurrency.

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
T1–T9 complete. U244–U483 complete as audits except the named gaps. Next G2 boundary audit.
