# STATE: PocketCode

Updated: 2026-12-25 after U261–U266 source-pinned audits. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. U244 through U266 are documentation-only G2 audits. Latest: U261 `document.cookie` `87c0744acd3b41b1edc25011554923af8540cfc6`; U262 Background Fetch `8e94884cde2aa4e0cdd0d55405adff57262ce46e`; U263 EditContext `16e26ca8a6a481a60674fe919ad049aa7574fb9a`; U264 Sanitizer `f94f5e4df23a5a1db4fda8cdd6ceb12530927d21`; U265 Trusted Types `846170dc5eb1778c98647dd986eba255c7f55494`; U266 Window Controls Overlay `309c92a770efcd20abadef67cf7c2a8219a49cab`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M261-01–M266-01 remain owner-gated. The substring `cookie` is absent from the four pinned files. D-INT-04 4C remains deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. Next: Privacy Sandbox (`sharedStorage`, `runAdAuction`), Storage Buckets, `scheduler.postTask`, or `document.domain`.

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
T1–T9 complete. U244–U266 complete as audits. Next G2 boundary audit.
